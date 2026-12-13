"""
TestGaps20261212SensorsRemote tests the gap items of group
'sensors_remote' covered by hand on 2026-12-12: the constructors of the 16
sensor filters of QtSensors, each on a Cute++ class of its own, so that a
class of Python writing 'filter' (and 'setSensor') is called by Qt;
'QSensor.availableDataRates'; 'QtROIoDeviceBase.read'; and the functions
of QRemoteObjectNode and QRemoteObjectRegistry taking Qt's
QRemoteObjectSourceLocation, a pair, as a tuple (name, info). For the
items that stay stubs (QNX functions Qt defines nowhere, and the function
templates taken out on 2026-12-08), it checks they raise saying why. They
run against the real target files. Where a check stands on a ritual the
target files here do not have yet (written by hand on 2026-12-12), or on a
part of Qt not installed here, it is skipped, saying so: the target file
was made before its ritual file, and Summon makes it again.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import re
import sys
import time
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

#  What the tests hold until the process ends: a filter Qt may still call
#  and the sensors and nodes they made.
_KEPT = []  # type: List[Any]

#  The words of 'Rituals._runIn' saying a ritual is not built here: its
#  part is not installed, its target file was not built, was built before
#  its ritual file last changed, or holds it between Qt's own '#if' lines
#  that do not hold here. A ritual 'summon' left out ("was left out of")
#  is none of them: the test fails on it.
_NOT_BUILT = (
  "which is not installed here", "was not built here",
  "is not offered by", "between Qt's own '#if' lines",
)


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication where
  none is made yet, as the tests of widgets run after these in the same
  process want one."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


def _addressOf(cuteSide: Any) -> int:
  """Gives the address of the C++ object of a cute object."""
  return cuteSide.uglySide.getAddress()


class TestGaps20261212SensorsRemote(BaseTest):
  """The gap items of group 'sensors_remote'."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """
    Gives what 'call' gives, or skips the test where it stands on a ritual
    the target files here do not have yet, naming the ritual: its part is
    not installed here, or its target file was not built, was built before
    the ritual was written, or holds it between Qt's own '#if' lines that
    do not hold here (see 'Rituals._runIn'). Any other
    NotImplementedError fails the test: a stub's, one of a ritual no
    sigil file lists, or one 'summon' left out of its target file, as the
    compiler or the linker refused it.
    """
    try:
      return call()
    except NotImplementedError as missing:
      said = ' '.join(str(missing).split())
      found = re.search(r"'(ritual_\w+)'", said)
      if found is None:
        raise
      if not any(words in said for words in _NOT_BUILT):
        raise
      self.skipTest('needs the ritual %s of the next four horsemen run: %s'
                    % (found.group(1), said[:160]))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The sensor filters
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _checkFilter(self, filterName: str) -> None:
    """
    Checks one filter class: worktoy refuses the class itself and a class
    of Python that leaves 'filter' unwritten; a class writing 'filter' is
    made, of the Cute++ class, and Qt, calling QSensorFilter's
    'filter(QSensorReading *)' as a sensor does, reaches it through Qt's
    own private override, with the reading of the class of the filter;
    one writing 'setSensor' as well is called as the filter is added to a
    sensor and taken from it, and Qt's own runs when it calls it.
    """
    import cutienator.QtSensors as sensors
    from cutienator.QtCore import QByteArray
    from cutienator.occult import Rituals
    from worktoy.waitaminute.meta import MissingImplementation
    filterClass = getattr(sensors, filterName)
    readingClass = getattr(
        sensors, filterName[:-len('Filter')] + 'Reading')
    self.assertEqual(filterClass.__dict__['__take_ritual__'],
                     'ritual_take_%s' % filterName)
    with self.assertRaises(MissingImplementation):
      filterClass()

    class Silent(filterClass):
      """Writes nothing."""

    with self.assertRaises(MissingImplementation):
      Silent()
    seen = []  # type: List[Any]

    class Keep(filterClass):
      """Keeps the readings of timestamp 7."""

      def filter(self, reading: Any) -> bool:
        """Notes the reading."""
        seen.append(reading)
        return reading.timestamp() == 7

    kept = Keep()
    _KEPT.append(kept)
    self._orSkip(lambda: _addressOf(kept))
    reading = self._orSkip(readingClass)
    _KEPT.append(reading)
    reading.setTimestamp(7)
    ritual = 'ritual_ZN13QSensorFilter6filterEP14QSensorReading'
    given = Rituals.callFrom(
        'QtSensors', ritual, _addressOf(kept), _addressOf(reading))
    self.assertIs(given, True)
    self.assertEqual(len(seen), 1)
    self.assertIsInstance(seen[0], readingClass)
    self.assertEqual(_addressOf(seen[0]), _addressOf(reading))
    reading.setTimestamp(8)
    given = Rituals.callFrom(
        'QtSensors', ritual, _addressOf(kept), _addressOf(reading))
    self.assertIs(given, False)
    self.assertEqual(len(seen), 2)
    sensors_seen = []  # type: List[Any]

    class Watch(filterClass):
      """Notes the sensors Qt hands it, and lets Qt keep them."""

      def filter(self, reading: Any) -> bool:
        """Keeps every reading."""
        return True

      def setSensor(self, sensor: Any) -> None:
        """Notes the sensor and runs Qt's own."""
        sensors_seen.append(sensor)
        super().setSensor(sensor)

    watch = Watch()
    _KEPT.append(watch)
    sensor = sensors.QSensor(QByteArray(b'cutienator.test'))
    _KEPT.append(sensor)
    sensor.addFilter(watch)
    self.assertEqual(len(sensors_seen), 1)
    self.assertEqual(_addressOf(sensors_seen[0]), _addressOf(sensor))
    self.assertEqual(_addressOf(watch.m_sensor), _addressOf(sensor))
    self.assertEqual(
        [_addressOf(one) for one in sensor.filters()], [_addressOf(watch)])
    sensor.removeFilter(watch)
    self.assertEqual(len(sensors_seen), 2)
    self.assertIsNone(sensors_seen[1])
    self.assertIsNone(watch.m_sensor)

  def test_accelerometer_filter(self) -> None:
    """QAccelerometerFilter::QAccelerometerFilter()."""
    self._checkFilter('QAccelerometerFilter')

  def test_ambient_light_filter(self) -> None:
    """QAmbientLightFilter::QAmbientLightFilter()."""
    self._checkFilter('QAmbientLightFilter')

  def test_ambient_temperature_filter(self) -> None:
    """QAmbientTemperatureFilter::QAmbientTemperatureFilter()."""
    self._checkFilter('QAmbientTemperatureFilter')

  def test_compass_filter(self) -> None:
    """QCompassFilter::QCompassFilter()."""
    self._checkFilter('QCompassFilter')

  def test_gyroscope_filter(self) -> None:
    """QGyroscopeFilter::QGyroscopeFilter()."""
    self._checkFilter('QGyroscopeFilter')

  def test_humidity_filter(self) -> None:
    """QHumidityFilter::QHumidityFilter()."""
    self._checkFilter('QHumidityFilter')

  def test_i_r_proximity_filter(self) -> None:
    """QIRProximityFilter::QIRProximityFilter()."""
    self._checkFilter('QIRProximityFilter')

  def test_lid_filter(self) -> None:
    """QLidFilter::QLidFilter()."""
    self._checkFilter('QLidFilter')

  def test_light_filter(self) -> None:
    """QLightFilter::QLightFilter()."""
    self._checkFilter('QLightFilter')

  def test_magnetometer_filter(self) -> None:
    """QMagnetometerFilter::QMagnetometerFilter()."""
    self._checkFilter('QMagnetometerFilter')

  def test_orientation_filter(self) -> None:
    """QOrientationFilter::QOrientationFilter()."""
    self._checkFilter('QOrientationFilter')

  def test_pressure_filter(self) -> None:
    """QPressureFilter::QPressureFilter()."""
    self._checkFilter('QPressureFilter')

  def test_proximity_filter(self) -> None:
    """QProximityFilter::QProximityFilter()."""
    self._checkFilter('QProximityFilter')

  def test_rotation_filter(self) -> None:
    """QRotationFilter::QRotationFilter()."""
    self._checkFilter('QRotationFilter')

  def test_tap_filter(self) -> None:
    """QTapFilter::QTapFilter()."""
    self._checkFilter('QTapFilter')

  def test_tilt_filter(self) -> None:
    """QTiltFilter::QTiltFilter()."""
    self._checkFilter('QTiltFilter')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QSensor.availableDataRates
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_available_data_rates(self) -> None:
    """An empty list for a sensor with no backend; the ranges a backend of
    Python adds, in their order, Qt's qreal cut to its int."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtSensors import QSensor, QSensorBackend
    sensor = self._orSkip(lambda: QSensor(QByteArray(b'cutienator.rates')))
    _KEPT.append(sensor)
    self.assertEqual(self._orSkip(sensor.availableDataRates), [])

    class Backend(QSensorBackend):
      """A backend that never runs."""

      def start(self) -> None:
        """Nothing to start."""

      def stop(self) -> None:
        """Nothing to stop."""

    backend = Backend(sensor)
    _KEPT.append(backend)
    backend.addDataRate(1.0, 100.0)
    backend.addDataRate(200.7, 200.2)
    rates = sensor.availableDataRates()
    self.assertEqual(rates, [(1, 100), (200, 200)])
    self.assertIsInstance(rates, list)
    self.assertIsInstance(rates[0], tuple)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QtROIoDeviceBase.read
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_io_device_read(self) -> None:
    """A packet of Qt's form read whole: its type and the name it is for;
    nothing where too little has come."""
    import inspect
    from cutienator.QtCore import QBuffer, QByteArray, QIODevice
    from cutienator import QtRemoteObjects
    from cutienator.QtRemoteObjects import QtROIoDeviceBase
    self.assertEqual(
        list(inspect.signature(QtROIoDeviceBase.read).parameters),
        ['self'])
    kind = QtRemoteObjects.QRemoteObjectPacketTypeEnum
    #  Qt's stream is little-endian: the size of the rest, the type of
    #  the packet, then the name as a QString, its bytes and its UTF-16.
    name = 'x'.encode('utf-16-le')
    rest = (kind.Ping.value.to_bytes(2, 'little')
            + len(name).to_bytes(4, 'little') + name)
    packet = len(rest).to_bytes(4, 'little') + rest
    buffer = QBuffer()
    _KEPT.append(buffer)
    buffer.setData(QByteArray(packet + packet[:3]))
    buffer.open(QIODevice.OpenModeFlag.ReadOnly)

    class Device(QtROIoDeviceBase):
      """A device reading the buffer."""

      def connection(self) -> Any:
        """The buffer."""
        return buffer

      def deviceType(self) -> str:
        """A name of its own."""
        return 'cutienator test'

      def doClose(self) -> None:
        """Nothing to close."""

    device = self._orSkip(Device)
    _KEPT.append(device)
    device.initializeDataStream()
    done, packetType, objectName = self._orSkip(device.read)
    self.assertIs(done, True)
    self.assertIs(packetType, kind.Ping)
    self.assertEqual(objectName, 'x')
    self.assertEqual(device.read(), (False, kind.Invalid, ''))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QRemoteObjectSourceLocation, a pair
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_source_location_refused(self) -> None:
    """What is no tuple (name, info) is refused before C++."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtRemoteObjects import (QRemoteObjectNode,
                                            QRemoteObjectRegistry)
    made = QRemoteObjectNode._madeSourceLocation
    for wrong in ('name', None, {'name': 1}):
      with self.assertRaises(TypeException):
        made(wrong)
    for wrong in ((), ('name',), ('name', 1, 2)):
      with self.assertRaises(TypeError):
        made(wrong)
    with self.assertRaises(TypeException):
      made((1, None))
    with self.assertRaises(TypeException):
      made(('name', 'info'))
    #  Each function refuses it before it asks for its C++ object: the
    #  emitting functions the signals hold, and the two of the registry.
    functions = [
        QRemoteObjectNode.__dict__[name].__emit_function__
        for name in ('remoteObjectAdded', 'remoteObjectRemoved')]
    functions.extend(
        QRemoteObjectRegistry.__dict__[name].__emit_function__
        for name in ('remoteObjectAdded', 'remoteObjectRemoved'))
    functions.append(QRemoteObjectRegistry.addSource)
    functions.append(QRemoteObjectRegistry.removeSource)
    for function in functions:
      with self.assertRaises(TypeException):
        function(None, 'Thing')
      with self.assertRaises(TypeError):
        function(None, ('Thing',))

  def _info(self) -> Any:
    """Gives a QRemoteObjectSourceLocationInfo, or skips."""
    from cutienator.QtCore import QUrl
    from cutienator.QtRemoteObjects import QRemoteObjectSourceLocationInfo
    #  Made at once, as its constructor is handed an object: a machine
    #  without QtRemoteObjects says so here.
    info = self._orSkip(lambda: QRemoteObjectSourceLocationInfo(
        'cutienator.Thing', QUrl('local:cutienator_test')))
    self._orSkip(lambda: _addressOf(info))
    return info

  def test_source_location_round_trip(self) -> None:
    """The pair made of a tuple holds its name and a copy of its info."""
    from cutienator.occult import Rituals
    from cutienator.QtRemoteObjects import (QRemoteObjectNode,
                                            QRemoteObjectSourceLocationInfo)
    info = self._info()
    address = self._orSkip(
        lambda: QRemoteObjectNode._madeSourceLocation(['Thing', info]))
    try:
      name = Rituals.callFrom(
          'QtRemoteObjects', 'ritual_cute_ro_source_location_name',
          address)
      back = QRemoteObjectSourceLocationInfo._cuteOwning(Rituals.callFrom(
          'QtRemoteObjects', 'ritual_cute_ro_source_location_info',
          address))
    finally:
      Rituals.callFrom(
          'QtRemoteObjects', 'ritual_cute_ro_source_location_drop',
          address)
    self.assertEqual(name, 'Thing')
    self.assertTrue(back == info)
    self.assertNotEqual(_addressOf(back), _addressOf(info))

  def _checkEmitted(self, sender: Any, signal: str, emit: Callable) -> None:
    """Checks that 'emit' emits Qt's signal of 'sender': a QTimer whose
    'start()' Qt connects to it is started; and that a function of Python
    connected to it gets the pair as a tuple (name, info); see
    'Signal._makeLocationReader'."""
    from cutienator.QtCore import QObject, QTimer
    timer = QTimer()
    _KEPT.append(timer)
    connection = QObject.connect(
        sender, '2%s(QRemoteObjectSourceLocation)' % signal, timer,
        '1start()')
    self.assertTrue(bool(connection))
    self.assertFalse(timer.isActive())
    seen = []  # type: List[Any]
    getattr(sender, signal).connect(seen.append)
    self._orSkip(emit)
    self.assertTrue(timer.isActive())
    timer.stop()
    self.assertEqual(len(seen), 1)
    self.assertEqual(seen[0][0], 'Thing')

  def _node(self) -> Any:
    """Gives a QRemoteObjectNode, or skips."""
    from cutienator.QtRemoteObjects import QRemoteObjectNode
    node = self._orSkip(QRemoteObjectNode)
    _KEPT.append(node)
    return node

  def _registry(self) -> Any:
    """Gives the registry of a node whose registry URL is set, or skips:
    no registry host answers there, so it is never valid."""
    from cutienator.QtCore import QUrl
    node = self._node()
    self.assertTrue(node.setRegistryUrl(QUrl('local:cutienator_none')))
    registry = node.registry()
    self.assertIsNotNone(registry)
    return registry

  def test_node_remote_object_added(self) -> None:
    """QRemoteObjectNode.remoteObjectAdded emits Qt's signal."""
    node, info = self._node(), self._info()
    self._checkEmitted(
        node, 'remoteObjectAdded',
        lambda: node.remoteObjectAdded.emit(('Thing', info)))

  def test_node_remote_object_removed(self) -> None:
    """QRemoteObjectNode.remoteObjectRemoved emits Qt's signal."""
    node, info = self._node(), self._info()
    self._checkEmitted(
        node, 'remoteObjectRemoved',
        lambda: node.remoteObjectRemoved.emit(('Thing', info)))

  def test_registry_remote_object_added(self) -> None:
    """QRemoteObjectRegistry.remoteObjectAdded emits Qt's signal; the node
    of the registry, which Qt connects to it, puts the name and the info
    of the pair in 'sourceLocations'."""
    registry, info = self._registry(), self._info()
    self._checkEmitted(
        registry, 'remoteObjectAdded',
        lambda: registry.remoteObjectAdded.emit(('Thing', info)))
    locations = registry.sourceLocations()
    self.assertIn('Thing', locations)
    self.assertTrue(locations['Thing'] == info)

  def test_registry_remote_object_removed(self) -> None:
    """QRemoteObjectRegistry.remoteObjectRemoved emits Qt's signal; the
    node of the registry takes the name out of 'sourceLocations'."""
    registry, info = self._registry(), self._info()
    self._orSkip(lambda: registry.remoteObjectAdded.emit(('Thing', info)))
    self.assertIn('Thing', registry.sourceLocations())
    self._checkEmitted(
        registry, 'remoteObjectRemoved',
        lambda: registry.remoteObjectRemoved.emit(('Thing', info)))
    self.assertNotIn('Thing', registry.sourceLocations())

  def _waitFor(self, condition: Callable) -> None:
    """Runs Qt's events until 'condition' holds; fails after 10 seconds."""
    from cutienator.QtCore import QCoreApplication
    ends = time.monotonic() + 10.0
    while not condition():
      if time.monotonic() > ends:
        self.fail('Qt sent nothing back in 10 seconds')
      QCoreApplication.processEvents()
      time.sleep(0.001)

  def test_registry_source_reaches_host(self) -> None:
    """
    The pair reaches Qt whole: with a registry host in this process,
    'addSource' on a valid registry sends it to the host, which hands it
    back to every registry, and the node puts its name and its info in
    'sourceLocations'; 'removeSource' takes it out the same way. So do the
    node's own signals, which Qt connects to 'addSource' and
    'removeSource' of its registry.
    """
    from cutienator.QtCore import QUrl
    from cutienator.QtRemoteObjects import (QRemoteObjectNode,
                                            QRemoteObjectRegistryHost)
    url = QUrl('local:cutienator_gaps_%d' % os.getpid())
    host = self._orSkip(lambda: QRemoteObjectRegistryHost(url))
    _KEPT.append(host)
    self._orSkip(lambda: _addressOf(host))
    node = QRemoteObjectNode(url)
    _KEPT.append(node)
    self.assertTrue(node.waitForRegistry(10000))
    registry, info = node.registry(), self._info()
    registry.addSource(('cutienator.Added', info))
    self._waitFor(
        lambda: 'cutienator.Added' in registry.sourceLocations())
    self.assertTrue(
        registry.sourceLocations()['cutienator.Added'] == info)
    registry.removeSource(('cutienator.Added', info))
    self._waitFor(
        lambda: 'cutienator.Added' not in registry.sourceLocations())
    node.remoteObjectAdded.emit(('cutienator.Emitted', info))
    self._waitFor(
        lambda: 'cutienator.Emitted' in registry.sourceLocations())
    self.assertTrue(
        registry.sourceLocations()['cutienator.Emitted'] == info)
    node.remoteObjectRemoved.emit(('cutienator.Emitted', info))
    self._waitFor(
        lambda: 'cutienator.Emitted' not in registry.sourceLocations())

  def test_registry_add_source(self) -> None:
    """addSource on a registry that is never valid: Qt keeps the pair to
    itself, twice (Qt warns of the second), and 'sourceLocations' stays
    empty; what is no pair is refused before C++. That Qt reads the pair
    whole, 'test_registry_source_reaches_host' shows."""
    from worktoy.waitaminute import TypeException
    registry, info = self._registry(), self._info()
    self._orSkip(lambda: registry.addSource(('Thing', info)))
    registry.addSource(('Thing', info))
    self.assertEqual(len(registry.sourceLocations()), 0)
    with self.assertRaises(TypeException):
      registry.addSource('Thing')

  def test_registry_remove_source(self) -> None:
    """removeSource on a registry that is never valid, of a source added
    and of one never added; what is no pair is refused before C++. That
    Qt reads the pair whole, 'test_registry_source_reaches_host' shows."""
    registry, info = self._registry(), self._info()
    self._orSkip(lambda: registry.addSource(('Thing', info)))
    registry.removeSource(('Thing', info))
    registry.removeSource(('Other', info))
    with self.assertRaises(TypeError):
      registry.removeSource(('Thing',))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The stubs that stay
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _checkStub(self, function: Callable, *words: str) -> None:
    """Checks a stub raises NotImplementedError, its message and its
    docstring saying each of 'words'."""
    with self.assertRaises(NotImplementedError) as caught:
      function()
    for word in words:
      self.assertIn(word, str(caught.exception))
      self.assertIn(word, ' '.join(function.__doc__.split()))

  def test_qnx_source_defined_nowhere(self) -> None:
    """QIOQnxSource: isValid, waitForConnected, waitForDisconnected."""
    from cutienator.QtRemoteObjects import QIOQnxSource
    for name in ('isValid', 'waitForConnected', 'waitForDisconnected'):
      self._checkStub(getattr(QIOQnxSource, name), 'defines it nowhere',
                      "'#if defined(Q_OS_QNX)'")

  def test_qnx_native_io_defined_nowhere(self) -> None:
    """QQnxNativeIo: flush, isValid, waitForConnected,
    waitForDisconnected."""
    from cutienator.QtRemoteObjects import QQnxNativeIo
    for name in ('flush', 'isValid', 'waitForConnected',
                 'waitForDisconnected'):
      self._checkStub(getattr(QQnxNativeIo, name), 'defines it nowhere',
                      "'#if defined(Q_OS_QNX)'")

  def test_acquire_stays(self) -> None:
    """QRemoteObjectNode.acquire: taken out on 2026-12-08; its road, on
    Qt's public template, needs the C++ repc writes."""
    from cutienator.QtRemoteObjects import QRemoteObjectNode
    self._checkStub(QRemoteObjectNode.acquire, '2026-12-08', 'private',
                    'acquireDynamic', 'The road',
                    "'node->acquire<T>(name)'")

  def test_register_type_stays(self) -> None:
    """QtROClientFactory and QtROServerFactory registerType."""
    from cutienator.QtRemoteObjects import (QtROClientFactory,
                                            QtROServerFactory)
    self._checkStub(QtROClientFactory.registerType, '2026-12-08',
                    'registerExternalSchema', 'The road')
    self._checkStub(QtROServerFactory.registerType, '2026-12-08',
                    'addHostSideConnection', 'The road')

  def test_set_reading_stays(self) -> None:
    """QSensorBackend.setReading: taken out on 2026-12-08; its road, on
    Qt's public template, is a ritual for each reading class."""
    from cutienator.QtSensors import QSensorBackend
    self._checkStub(QSensorBackend.setReading, '2026-12-08',
                    "'setReadings'", 'The road', "'setReading<T>'",
                    '11 other reading classes')
