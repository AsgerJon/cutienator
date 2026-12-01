"""
QmlMagnetometerReading binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmlmagnetometer_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QmlMagnetometerReading to be private: it declares the class in a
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
  from ..QtSensors import QMagnetometer, QSensorReading
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMagnetometer = WAIT['QMagnetometer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QmlMagnetometerReading(QmlSensorReading):
  """
  The cute side of Qt's QmlMagnetometerReading: a plain Python object
  standing in front of one C++ QmlMagnetometerReading.

  It is built on the cute 'QmlSensorReading', as Qt's QmlMagnetometerReading
  is built on Qt's QmlSensorReading, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QmlMagnetometerReading that has a ritual and that
  Python can call so far, 16 names in all: 'metaObject', 'tr', 'x', 'y', 'z',
  'calibrationLevel', 'xChanged', 'yChanged', 'zChanged',
  'calibrationLevelChanged', 'reading', 'readingUpdate',
  '_qt_property_m_x_offset', '_qt_property_m_y_offset',
  '_qt_property_m_z_offset', '_qt_property_m_calibrationLevel_offset'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QmlMagnetometerReading that Python can read are attributes, 1 in all:
  'm_sensor'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QmlMagnetometerReading::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QmlMagnetometerReading::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QmlMagnetometerReading::qt_qmlMarker_uncreatable()': one of
    Qt's own inner workings.
  - Qt's 'QmlMagnetometerReading::~QmlMagnetometerReading()': the destructor:
    Python never removes a C++ QmlMagnetometerReading.
  - Qt's 'QBindable<qreal> QmlMagnetometerReading::bindableX() const': gives
    a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.
  - Qt's 'QBindable<qreal> QmlMagnetometerReading::bindableY() const': gives
    a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.
  - Qt's 'QBindable<qreal> QmlMagnetometerReading::bindableZ() const': gives
    a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.
  - Qt's 'QBindable<qreal> QmlMagnetometerReading::bindableCalibrationLevel()
    const': gives a binding of Qt's properties, 'QBindable<qreal>', which has
    no cute class: the property is read and written by its own getter and
    setter.

  What has no ritual
  ------------------

  2 of the 27 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QmlMagnetometerReading is created at the first use, not by
    'QmlMagnetometerReading(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QmlMagnetometerReading.
  - Qt tells when it has removed the C++ QmlMagnetometerReading. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QmlMagnetometerReading that has no cute function yet,
    'bindableCalibrationLevel', 'bindableX', 'bindableY', 'bindableZ', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QmlMagnetometerReading, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QmlMagnetometerReading::QmlIsUncreatable' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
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
    Calls Qt's 'QString QmlMagnetometerReading::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlmagnetometerreading.html#tr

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
    #  QString QmlMagnetometerReading::tr(const char *s, const char *c, int
    #      n)
    return Rituals.call(
        'ritual_ZN22QmlMagnetometerReading2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def _qt_property_m_x_offset() -> int:
    """
    Calls Qt's 'size_t QmlMagnetometerReading::_qt_property_m_x_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometerreading.html
    """
    #  size_t QmlMagnetometerReading::_qt_property_m_x_offset()
    return Rituals.call(
        'ritual_ZN22QmlMagnetometerReading23_qt_property_m_x_offsetEv',
    )

  @staticmethod
  def _qt_property_m_y_offset() -> int:
    """
    Calls Qt's 'size_t QmlMagnetometerReading::_qt_property_m_y_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometerreading.html
    """
    #  size_t QmlMagnetometerReading::_qt_property_m_y_offset()
    return Rituals.call(
        'ritual_ZN22QmlMagnetometerReading23_qt_property_m_y_offsetEv',
    )

  @staticmethod
  def _qt_property_m_z_offset() -> int:
    """
    Calls Qt's 'size_t QmlMagnetometerReading::_qt_property_m_z_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometerreading.html
    """
    #  size_t QmlMagnetometerReading::_qt_property_m_z_offset()
    return Rituals.call(
        'ritual_ZN22QmlMagnetometerReading23_qt_property_m_z_offsetEv',
    )

  @staticmethod
  def _qt_property_m_calibrationLevel_offset() -> int:
    """
    Calls Qt's 'size_t
    QmlMagnetometerReading::_qt_property_m_calibrationLevel_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometerreading.html
    """
    #  size_t
    #      QmlMagnetometerReading::_qt_property_m_calibrationLevel_offset()
    return Rituals.call(
        'ritual_ZN22QmlMagnetometerReading38_qt_property_m_calibrationLevel'
        '_offsetEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlMagnetometerReading'
  #  The signals Qt declares in QmlMagnetometerReading, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'xChanged', 'yChanged', 'zChanged', 'calibrationLevelChanged',
  )

  #  A C++ QmlMagnetometerReading Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QmlMagnetometerReading'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlMagnetometerReading, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sensor = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sensor.GET
  def _getM_sensor(self) -> Optional[QMagnetometer]:
    """
    Reads Qt's data member 'QMagnetometer *
    QmlMagnetometerReading::m_sensor'.
    """
    #  reads the data member QMagnetometer * QmlMagnetometerReading::m_sensor
    address = self.uglySide.call(
        'ritual_get_22QmlMagnetometerReading8m_sensor',
    )
    from ..QtSensors import QMagnetometer
    return QMagnetometer._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QmlMagnetometerReading::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometerreading.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QmlMagnetometerReading::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QmlMagnetometerReading10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def x(self) -> float:
    """
    Calls Qt's 'qreal QmlMagnetometerReading::x() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlmagnetometerreading.html#x
    """
    #  qreal QmlMagnetometerReading::x() const
    return self.uglySide.call('ritual_ZNK22QmlMagnetometerReading1xEv')

  def y(self) -> float:
    """
    Calls Qt's 'qreal QmlMagnetometerReading::y() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlmagnetometerreading.html#y
    """
    #  qreal QmlMagnetometerReading::y() const
    return self.uglySide.call('ritual_ZNK22QmlMagnetometerReading1yEv')

  def z(self) -> float:
    """
    Calls Qt's 'qreal QmlMagnetometerReading::z() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlmagnetometerreading.html#z
    """
    #  qreal QmlMagnetometerReading::z() const
    return self.uglySide.call('ritual_ZNK22QmlMagnetometerReading1zEv')

  def calibrationLevel(self) -> float:
    """
    Calls Qt's 'qreal QmlMagnetometerReading::calibrationLevel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometerreading.html#calibrationLevel
    """
    #  qreal QmlMagnetometerReading::calibrationLevel() const
    return self.uglySide.call(
        'ritual_ZNK22QmlMagnetometerReading16calibrationLevelEv',
    )

  def reading(self) -> Optional[QSensorReading]:
    """
    Calls Qt's 'QSensorReading *QmlMagnetometerReading::reading() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometerreading.html#reading

    Returns
    -------

    Optional[QSensorReading]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSensorReading *QmlMagnetometerReading::reading() const
    ritual = 'ritual_ZNK22QmlMagnetometerReading7readingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QmlMagnetometerReading7readingEv'
    address = self.uglySide.call(ritual)
    from ..QtSensors import QSensorReading
    return QSensorReading._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sensor.SET
  def _setM_sensor(self, value: QMagnetometer) -> None:
    """
    Writes Qt's data member 'QMagnetometer *
    QmlMagnetometerReading::m_sensor'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtSensors import QMagnetometer
    if not isinstance(value, (QMagnetometer, NoneType)):
      raise TypeException('m_sensor', value, QMagnetometer, NoneType)
    #  writes the data member QMagnetometer *
    #      QmlMagnetometerReading::m_sensor
    self.uglySide.call(
        'ritual_set_22QmlMagnetometerReading8m_sensor',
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

  @overload(QMagnetometer)
  @overload(NoneType)
  def __init__(self, sensor: Optional[QMagnetometer]) -> None:
    """
    Notes what was given, for Qt's
    'QmlMagnetometerReading::QmlMagnetometerReading(QMagnetometer *sensor)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometerreading.html#QmlMagnetometerReading

    Parameters
    ----------

    sensor : Optional[QMagnetometer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QmlMagnetometerReading::QmlMagnetometerReading(QMagnetometer *sensor)
    self._noteCreation(QmlMagnetometerReading, lambda: Rituals.call(
        'ritual_ZN22QmlMagnetometerReadingC1EP13QMagnetometer',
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

  def xChanged(self) -> None:
    """
    Calls Qt's 'void QmlMagnetometerReading::xChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometerreading.html#xChanged
    """
    #  void QmlMagnetometerReading::xChanged()
    self.uglySide.call('ritual_ZN22QmlMagnetometerReading8xChangedEv')

  def yChanged(self) -> None:
    """
    Calls Qt's 'void QmlMagnetometerReading::yChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometerreading.html#yChanged
    """
    #  void QmlMagnetometerReading::yChanged()
    self.uglySide.call('ritual_ZN22QmlMagnetometerReading8yChangedEv')

  def zChanged(self) -> None:
    """
    Calls Qt's 'void QmlMagnetometerReading::zChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometerreading.html#zChanged
    """
    #  void QmlMagnetometerReading::zChanged()
    self.uglySide.call('ritual_ZN22QmlMagnetometerReading8zChangedEv')

  def calibrationLevelChanged(self) -> None:
    """
    Calls Qt's 'void QmlMagnetometerReading::calibrationLevelChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometerreading.html
    """
    #  void QmlMagnetometerReading::calibrationLevelChanged()
    self.uglySide.call(
        'ritual_ZN22QmlMagnetometerReading23calibrationLevelChangedEv',
    )

  def readingUpdate(self) -> None:
    """
    Calls Qt's 'void QmlMagnetometerReading::readingUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlmagnetometerreading.html#readingUpdate
    """
    #  void QmlMagnetometerReading::readingUpdate()
    ritual = 'ritual_ZN22QmlMagnetometerReading13readingUpdateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QmlMagnetometerReading13readingUpdateEv'
    self.uglySide.call(ritual)

  @staticmethod
  def bindableCalibrationLevel(*__, **_) -> Never:
    """
    Qt's 'QBindable<qreal> QmlMagnetometerReading::bindableCalibrationLevel()
    const': gives a binding of Qt's properties, 'QBindable<qreal>', which has
    no cute class: the property is read and written by its own getter and
    setter.
    """
    raise NotImplementedError(
        "'QmlMagnetometerReading.bindableCalibrationLevel' has no cute "
        "function yet. Qt's 'QBindable<qreal> "
        "QmlMagnetometerReading::bindableCalibrationLevel() const': gives a "
        "binding of Qt's properties, 'QBindable<qreal>', which has no cute "
        "class: the property is read and written by its own getter and "
        "setter.")

  @staticmethod
  def bindableX(*__, **_) -> Never:
    """
    Qt's 'QBindable<qreal> QmlMagnetometerReading::bindableX() const': gives
    a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QmlMagnetometerReading.bindableX' has no cute function yet. Qt's "
        "'QBindable<qreal> QmlMagnetometerReading::bindableX() const': "
        "gives a binding of Qt's properties, 'QBindable<qreal>', which has "
        "no cute class: the property is read and written by its own getter "
        "and setter.")

  @staticmethod
  def bindableY(*__, **_) -> Never:
    """
    Qt's 'QBindable<qreal> QmlMagnetometerReading::bindableY() const': gives
    a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QmlMagnetometerReading.bindableY' has no cute function yet. Qt's "
        "'QBindable<qreal> QmlMagnetometerReading::bindableY() const': "
        "gives a binding of Qt's properties, 'QBindable<qreal>', which has "
        "no cute class: the property is read and written by its own getter "
        "and setter.")

  @staticmethod
  def bindableZ(*__, **_) -> Never:
    """
    Qt's 'QBindable<qreal> QmlMagnetometerReading::bindableZ() const': gives
    a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QmlMagnetometerReading.bindableZ' has no cute function yet. Qt's "
        "'QBindable<qreal> QmlMagnetometerReading::bindableZ() const': "
        "gives a binding of Qt's properties, 'QBindable<qreal>', which has "
        "no cute class: the property is read and written by its own getter "
        "and setter.")
