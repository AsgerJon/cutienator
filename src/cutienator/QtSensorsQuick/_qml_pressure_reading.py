"""
QmlPressureReading binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmlpressuresensor_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QmlPressureReading to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QmlSensorReading

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtSensors import QPressureSensor, QSensorReading
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPressureSensor = WAIT['QPressureSensor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QmlPressureReading(QmlSensorReading):
  """
  The cute side of Qt's QmlPressureReading: a plain Python object standing in
  front of one C++ QmlPressureReading.

  It is built on the cute 'QmlSensorReading', as Qt's QmlPressureReading is
  built on Qt's QmlSensorReading, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QmlPressureReading that has a ritual and that Python
  can call so far, 10 names in all: 'metaObject', 'tr', 'pressure',
  'temperature', 'pressureChanged', 'temperatureChanged', 'reading',
  'readingUpdate', '_qt_property_m_pressure_offset',
  '_qt_property_m_temperature_offset'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QmlPressureReading that Python can
  read are attributes, 1 in all: 'm_sensor'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QmlPressureReading::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QmlPressureReading::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'void QmlPressureReading::qt_qmlMarker_uncreatable()': one of Qt's
    own inner workings.
  - Qt's 'QmlPressureReading::~QmlPressureReading()': the destructor: Python
    never removes a C++ QmlPressureReading.
  - Qt's 'QBindable<qreal> QmlPressureReading::bindablePressure() const':
    gives a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.
  - Qt's 'QBindable<qreal> QmlPressureReading::bindableTemperature() const':
    gives a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.

  What has no ritual
  ------------------

  2 of the 19 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QmlPressureReading is created at the first use, not by
    'QmlPressureReading(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QmlPressureReading.
  - Qt tells when it has removed the C++ QmlPressureReading. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QmlPressureReading that has no cute function yet,
    'bindablePressure', 'bindableTemperature', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QmlPressureReading, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QmlPressureReading::QmlIsUncreatable' of Qt, with the 1 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    yes = Kee[int](1)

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
    Calls Qt's 'QString QmlPressureReading::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlpressurereading.html#tr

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
    #  QString QmlPressureReading::tr(const char *s, const char *c, int n)
    return Rituals.call(
        'ritual_ZN18QmlPressureReading2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def _qt_property_m_pressure_offset() -> int:
    """
    Calls Qt's 'size_t QmlPressureReading::_qt_property_m_pressure_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlpressurereading.html
    """
    #  size_t QmlPressureReading::_qt_property_m_pressure_offset()
    return Rituals.call(
        'ritual_ZN18QmlPressureReading30_qt_property_m_pressure_offsetEv',
    )

  @staticmethod
  def _qt_property_m_temperature_offset() -> int:
    """
    Calls Qt's 'size_t
    QmlPressureReading::_qt_property_m_temperature_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlpressurereading.html
    """
    #  size_t QmlPressureReading::_qt_property_m_temperature_offset()
    return Rituals.call(
        'ritual_ZN18QmlPressureReading33_qt_property_m_temperature_offsetEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlPressureReading'
  #  The signals Qt declares in QmlPressureReading, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('pressureChanged', 'temperatureChanged')

  #  A C++ QmlPressureReading Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QmlPressureReading'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlPressureReading, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sensor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sensor.GET
  def _getM_sensor(self) -> Optional[QPressureSensor]:
    """
    Reads Qt's data member 'QPressureSensor * QmlPressureReading::m_sensor'.
    """
    #  reads the data member QPressureSensor * QmlPressureReading::m_sensor
    address = self.uglySide.call('ritual_get_18QmlPressureReading8m_sensor')
    from ..QtSensors import QPressureSensor
    return QPressureSensor._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QmlPressureReading::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlpressurereading.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QmlPressureReading::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QmlPressureReading10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def pressure(self) -> float:
    """
    Calls Qt's 'qreal QmlPressureReading::pressure() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlpressurereading.html#pressure
    """
    #  qreal QmlPressureReading::pressure() const
    return self.uglySide.call('ritual_ZNK18QmlPressureReading8pressureEv')

  def temperature(self) -> float:
    """
    Calls Qt's 'qreal QmlPressureReading::temperature() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlpressurereading.html#temperature
    """
    #  qreal QmlPressureReading::temperature() const
    return self.uglySide.call(
        'ritual_ZNK18QmlPressureReading11temperatureEv',
    )

  def reading(self) -> Optional[QSensorReading]:
    """
    Calls Qt's 'QSensorReading *QmlPressureReading::reading() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlpressurereading.html#reading

    Returns
    -------

    Optional[QSensorReading]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSensorReading *QmlPressureReading::reading() const
    ritual = 'ritual_ZNK18QmlPressureReading7readingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QmlPressureReading7readingEv'
    address = self.uglySide.call(ritual)
    from ..QtSensors import QSensorReading
    return QSensorReading._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sensor.SET
  def _setM_sensor(self, value: QPressureSensor) -> None:
    """
    Writes Qt's data member 'QPressureSensor * QmlPressureReading::m_sensor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtSensors import QPressureSensor
    if not isinstance(value, (QPressureSensor, NoneType)):
      raise TypeException('m_sensor', value, QPressureSensor, NoneType)
    #  writes the data member QPressureSensor * QmlPressureReading::m_sensor
    self.uglySide.call(
        'ritual_set_18QmlPressureReading8m_sensor', self._addressOf(value),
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

  @overload(QPressureSensor)
  @overload(NoneType)
  def __init__(self, sensor: Optional[QPressureSensor]) -> None:
    """
    Notes what was given, for Qt's
    'QmlPressureReading::QmlPressureReading(QPressureSensor *sensor)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlpressurereading.html#QmlPressureReading

    Parameters
    ----------

    sensor : Optional[QPressureSensor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QmlPressureReading::QmlPressureReading(QPressureSensor *sensor)
    self._noteCreation(QmlPressureReading, lambda: Rituals.call(
        'ritual_ZN18QmlPressureReadingC1EP15QPressureSensor',
        self._addressOf(sensor),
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

  def pressureChanged(self) -> None:
    """
    Calls Qt's 'void QmlPressureReading::pressureChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlpressurereading.html#pressureChanged
    """
    #  void QmlPressureReading::pressureChanged()
    self.uglySide.call('ritual_ZN18QmlPressureReading15pressureChangedEv')

  def temperatureChanged(self) -> None:
    """
    Calls Qt's 'void QmlPressureReading::temperatureChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlpressurereading.html#temperatureChanged
    """
    #  void QmlPressureReading::temperatureChanged()
    self.uglySide.call('ritual_ZN18QmlPressureReading18temperatureChangedEv')

  def readingUpdate(self) -> None:
    """
    Calls Qt's 'void QmlPressureReading::readingUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlpressurereading.html#readingUpdate
    """
    #  void QmlPressureReading::readingUpdate()
    ritual = 'ritual_ZN18QmlPressureReading13readingUpdateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QmlPressureReading13readingUpdateEv'
    self.uglySide.call(ritual)

  @staticmethod
  def bindablePressure(*__, **_) -> Never:
    """
    Qt's 'QBindable<qreal> QmlPressureReading::bindablePressure() const':
    gives a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QmlPressureReading.bindablePressure' has no cute function yet. "
        "Qt's 'QBindable<qreal> QmlPressureReading::bindablePressure() "
        "const': gives a binding of Qt's properties, 'QBindable<qreal>', "
        "which has no cute class: the property is read and written by its "
        "own getter and setter.")

  @staticmethod
  def bindableTemperature(*__, **_) -> Never:
    """
    Qt's 'QBindable<qreal> QmlPressureReading::bindableTemperature() const':
    gives a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QmlPressureReading.bindableTemperature' has no cute function yet. "
        "Qt's 'QBindable<qreal> QmlPressureReading::bindableTemperature() "
        "const': gives a binding of Qt's properties, 'QBindable<qreal>', "
        "which has no cute class: the property is read and written by its "
        "own getter and setter.")
