"""
QmlAmbientTemperatureReading binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmlambienttemperaturesensor_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QmlAmbientTemperatureReading to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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
  from ..QtSensors import QAmbientTemperatureSensor, QSensorReading
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAmbientTemperatureSensor = WAIT['QAmbientTemperatureSensor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QmlAmbientTemperatureReading(QmlSensorReading):
  """
  The cute side of Qt's QmlAmbientTemperatureReading: a plain Python object
  standing in front of one C++ QmlAmbientTemperatureReading.

  It is built on the cute 'QmlSensorReading', as Qt's
  QmlAmbientTemperatureReading is built on Qt's QmlSensorReading, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QmlAmbientTemperatureReading that has a ritual and
  that Python can call so far, 7 names in all: 'metaObject', 'tr',
  'temperature', 'temperatureChanged', 'reading', 'readingUpdate',
  '_qt_property_m_temperature_offset'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QmlAmbientTemperatureReading that
  Python can read are attributes, 1 in all: 'm_sensor'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QmlAmbientTemperatureReading::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QmlAmbientTemperatureReading::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QmlAmbientTemperatureReading::qt_qmlMarker_uncreatable()': one
    of Qt's own inner workings.
  - Qt's 'QmlAmbientTemperatureReading::~QmlAmbientTemperatureReading()': the
    destructor: Python never removes a C++ QmlAmbientTemperatureReading.
  - Qt's 'QBindable<qreal>
    QmlAmbientTemperatureReading::bindableTemperature() const': gives a
    binding of Qt's properties, 'QBindable<qreal>', which has no cute class:
    the property is read and written by its own getter and setter.

  What has no ritual
  ------------------

  2 of the 15 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QmlAmbientTemperatureReading is created at the first use, not by
    'QmlAmbientTemperatureReading(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QmlAmbientTemperatureReading.
  - Qt tells when it has removed the C++ QmlAmbientTemperatureReading. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QmlAmbientTemperatureReading that has no cute function
    yet, 'bindableTemperature', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QmlAmbientTemperatureReading, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QmlAmbientTemperatureReading::QmlIsUncreatable' of Qt, with the
    1 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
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
    Calls Qt's 'QString QmlAmbientTemperatureReading::tr(const char *s, const
    char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlambienttemperaturereading.html#tr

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
    #  QString QmlAmbientTemperatureReading::tr(const char *s, const char *c,
    #      int n)
    return Rituals.call(
        'ritual_ZN28QmlAmbientTemperatureReading2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def _qt_property_m_temperature_offset() -> int:
    """
    Calls Qt's 'size_t
    QmlAmbientTemperatureReading::_qt_property_m_temperature_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlambienttemperaturereading.html
    """
    #  size_t
    #      QmlAmbientTemperatureReading::_qt_property_m_temperature_offset()
    return Rituals.call(
        'ritual_ZN28QmlAmbientTemperatureReading33_qt_property_m_temperatur'
        'e_offsetEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlAmbientTemperatureReading'
  #  The signals Qt declares in QmlAmbientTemperatureReading, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('temperatureChanged',)

  #  A C++ QmlAmbientTemperatureReading Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QmlAmbientTemperatureReading'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlAmbientTemperatureReading, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_sensor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sensor.GET
  def _getM_sensor(self) -> Optional[QAmbientTemperatureSensor]:
    """
    Reads Qt's data member 'QAmbientTemperatureSensor *
    QmlAmbientTemperatureReading::m_sensor'.
    """
    #  reads the data member QAmbientTemperatureSensor *
    #      QmlAmbientTemperatureReading::m_sensor
    address = self.uglySide.call(
        'ritual_get_28QmlAmbientTemperatureReading8m_sensor',
    )
    from ..QtSensors import QAmbientTemperatureSensor
    return QAmbientTemperatureSensor._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QmlAmbientTemperatureReading::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlambienttemperaturereading.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QmlAmbientTemperatureReading::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK28QmlAmbientTemperatureReading10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def temperature(self) -> float:
    """
    Calls Qt's 'qreal QmlAmbientTemperatureReading::temperature() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlambienttemperaturereading.html#temperature
    """
    #  qreal QmlAmbientTemperatureReading::temperature() const
    return self.uglySide.call(
        'ritual_ZNK28QmlAmbientTemperatureReading11temperatureEv',
    )

  def reading(self) -> Optional[QSensorReading]:
    """
    Calls Qt's 'QSensorReading *QmlAmbientTemperatureReading::reading()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlambienttemperaturereading.html#reading

    Returns
    -------

    Optional[QSensorReading]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSensorReading *QmlAmbientTemperatureReading::reading() const
    ritual = 'ritual_ZNK28QmlAmbientTemperatureReading7readingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK28QmlAmbientTemperatureReading7readingEv'
    address = self.uglySide.call(ritual)
    from ..QtSensors import QSensorReading
    return QSensorReading._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sensor.SET
  def _setM_sensor(self, value: QAmbientTemperatureSensor) -> None:
    """
    Writes Qt's data member 'QAmbientTemperatureSensor *
    QmlAmbientTemperatureReading::m_sensor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtSensors import QAmbientTemperatureSensor
    if not isinstance(value, (QAmbientTemperatureSensor, NoneType)):
      raise TypeException(
          'm_sensor', value, QAmbientTemperatureSensor, NoneType)
    #  writes the data member QAmbientTemperatureSensor *
    #      QmlAmbientTemperatureReading::m_sensor
    self.uglySide.call(
        'ritual_set_28QmlAmbientTemperatureReading8m_sensor',
        self._addressOf(value),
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

  @overload(QAmbientTemperatureSensor)
  @overload(NoneType)
  def __init__(self, sensor: Optional[QAmbientTemperatureSensor]) -> None:
    """
    Notes what was given, for Qt's
    'QmlAmbientTemperatureReading::QmlAmbientTemperatureReading(
    QAmbientTemperatureSensor *sensor)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlambienttemperaturereading.html

    Parameters
    ----------

    sensor : Optional[QAmbientTemperatureSensor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QmlAmbientTemperatureReading::QmlAmbientTemperatureReading(
    #      QAmbientTemperatureSensor *sensor)
    self._noteCreation(QmlAmbientTemperatureReading, lambda: Rituals.call(
        'ritual_ZN28QmlAmbientTemperatureReadingC1EP25QAmbientTemperatureSe'
        'nsor',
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

  def temperatureChanged(self) -> None:
    """
    Calls Qt's 'void QmlAmbientTemperatureReading::temperatureChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlambienttemperaturereading.html
    """
    #  void QmlAmbientTemperatureReading::temperatureChanged()
    self.uglySide.call(
        'ritual_ZN28QmlAmbientTemperatureReading18temperatureChangedEv',
    )

  def readingUpdate(self) -> None:
    """
    Calls Qt's 'void QmlAmbientTemperatureReading::readingUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlambienttemperaturereading.html#readingUpdate
    """
    #  void QmlAmbientTemperatureReading::readingUpdate()
    ritual = 'ritual_ZN28QmlAmbientTemperatureReading13readingUpdateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN28QmlAmbientTemperatureReading13readingUpdateEv'
    self.uglySide.call(ritual)

  @staticmethod
  def bindableTemperature(*__, **_) -> Never:
    """
    Qt's 'QBindable<qreal>
    QmlAmbientTemperatureReading::bindableTemperature() const': gives a
    binding of Qt's properties, 'QBindable<qreal>', which has no cute class:
    the property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QmlAmbientTemperatureReading.bindableTemperature' has no cute "
        "function yet. Qt's 'QBindable<qreal> "
        "QmlAmbientTemperatureReading::bindableTemperature() const': gives "
        "a binding of Qt's properties, 'QBindable<qreal>', which has no "
        "cute class: the property is read and written by its own getter and "
        "setter.")
