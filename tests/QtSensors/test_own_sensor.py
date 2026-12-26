"""
TestOwnSensor has a program write a sensor: a backend that is registered with
Qt and tells of readings, and filters that change a reading or stop it. By
hand: Charon makes no class of a program, and a real sensor is a device.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, Callable, Dict, List, Tuple
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QCoreApplication

from tests.kept_test import KeptTest

if 'QtSensors' not in Rituals.getInstalledParts():
  raise SkipTest('QtSensors is not installed here')

from cutienator import QtSensors  # noqa: E402
from cutienator.QtSensors import QAccelerometer  # noqa: E402
from cutienator.QtSensors import QAccelerometerReading  # noqa: E402
from cutienator.QtSensors import QAmbientLightReading  # noqa: E402
from cutienator.QtSensors import QOrientationReading  # noqa: E402
from cutienator.QtSensors import QSensor, QSensorBackend  # noqa: E402
from cutienator.QtSensors import QSensorBackendFactory  # noqa: E402
from cutienator.QtSensors import QSensorChangesInterface  # noqa: E402
from cutienator.QtSensors import QSensorFilter, QSensorManager  # noqa: E402
from cutienator.QtSensors import QSensorPluginInterface  # noqa: E402
from cutienator.QtSensors import QSensorReading, QTapReading  # noqa: E402
from cutienator.QtSensors import QTiltFilter, QTiltReading  # noqa: E402
from cutienator.QtSensors import QTiltSensor  # noqa: E402

LEVEL = QAmbientLightReading.LightLevel
SIDE, TAP = QOrientationReading.Orientation, QTapReading.TapDirection

#  By sensor: what sets a value, what gives it, what the backend writes and
#  what the filter makes of it. The numbers are ones a float keeps whole.
TOLD = {
    'Accelerometer': (
        ('setX', 'x', .5, 1.5), ('setY', 'y', .25, 2.5),
        ('setZ', 'z', 9.75, 3.5)),
    'AmbientLight': (
        ('setLightLevel', 'lightLevel', LEVEL.Dark, LEVEL.Sunny),),
    'AmbientTemperature': (('setTemperature', 'temperature', 20.5, 21.25),),
    'Compass': (
        ('setAzimuth', 'azimuth', 90.5, 180.25),
        ('setCalibrationLevel', 'calibrationLevel', .5, .75)),
    'Gyroscope': (
        ('setX', 'x', 10.5, 1.5), ('setY', 'y', 20.25, 2.5),
        ('setZ', 'z', 30.75, 3.5)),
    'Humidity': (
        ('setRelativeHumidity', 'relativeHumidity', 40.5, 60.5),
        ('setAbsoluteHumidity', 'absoluteHumidity', 7.25, 8.75)),
    'IRProximity': (('setReflectance', 'reflectance', .25, .75),),
    'Lid': (
        ('setBackLidClosed', 'backLidClosed', True, False),
        ('setFrontLidClosed', 'frontLidClosed', False, True)),
    'Light': (('setLux', 'lux', 300.5, 1.25),),
    'Magnetometer': (
        ('setX', 'x', .5, 1.5), ('setY', 'y', .25, 2.5),
        ('setZ', 'z', .75, 3.5),
        ('setCalibrationLevel', 'calibrationLevel', .125, 1.)),
    'Orientation': (
        ('setOrientation', 'orientation', SIDE.TopUp, SIDE.FaceDown),),
    'Pressure': (
        ('setPressure', 'pressure', 101325., 99000.5),
        ('setTemperature', 'temperature', 18.5, 19.25)),
    'Proximity': (('setClose', 'close', True, False),),
    'Rotation': (
        ('setFromEuler', ('x', 'y', 'z'), (10.5, 20.25, 30.75),
         (1.5, 2.5, 3.5)),),
    'Tap': (
        ('setTapDirection', 'tapDirection', TAP.X_Pos, TAP.Z_Neg),
        ('setDoubleTap', 'isDoubleTap', True, False)),
    'Tilt': (
        ('setXRotation', 'xRotation', 12.5, 1.5),
        ('setYRotation', 'yRotation', -7.25, 2.5)),
}  # type: Dict[str, Tuple]


def give(reading: Any, name: str, which: int) -> None:
  """Writes the values of a sensor into a reading: 0 are those of the
  backend, 1 those of the filter."""
  for row in TOLD[name]:
    value = row[2 + which]
    getattr(reading, row[0])(
        *(value if isinstance(value, tuple) else (value,)))


def take(reading: Any, name: str) -> List[Any]:
  """Gives what a reading holds."""
  found = []
  for row in TOLD[name]:
    asked = row[1] if isinstance(row[1], tuple) else (row[1],)
    found.extend(getattr(reading, each)() for each in asked)
  return found


def wanted(name: str, which: int) -> List[Any]:
  """Gives what a reading should hold."""
  found = []
  for row in TOLD[name]:
    value = row[2 + which]
    found.extend(value if isinstance(value, tuple) else (value,))
  return found


class Backend(QSensorBackend):
  """A sensor that tells what the program says."""

  def __init__(self, sensor: QSensor, kind: type) -> None:
    """It says what it can do, which is only heard here."""
    super().__init__(sensor)
    self.notes = []  # type: List[Any]
    self.isBroken = False
    self.setDescription('needle in the hay')
    self.addDataRate(1., 5.)
    self.addDataRate(10., 20.)
    self.addOutputRange(-2., 2., .5)
    self.addOutputRange(-8., 8., .25)
    self.mine = self.setReading(None, kind)

  def start(self) -> None:
    """Notes it, and stops at once where it is broken."""
    self.notes.append('start')
    if self.isBroken:
      self.sensorStopped()
      self.sensorError(42)

  def stop(self) -> None:
    """Notes it."""
    self.notes.append('stop')

  def isFeatureSupported(self, feature: QSensor.Feature) -> bool:
    """Can do one thing, and hands on the rest."""
    self.notes.append(feature)
    if feature == QSensor.Feature.AlwaysOn:
      return True
    return super().isFeatureSupported(feature)


class Follower(QSensorBackend):
  """A sensor that has its rates from another."""

  def __init__(self, sensor: QSensor, other: QSensor) -> None:
    """Takes them."""
    super().__init__(sensor)
    self.setDataRates(other)
    self.setReading(None, QTiltReading)

  def start(self) -> None:
    """Nothing to do."""

  def stop(self) -> None:
    """Nothing to do."""


class Factory(QSensorBackendFactory):
  """Makes the backends, and keeps them."""

  def __init__(self, make: Callable[[QSensor], Any]) -> None:
    """Keeps what makes one."""
    super().__init__()
    self.make, self.made, self.asked = make, [], []  # type: Any

  def createBackend(self, sensor: QSensor) -> Any:
    """Makes one, or none."""
    self.asked.append(bytes(sensor.identifier()))
    one = self.make(sensor)
    if one is not None:
      self.made.append(one)
    return one


class TestOwnSensor(KeptTest):
  """QSensorBackend, QSensorManager and the filters."""

  @classmethod
  def setUpClass(cls) -> None:
    """Signals need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def register(self, kind: bytes, name: bytes,
               make: Callable[[QSensor], Any]) -> Factory:
    """Has Qt know a sensor until the test is over."""
    factory = Factory(make)
    QSensorManager.registerBackend(
        QByteArray(kind), QByteArray(name), factory)
    self.addCleanup(self.forget, kind, name, factory)
    return factory

  @staticmethod
  def forget(kind: bytes, name: bytes, factory: Factory) -> None:
    """Has Qt know it no more. Qt never keeps the factory: until then this
    does."""
    if QSensorManager.isBackendRegistered(
        QByteArray(kind), QByteArray(name)):
      QSensorManager.unregisterBackend(QByteArray(kind), QByteArray(name))

  def sensor(self, kind: bytes, reading: type) -> Tuple[QSensor, Backend]:
    """Gives a sensor of the program that is connected, and its backend."""
    factory = self.register(
        kind, b'hay.one', lambda sensor: Backend(sensor, reading))
    one = QSensor(QByteArray(kind))
    self.assertTrue(one.connectToBackend())
    self.assertEqual(len(factory.made), 1)
    return one, factory.made[0]

  @staticmethod
  def filtering(base: type, change: Callable[[Any], bool]) -> Any:
    """Gives a filter built on one of Qt's that notes what comes."""

    def filter(self, reading: Any) -> bool:
      """Notes the class of it, and hands it to what changes it."""
      self.notes.append(type(reading))
      return change(reading)

    def setSensor(self, sensor: Any) -> None:
      """Notes which, and hands it on: Qt's own takes itself out of that
      sensor as it goes."""
      self.sensors.append(sensor)
      super(made, self).setSensor(sensor)

    made = type(base)('Own%s' % base.__name__, (base,), {
        '__module__': __name__, '__qualname__': 'Own%s' % base.__name__,
        'filter': filter, 'setSensor': setSensor})
    one = made()
    one.notes, one.sensors = [], []
    return one

  def test_registered(self) -> None:
    """What Qt knows of a sensor, and which of two it takes."""
    kind = QByteArray(b'hay.registered')
    first, other = QByteArray(b'hay.first'), QByteArray(b'hay.other')
    known = QSensorManager.isBackendRegistered
    self.assertFalse(known(kind, first))
    self.register(b'hay.registered', b'hay.first',
                  lambda sensor: Backend(sensor, QTiltReading))
    self.assertTrue(known(kind, first))
    self.assertFalse(known(kind, other))
    self.assertFalse(known(first, kind))
    self.register(b'hay.registered', b'hay.other', lambda sensor: None)
    self.assertTrue(known(kind, other))
    self.assertIn(kind, [*QSensor.sensorTypes()])
    self.assertEqual(
        {bytes(each) for each in QSensor.sensorsForType(kind)},
        {b'hay.first', b'hay.other'})
    #  The first one that came, until a program names another.
    self.assertEqual(QSensor.defaultSensorForType(kind), first)
    QSensorManager.setDefaultBackend(kind, other)
    self.assertEqual(QSensor.defaultSensorForType(kind), other)
    QSensorManager.unregisterBackend(kind, other)
    self.assertFalse(known(kind, other))
    self.assertTrue(known(kind, first))
    self.assertEqual(QSensor.defaultSensorForType(kind), first)

  def test_generic_gives_way(self) -> None:
    """One whose name begins with 'generic.' is no default beside another:
    so Qt's docs say."""
    kind = QByteArray(b'hay.generic')
    self.register(b'hay.generic', b'generic.one', lambda sensor: None)
    self.assertEqual(
        bytes(QSensor.defaultSensorForType(kind)), b'generic.one')
    self.register(b'hay.generic', b'hay.two', lambda sensor: None)
    self.assertEqual(bytes(QSensor.defaultSensorForType(kind)), b'hay.two')

  def test_made(self) -> None:
    """The factory is asked: first for the default, then for the others."""
    bad = self.register(b'hay.made', b'hay.bad', lambda sensor: None)
    good = self.register(b'hay.made', b'hay.good',
                         lambda sensor: Backend(sensor, QTiltReading))
    one = QSensor(QByteArray(b'hay.made'))
    self.assertTrue(one.connectToBackend())
    self.assertEqual((bad.asked, good.asked), ([b'hay.bad'], [b'hay.good']))
    self.assertEqual(bytes(one.identifier()), b'hay.good')
    self.assertIs(one.backend(), good.made[0])
    self.assertIs(good.made[0].sensor(), one)
    #  One that is named is the only one asked.
    other = QSensor(QByteArray(b'hay.made'))
    other.setIdentifier(QByteArray(b'hay.bad'))
    self.assertFalse(other.connectToBackend())
    self.assertEqual(len(good.asked), 1)
    #  A manager holds nothing: any other knows the same.
    manager = QSensorManager(QSensorManager())
    self.assertTrue(manager.isBackendRegistered(
        QByteArray(b'hay.made'), QByteArray(b'hay.good')))
    self.assertIs(
        type(manager.createBackend(QSensor(QByteArray(b'hay.made')))),
        Backend)

  def test_said_by_the_backend(self) -> None:
    """What a backend says of itself is what the sensor answers."""
    one, backend = self.sensor(b'hay.said', QTiltReading)
    self.assertEqual(one.description(), 'needle in the hay')
    self.assertEqual(
        [tuple(each) for each in one.availableDataRates()],
        [(1, 5), (10, 20)])
    self.assertEqual(
        [(each.minimum, each.maximum, each.accuracy)
         for each in one.outputRanges()], [(-2., 2., .5), (-8., 8., .25)])
    self.assertTrue(one.isFeatureSupported(QSensor.Feature.AlwaysOn))
    self.assertFalse(one.isFeatureSupported(QSensor.Feature.Buffering))
    self.assertEqual(backend.notes, [
        QSensor.Feature.AlwaysOn, QSensor.Feature.Buffering])
    #  Another that takes its rates from this one.
    self.register(b'hay.follower', b'hay.one',
                  lambda sensor: Follower(sensor, one))
    other = QSensor(QByteArray(b'hay.follower'))
    self.assertTrue(other.connectToBackend())
    self.assertEqual(
        [tuple(each) for each in other.availableDataRates()],
        [(1, 5), (10, 20)])
    self.assertEqual(other.description(), '')

  def test_started(self) -> None:
    """The backend is started and stopped, and may stop by itself."""
    one, backend = self.sensor(b'hay.started', QTiltReading)
    active, busy, errors = [], [], []
    one.activeChanged.connect(lambda: active.append(one.isActive()))
    one.busyChanged.connect(lambda: busy.append(one.isBusy()))
    one.sensorError.connect(errors.append)
    self.assertTrue(one.start())
    one.stop()
    self.assertEqual(backend.notes, ['start', 'stop'])
    self.assertEqual(active, [True, False])
    self.assertTrue(one.start())
    backend.sensorBusy(True)
    self.assertEqual((one.isBusy(), one.isActive()), (True, False))
    backend.sensorBusy(True)
    backend.sensorBusy(False)
    self.assertEqual((one.isBusy(), one.isActive()), (False, False))
    self.assertEqual(busy, [True, False])
    #  Without a word it is busy: so C++ has it.
    backend.sensorBusy()
    self.assertTrue(one.isBusy())
    backend.isBroken = True
    self.assertFalse(one.start())
    self.assertEqual((errors, one.error()), ([42], 42))

  def test_filters(self) -> None:
    """Each class of filters is handed a reading of its own class, and what
    it writes there is what the program reads."""
    for name in TOLD:
      with self.subTest(name=name):
        kind = getattr(QtSensors, 'Q%sReading' % name)
        base = getattr(QtSensors, 'Q%sFilter' % name)
        one, backend = self.sensor(b'hay.filter.' + name.encode(), kind)
        told = []  # type: List[Any]
        one.readingChanged.connect(
            lambda: told.append(take(one.reading(), name)))
        self.assertIsInstance(backend.mine, kind)
        give(backend.mine, name, 0)
        backend.newReadingAvailable()
        self.assertEqual(told, [wanted(name, 0)])
        #  A filter that writes other values.
        change = self.filtering(
            base, lambda reading: give(reading, name, 1) is None)
        one.addFilter(change)
        backend.newReadingAvailable()
        self.assertEqual(change.notes, [kind])
        self.assertEqual(told, [wanted(name, 0), wanted(name, 1)])
        #  What the backend wrote is left as it is.
        self.assertEqual(take(backend.mine, name), wanted(name, 0))
        #  One that says no: the ones after it never hear of the reading.
        one.removeFilter(change)
        stop = self.filtering(base, lambda reading: False)
        one.addFilter(stop)
        one.addFilter(change)
        backend.newReadingAvailable()
        self.assertEqual((len(stop.notes), len(change.notes)), (1, 1))
        self.assertEqual(len(told), 2)
        self.assertEqual(change.sensors, [one, None, one])
        for each in (stop, change):
          one.removeFilter(each)

  def test_plain_filter(self) -> None:
    """A filter of no sensor in particular takes any reading."""

    class Any16(QSensorFilter):
      """Notes what it is handed."""

      def __init__(self) -> None:
        """It has seen nothing."""
        super().__init__()
        self.notes = []  # type: List[Any]

      def filter(self, reading: QSensorReading) -> bool:
        """Notes when it was, and how many values it has."""
        self.notes.append((reading.timestamp(), reading.valueCount()))
        return True

      def setSensor(self, sensor: Any) -> None:
        """Notes it, and hands it on."""
        self.notes.append(sensor)
        super().setSensor(sensor)

    one, backend = self.sensor(b'hay.plain', QTiltReading)
    filter = Any16()
    one.addFilter(filter)
    self.assertEqual([*one.filters()], [filter])
    backend.mine.setTimestamp(77)
    backend.newReadingAvailable()
    one.removeFilter(filter)
    self.assertEqual([*one.filters()], [])
    self.assertEqual(filter.notes, [one, (77, 2), None])

  def test_filter_goes(self) -> None:
    """A filter hears of readings until it is taken out, and is told then
    that it has no sensor any more."""
    one, backend = self.sensor(b'hay.goes', QTiltReading)
    filter = self.filtering(QTiltFilter, lambda reading: True)
    one.addFilter(filter)
    self.assertEqual(filter.sensors, [one])
    self.assertEqual([*one.filters()], [filter])
    backend.newReadingAvailable()
    self.assertEqual(filter.notes, [QTiltReading])
    one.removeFilter(filter)
    backend.newReadingAvailable()
    self.assertEqual(filter.notes, [QTiltReading])
    self.assertEqual(filter.sensors, [one, None])
    self.assertEqual([*one.filters()], [])

  def test_copied(self) -> None:
    """A reading takes all that another of its class holds."""
    for name in TOLD:
      with self.subTest(name=name):
        kind = getattr(QtSensors, 'Q%sReading' % name)

        class Own(kind):
          """Hands it on, and notes from which."""

          def copyValuesFrom(self, other: QSensorReading) -> None:
            """Notes it."""
            taken.append(other)
            super().copyValuesFrom(other)

        taken = []  # type: List[Any]
        source = kind()
        source.setTimestamp(1234567890123)
        give(source, name, 1)
        for one in (kind(), Own()):
          give(one, name, 0)
          one.copyValuesFrom(source)
          self.assertEqual(take(one, name), wanted(name, 1))
          self.assertEqual(one.timestamp(), 1234567890123)
        self.assertEqual(len(taken), 1)
        self.assertIs(taken[0], source)
        #  And one that Qt made: C++ asks the class it really is of, also
        #  where the class built on is named.
        _, backend = self.sensor(b'hay.copied.' + name.encode(), kind)
        made = backend.mine
        give(made, name, 0)
        made.copyValuesFrom(source)
        self.assertEqual(take(made, name), wanted(name, 1))
        self.assertEqual(made.timestamp(), 1234567890123)
        give(made, name, 0)
        QSensorReading.copyValuesFrom(made, source)
        self.assertEqual(take(made, name), wanted(name, 1))

  def test_generic_sensors(self) -> None:
    """Qt's own sensor of tilt is built on any accelerometer, here on one of
    the program: Qt starts it, stops it and filters what it tells."""
    kind, name = QAccelerometer().type(), QByteArray(b'hay.one')
    tilted = QByteArray(b'QTiltSensor')
    generic = QByteArray(b'generic.tilt')
    factory = self.register(
        bytes(kind), bytes(name),
        lambda sensor: Backend(sensor, QAccelerometerReading))
    QSensorManager.setDefaultBackend(kind, name)
    if not QSensorManager.isBackendRegistered(tilted, generic):
      raise SkipTest('the generic sensors of Qt are not here')
    one, told = QTiltSensor(), []
    one.setIdentifier(generic)
    self.assertTrue(one.connectToBackend())
    mine, = factory.made
    self.assertIsInstance(mine.sensor(), QAccelerometer)
    one.readingChanged.connect(lambda: told.append(
        (one.reading().xRotation(), one.reading().yRotation())))
    backend, features = one.backend(), QSensor.Feature
    self.assertTrue(backend.isFeatureSupported(features.SkipDuplicates))
    self.assertFalse(backend.isFeatureSupported(features.AlwaysOn))
    self.assertIs(backend.sensor(), one)
    self.assertEqual(
        [tuple(each) for each in one.availableDataRates()],
        [(1, 5), (10, 20)])
    self.assertTrue(one.start())
    self.assertTrue(mine.sensor().isActive())
    for x, y, z in ((0., 1., 1.), (-1., 0., 1.)):
      mine.mine.setX(x)
      mine.mine.setY(y)
      mine.mine.setZ(z)
      mine.newReadingAvailable()
    for found, right in zip(told, ((45., 0.), (0., 45.))):
      self.assertAlmostEqual(found[0], right[0], 9)
      self.assertAlmostEqual(found[1], right[1], 9)
    self.assertEqual(len(told), 2)
    one.stop()
    self.assertFalse(mine.sensor().isActive())
    self.assertEqual(mine.notes, ['start', 'stop'])
    #  What the sensor does with its backend a program can do as well.
    backend.start()
    self.assertTrue(mine.sensor().isActive())
    backend.stop()
    self.assertFalse(mine.sensor().isActive())
    self.assertEqual(mine.notes, ['start', 'stop'] * 2)

  def test_what_a_plugin_has(self) -> None:
    """The two classes only a plugin hands to Qt: a program can make one
    where it writes the function, and not otherwise."""

    class Changes(QSensorChangesInterface):
      """Counts."""

      count = 0

      def sensorsChanged(self) -> None:
        """Counts it."""
        self.count += 1

    class Plugin(QSensorPluginInterface):
      """Registers one sensor."""

      def registerSensors(self) -> None:
        """Registers it."""
        test.register(b'hay.plugin', b'hay.one', lambda sensor: None)

    test, changes = self, Changes()
    changes.sensorsChanged()
    self.assertEqual(changes.count, 1)
    kind, name = QByteArray(b'hay.plugin'), QByteArray(b'hay.one')
    self.assertFalse(QSensorManager.isBackendRegistered(kind, name))
    Plugin().registerSensors()
    self.assertTrue(QSensorManager.isBackendRegistered(kind, name))
    for base in (QSensorChangesInterface, QSensorPluginInterface,
                 QSensorBackendFactory, QSensorFilter):
      with self.subTest(base=base.__name__):
        with self.assertRaises(Exception) as caught:
          base()
        self.assertEqual(
            type(caught.exception).__name__, 'MissingImplementation')
