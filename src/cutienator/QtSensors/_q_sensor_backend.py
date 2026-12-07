"""
QSensorBackend binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensors/qsensorbackend.h, Qt 6.12.0. Changes made here are lost, save
#  'setReading', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QSensor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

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
  call so far, 17 names in all: 'metaObject', 'tr', 'start', 'stop',
  'isFeatureSupported', 'addDataRate', 'setDataRates', 'addOutputRange',
  'setDescription', 'reading', 'sensor', 'newReadingAvailable',
  'sensorStopped', 'sensorBusy', 'sensorError', 'setReadings', 'd_func'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSensorBackend::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QSensorBackend::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QSensorBackend::~QSensorBackend()': the destructor: Python never
    removes a C++ QSensorBackend.
  - Qt's 'const QSensorBackendPrivate *QSensorBackend::d_func() const': takes
    in Python what 'QSensorBackendPrivate *QSensorBackend::d_func()' takes.

  What has no ritual
  ------------------

  5 of the 27 functions Qt declares: 2 not a gap; 2 forbidden; 1 a template.

  What to expect
  --------------

  - The C++ QSensorBackend is created at the first use, not by
    'QSensorBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSensorBackend.
  - Qt tells when it has removed the C++ QSensorBackend. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Qt's template taking a class in angle brackets, 'setReading', is
    written by hand, in Python as Qt's inline lines, on 'setReadings' and
    no ritual of its own: the class comes after the reading, as
    'setReading<QAccelerometerReading>(nullptr)' is 'setReading(None,
    QAccelerometerReading)', and may be left out where a reading is given,
    whose class it then is, as 'setReading(reading)'. What is no class
    built on QSensorReading, and a reading of another class, are refused
    and never reach C++.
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

  @overload(QSensorReading, QSensorReading, QSensorReading)
  @overload(QSensorReading, QSensorReading, NoneType)
  @overload(QSensorReading, NoneType, QSensorReading)
  @overload(QSensorReading, NoneType, NoneType)
  @overload(NoneType, QSensorReading, QSensorReading)
  @overload(NoneType, QSensorReading, NoneType)
  @overload(NoneType, NoneType, QSensorReading)
  @overload(NoneType, NoneType, NoneType)
  def setReadings(
      self,
      device: Optional[QSensorReading],
      filter: Optional[QSensorReading],
      cache: Optional[QSensorReading],
  ) -> None:
    """
    Calls Qt's 'void QSensorBackend::setReadings(QSensorReading *device,
    QSensorReading *filter, QSensorReading *cache)'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#setReadings

    Parameters
    ----------

    device : Optional[QSensorReading]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    filter : Optional[QSensorReading]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    cache : Optional[QSensorReading]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSensorBackend::setReadings(QSensorReading *device,
    #      QSensorReading *filter, QSensorReading *cache)
    self.uglySide.call(
        'ritual_ZN14QSensorBackend11setReadingsEP14QSensorReadingS1_S1_',
        self._addressOf(device), self._addressOf(filter),
        self._addressOf(cache),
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
  @overload(NoneType)
  @overload(QSensor, QObject)
  @overload(QSensor, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      sensor: Optional[QSensor],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSensorBackend::QSensorBackend(QSensor
    *sensor, QObject *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#QSensorBackend

    Parameters
    ----------

    sensor : Optional[QSensor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QSensorBackend::QSensorBackend(QSensor *sensor, QObject *parent)
    self._noteCreation(QSensorBackend, lambda: Rituals.callFrom(
        'QtSensors', 'ritual_ZN14QSensorBackendC1EP7QSensorP7QObject',
        self._addressOf(sensor), self._addressOf(parent, 'QObject'),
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

  @abstract
  def start(self) -> None:
    """
    Qt's 'void QSensorBackend::start()', an abstract method: a class built on
    QSensorBackend writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#start
    """

  @abstract
  def stop(self) -> None:
    """
    Qt's 'void QSensorBackend::stop()', an abstract method: a class built on
    QSensorBackend writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#stop
    """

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
    """
    #  void QSensorBackend::newReadingAvailable()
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QSensorBackendPrivate *QSensorBackend::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QSensorBackendPrivate *', as a number;
      None when Qt gave back no address.
    """
    #  QSensorBackendPrivate *QSensorBackend::d_func()
    return self.uglySide.call('ritual_ZN14QSensorBackend6d_funcEv')

  @overload(QSensorReading)
  def setReading(self, readingClass: QSensorReading) -> QSensorReading:
    """
    Sets up the readings of the sensor, the backend having made one, as
    Qt's template 'T *QSensorBackend::setReading<T>(T *readingClass)'
    where C++ takes 'T' from the argument: 'setReading(reading)'. The
    class of the readings is that of the reading given: it is
    'setReading(reading, type(reading))'; see there. Written by hand.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#setReading
    """
    return self.setReading(readingClass, type(readingClass))

  @overload(QSensorReading, type)
  @overload(NoneType, type)
  def setReading(
      self,
      readingClass: Optional[QSensorReading],
      cls: type,
  ) -> QSensorReading:
    """
    Sets up the readings of the sensor, as Qt's template 'T
    *QSensorBackend::setReading<T>(T *readingClass)': the class C++
    writes in angle brackets comes after the reading, so
    'setReading<QAccelerometerReading>(nullptr)' is 'setReading(None,
    QAccelerometerReading)'. Written by hand, in Python as Qt's inline
    lines, on 'setReadings' and no ritual of its own.

    As in C++: where no reading is given, one is made, 'cls(self)'; two
    more are made the same way, the one Qt hands the filters and the one
    the sensor shows; and 'setReadings' is called with the three. Each
    reading made has this backend for its parent, so Qt removes it with
    the backend.

    Qt's own words: https://doc.qt.io/qt-6/qsensorbackend.html#setReading

    Parameters
    ----------

    readingClass : Optional[QSensorReading]
      The reading the backend writes what it measures into, or None to
      have one made.

    cls : type
      The class of the readings, C++'s 'T': a class built on
      QSensorReading that is made with a parent, as
      'QAccelerometerReading'.

    Returns
    -------

    QSensorReading
      The reading the backend writes into: the one given, or the one
      made. 'reading' gives it again.

    Raises
    ------

    TypeError
      'cls' is no class built on QSensorReading, which the C++ compiler
      refuses.

    TypeException
      'readingClass' is no reading of 'cls', which the C++ compiler
      refuses. Neither reaches C++.
    """
    from worktoy.waitaminute import TypeException
    from . import QSensorReading
    if not issubclass(cls, QSensorReading):
      infoSpec = """Qt's 'QSensorBackend::setReading' takes a class of
      readings, one built on QSensorReading, not '%s'."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    if readingClass is None:
      readingClass = cls(self)
    elif not isinstance(readingClass, cls):
      raise TypeException('readingClass', readingClass, cls)
    #  void setReadings(QSensorReading *device, QSensorReading *filter,
    #      QSensorReading *cache)
    self.setReadings(readingClass, cls(self), cls(self))
    return readingClass
