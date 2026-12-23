"""
QSensorBackend binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/qsensorbackend.h, Qt 6.12.0. Changes made here are lost, save
#  'setReading', '_readingRitual' and '__kept_reading__', written by hand on
#  2026-12-14, and 'newReadingAvailable', written by hand on 2026-12-23, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QSensor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QSensorReading
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSensorReading = WAIT['QSensorReading']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSensorBackend(QObject):
  """
  The cute side of Qt's QSensorBackend: a plain Python object standing in
  front of one C++ QSensorBackend.

  It is built on the cute 'QObject', as Qt's QSensorBackend is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSensorBackend that has a ritual and that Python can
  call so far, 15 names in all: 'metaObject', 'tr', 'start', 'stop',
  'isFeatureSupported', 'addDataRate', 'setDataRates', 'addOutputRange',
  'setDescription', 'reading', 'sensor', 'newReadingAvailable',
  'sensorStopped', 'sensorBusy', 'sensorError'. It can be made from Python,
  in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSensorBackend::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QSensorBackend::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QSensorBackend::~QSensorBackend()': the destructor: Python never
    removes a C++ QSensorBackend.

  What has no ritual
  ------------------

  8 of the 27 functions Qt declares: 5 not a gap; 2 forbidden; 1 a template,
  'setReading', which is written by hand, on a ritual for each of Qt's 16
  reading classes.

  What to expect
  --------------

  - The C++ QSensorBackend is created at the first use, not by
    'QSensorBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QSensorBackend.
  - Qt tells when it has removed the C++ QSensorBackend. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - 'setReading' takes the class T, which C++ writes in angle brackets,
    from the class of the reading handed, or as a second argument after
    None: 'setReading(None, QTiltReading)'. Written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QSensorBackend::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QSensorBackend::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtSensors', 'ritual_ZN14QSensorBackend2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSensorBackend'

  #  The reading a program handed to 'setReading', which the sensor reads
  #  from then on: kept for as long as the backend. Written by hand on
  #  2026-12-14.
  __kept_reading__ = None

  #  A C++ QSensorBackend Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSensorBackend'

  #  The functions Qt calls itself that QSensorBackend is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'start': (
          ('_ZN14QSensorBackend5startEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'stop': (
          ('_ZN14QSensorBackend4stopEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'isFeatureSupported': (
          ('_ZNK14QSensorBackend18isFeatureSupportedEN7QSensor7FeatureE',
           ('bool', 'number', ''),
           (
               ('int', 'enum', 'QtSensors:QSensor.Feature'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSensorBackend::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSensorBackend::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QSensorBackend10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QSensor.Feature)
  def isFeatureSupported(self, feature: QSensor.Feature) -> bool:
    """
    Calls Qt's 'bool QSensorBackend::isFeatureSupported(QSensor::Feature
    feature) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsensorbackend.html#isFeatureSupported

    Parameters
    ----------

    feature : QSensor.Feature
      Passed on as its number.
    """
    #  bool QSensorBackend::isFeatureSupported(QSensor::Feature feature)
    #      const
    ritual = (
        'ritual_ZNK14QSensorBackend18isFeatureSupportedEN7QSensor7FeatureE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK14QSensorBackend18isFeatureSupportedEN7QSensor7Fea'
          'tureE')
    return self.uglySide.call(ritual, feature.value)

  def reading(self) -> Optional[QSensorReading]:
    """
    Calls Qt's 'QSensorReading *QSensorBackend::reading() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#reading

    Returns
    -------

    Optional[QSensorReading]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSensorReading *QSensorBackend::reading() const
    address = self.uglySide.call('ritual_ZNK14QSensorBackend7readingEv')
    from . import QSensorReading
    return QSensorReading._cuteAt(address)

  def sensor(self) -> Optional[QSensor]:
    """
    Calls Qt's 'QSensor *QSensorBackend::sensor() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#sensor

    Returns
    -------

    Optional[QSensor]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSensor *QSensorBackend::sensor() const
    address = self.uglySide.call('ritual_ZNK14QSensorBackend6sensorEv')
    return QSensor._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSensor)
  @overload(NoneType)
  def setDataRates(self, otherSensor: Optional[QSensor]) -> None:
    """
    Calls Qt's 'void QSensorBackend::setDataRates(const QSensor
    *otherSensor)'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#setDataRates

    Parameters
    ----------

    otherSensor : Optional[QSensor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSensorBackend::setDataRates(const QSensor *otherSensor)
    self.uglySide.call(
        'ritual_ZN14QSensorBackend12setDataRatesEPK7QSensor',
        self._addressOf(otherSensor),
    )

  @overload(str)
  def setDescription(self, description: str) -> None:
    """
    Calls Qt's 'void QSensorBackend::setDescription(const QString
    &description)'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#setDescription

    Parameters
    ----------

    description : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QSensorBackend::setDescription(const QString &description)
    self.uglySide.call(
        'ritual_ZN14QSensorBackend14setDescriptionERK7QString', description,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSensor)
  @overload(QSensor, QObject)
  @overload(QSensor, NoneType)
  def __init__(
      self,
      sensor: QSensor,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QSensorBackend::QSensorBackend(QSensor *sensor, QObject
    *parent)' at once: Qt watches the object from then on.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#QSensorBackend

    Parameters
    ----------

    sensor : QSensor
      Passed on as the address of its C++ object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QSensorBackend::QSensorBackend(QSensor *sensor, QObject *parent)
    self._noteCreation(QSensorBackend, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN14QSensorBackendC1EP7QSensorP7QObject',
        self._addressOf(sensor), self._addressOf(parent),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @AbstractCute
  def start(self) -> None:
    """
    Qt's 'void QSensorBackend::start()', an abstract method: a class built on
    QSensorBackend writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#start

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSensorBackend, as
      'super().start()': Qt has no 'start' of its own to run.
    """
    #  void QSensorBackend::start()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSensorBackend has no 'start' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN14QSensorBackend5startEv')

  @AbstractCute
  def stop(self) -> None:
    """
    Qt's 'void QSensorBackend::stop()', an abstract method: a class built on
    QSensorBackend writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#stop

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSensorBackend, as
      'super().stop()': Qt has no 'stop' of its own to run.
    """
    #  void QSensorBackend::stop()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSensorBackend has no 'stop' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN14QSensorBackend4stopEv')

  @overload(float, float)
  def addDataRate(self, min: float, max: float) -> None:
    """
    Calls Qt's 'void QSensorBackend::addDataRate(qreal min, qreal max)'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#addDataRate

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.
    """
    #  void QSensorBackend::addDataRate(qreal min, qreal max)
    self.uglySide.call('ritual_ZN14QSensorBackend11addDataRateEdd', min, max)

  @overload(float, float, float)
  def addOutputRange(self, min: float, max: float, accuracy: float) -> None:
    """
    Calls Qt's 'void QSensorBackend::addOutputRange(qreal min, qreal max,
    qreal accuracy)'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#addOutputRange

    Parameters
    ----------

    min : float
      Passed on as it is.

    max : float
      Passed on as it is.

    accuracy : float
      Passed on as it is.
    """
    #  void QSensorBackend::addOutputRange(qreal min, qreal max, qreal
    #      accuracy)
    self.uglySide.call(
        'ritual_ZN14QSensorBackend14addOutputRangeEddd', min, max, accuracy,
    )

  def newReadingAvailable(self) -> None:
    """
    Calls Qt's 'void QSensorBackend::newReadingAvailable()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsensorbackend.html#newReadingAvailable

    Raises
    ------

    RuntimeError
      The backend has no reading yet: 'setReading' comes first.
    """
    #  void QSensorBackend::newReadingAvailable()
    if QSensorBackend.reading(self) is None:
      #  Qt reads through it: by hand on 2026-12-23 (the ledger's P247).
      infoSpec = """%r has no reading to tell of: 'setReading' gives it
      one."""
      raise RuntimeError(' '.join((infoSpec % (self,)).split()))
    self.uglySide.call('ritual_ZN14QSensorBackend19newReadingAvailableEv')

  def sensorStopped(self) -> None:
    """
    Calls Qt's 'void QSensorBackend::sensorStopped()'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#sensorStopped
    """
    #  void QSensorBackend::sensorStopped()
    self.uglySide.call('ritual_ZN14QSensorBackend13sensorStoppedEv')

  @overload()
  @overload(bool)
  def sensorBusy(self, busy: bool = True) -> None:
    """
    Calls Qt's 'void QSensorBackend::sensorBusy(bool busy)'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#sensorBusy

    Parameters
    ----------

    busy : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QSensorBackend::sensorBusy(bool busy)
    self.uglySide.call('ritual_ZN14QSensorBackend10sensorBusyEb', busy)

  @overload(int)
  def sensorError(self, error: int) -> None:
    """
    Calls Qt's 'void QSensorBackend::sensorError(int error)'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#sensorError

    Parameters
    ----------

    error : int
      Passed on as it is.
    """
    #  void QSensorBackend::sensorError(int error)
    self.uglySide.call('ritual_ZN14QSensorBackend11sensorErrorEi', error)

  @classmethod
  def _readingRitual(cls, readingClass: type) -> tuple:
    """
    Gives the class T of Qt's 'setReading<T>' for a class of readings,
    and the ritual of that T. Written by hand on 2026-12-14. T is the
    first of Qt's 16 reading classes the class is, or is built on: Qt
    makes more readings of T itself, with 'new T(this)', so a class of
    Python built on QTiltReading is taken as QTiltReading.

    Raises
    ------

    TypeException
      The class is none of Qt's 16 reading classes and built on none.
    """
    names = (
        'QAccelerometerReading', 'QAmbientLightReading',
        'QAmbientTemperatureReading', 'QCompassReading',
        'QGyroscopeReading', 'QHumidityReading', 'QIRProximityReading',
        'QLidReading', 'QLightReading', 'QMagnetometerReading',
        'QOrientationReading', 'QPressureReading', 'QProximityReading',
        'QRotationReading', 'QTapReading', 'QTiltReading',
    )
    for one in getattr(readingClass, '__mro__', ()):
      name = one.__dict__.get('__qt_class__', None)
      if name in names:
        ritual = 'ritual_ZN14QSensorBackend10setReadingI%d%sEEPT_S3_'
        return one, ritual % (len(name), name)
    package = importlib.import_module(__package__)
    classes = [getattr(package, name) for name in names]
    raise TypeException('readingClass', readingClass, *classes)

  @overload(QSensorReading)
  def setReading(self, readingClass: QSensorReading) -> QSensorReading:
    """
    Calls Qt's 'template <typename T> T *QSensorBackend::setReading(T
    *readingClass)' with a reading the backend made itself, as C++'s
    'setReading<QTiltReading>(&m_reading)'. Written by hand on 2026-12-14
    (a stub before): T, which C++ writes in angle brackets, is taken from
    the class of the reading; see '_readingRitual'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#setReading

    Qt's template is public, and hands the reading and two more of the
    class T, which it makes with 'new T(this)', to QSensorBackend's
    private 'setReadings' itself. A backend calls this once, before it
    tells of a first reading with 'newReadingAvailable'.

    Parameters
    ----------

    readingClass : QSensorReading
      Passed on as the address of its C++ object, which the sensor reads
      from then on. The backend keeps the cute object for as long as it
      lives.

    Returns
    -------

    QSensorReading
      The reading handed, as Qt gives it back.

    Raises
    ------

    TypeException
      The reading is of none of Qt's 16 reading classes.
    """
    #  T *QSensorBackend::setReading<T>(T *readingClass)
    _, ritual = self._readingRitual(type(readingClass))
    self.uglySide.call(ritual, self._addressOf(readingClass))
    self.__kept_reading__ = readingClass
    return readingClass

  @overload(NoneType, type)
  @overload(QSensorReading, type)
  def setReading(
      self,
      readingClass: Optional[QSensorReading],
      T: type,
  ) -> QSensorReading:
    """
    Calls Qt's 'template <typename T> T *QSensorBackend::setReading(T
    *readingClass)' with the class T named, after the value, where C++
    writes it in angle brackets: 'setReading(None, QTiltReading)' is
    C++'s 'setReading<QTiltReading>(nullptr)', for which Qt makes the
    reading. Written by hand on 2026-12-14 (a stub before).

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#setReading

    Parameters
    ----------

    readingClass : Optional[QSensorReading]
      Passed on as the address of its C++ object. None is passed on as no
      object: Qt then makes a reading of the class T, which the backend
      of C++ owns.

    T : type
      One of Qt's 16 reading classes, as 'QTiltReading', or a class built
      on one, which is taken as that one.

    Returns
    -------

    QSensorReading
      The reading handed, or the cute object standing for the reading Qt
      made, of the class T: the one the backend writes its values into.

    Raises
    ------

    TypeException
      T is none of Qt's 16 reading classes and built on none, or the
      reading handed is no reading of the class T.
    """
    #  T *QSensorBackend::setReading<T>(T *readingClass)
    cuteClass, ritual = self._readingRitual(T)
    if readingClass is None:
      return cuteClass._cuteAt(self.uglySide.call(ritual, None))
    if not isinstance(readingClass, cuteClass):
      raise TypeException('readingClass', readingClass, cuteClass)
    self.uglySide.call(ritual, self._addressOf(readingClass))
    self.__kept_reading__ = readingClass
    return readingClass
