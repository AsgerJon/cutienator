"""
QmlRotationSensorReading binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSensorsQuick/6.12.0/QtSensorsQuick/private/qmlrotationsensor_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QmlRotationSensorReading to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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
  from ..QtSensors import QRotationSensor, QSensorReading
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRotationSensor = WAIT['QRotationSensor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QmlRotationSensorReading(QmlSensorReading):
  """
  The cute side of Qt's QmlRotationSensorReading: a plain Python object
  standing in front of one C++ QmlRotationSensorReading.

  It is built on the cute 'QmlSensorReading', as Qt's
  QmlRotationSensorReading is built on Qt's QmlSensorReading, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QmlRotationSensorReading that has a ritual and that
  Python can call so far, 13 names in all: 'metaObject', 'tr', 'x', 'y', 'z',
  'xChanged', 'yChanged', 'zChanged', 'reading', 'readingUpdate',
  '_qt_property_m_x_offset', '_qt_property_m_y_offset',
  '_qt_property_m_z_offset'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QmlRotationSensorReading that Python
  can read are attributes, 1 in all: 'm_sensor'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QmlRotationSensorReading::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QmlRotationSensorReading::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QmlRotationSensorReading::qt_qmlMarker_uncreatable()': one of
    Qt's own inner workings.
  - Qt's 'QmlRotationSensorReading::~QmlRotationSensorReading()': the
    destructor: Python never removes a C++ QmlRotationSensorReading.
  - Qt's 'QBindable<qreal> QmlRotationSensorReading::bindableX() const':
    gives a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.
  - Qt's 'QBindable<qreal> QmlRotationSensorReading::bindableY() const':
    gives a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.
  - Qt's 'QBindable<qreal> QmlRotationSensorReading::bindableZ() const':
    gives a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.

  What has no ritual
  ------------------

  2 of the 23 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QmlRotationSensorReading is created at the first use, not by
    'QmlRotationSensorReading(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QmlRotationSensorReading.
  - Qt tells when it has removed the C++ QmlRotationSensorReading. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QmlRotationSensorReading that has no cute function yet,
    'bindableX', 'bindableY', 'bindableZ', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QmlRotationSensorReading, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QmlRotationSensorReading::QmlIsUncreatable' of Qt, with the 1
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
    Calls Qt's 'QString QmlRotationSensorReading::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlrotationsensorreading.html#tr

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
    #  QString QmlRotationSensorReading::tr(const char *s, const char *c, int
    #      n)
    return Rituals.call(
        'ritual_ZN24QmlRotationSensorReading2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def _qt_property_m_x_offset() -> int:
    """
    Calls Qt's 'size_t QmlRotationSensorReading::_qt_property_m_x_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlrotationsensorreading.html
    """
    #  size_t QmlRotationSensorReading::_qt_property_m_x_offset()
    return Rituals.call(
        'ritual_ZN24QmlRotationSensorReading23_qt_property_m_x_offsetEv',
    )

  @staticmethod
  def _qt_property_m_y_offset() -> int:
    """
    Calls Qt's 'size_t QmlRotationSensorReading::_qt_property_m_y_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlrotationsensorreading.html
    """
    #  size_t QmlRotationSensorReading::_qt_property_m_y_offset()
    return Rituals.call(
        'ritual_ZN24QmlRotationSensorReading23_qt_property_m_y_offsetEv',
    )

  @staticmethod
  def _qt_property_m_z_offset() -> int:
    """
    Calls Qt's 'size_t QmlRotationSensorReading::_qt_property_m_z_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlrotationsensorreading.html
    """
    #  size_t QmlRotationSensorReading::_qt_property_m_z_offset()
    return Rituals.call(
        'ritual_ZN24QmlRotationSensorReading23_qt_property_m_z_offsetEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlRotationSensorReading'
  #  The signals Qt declares in QmlRotationSensorReading, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('xChanged', 'yChanged', 'zChanged')

  #  A C++ QmlRotationSensorReading Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QmlRotationSensorReading'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlRotationSensorReading, each read and written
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
  def _getM_sensor(self) -> Optional[QRotationSensor]:
    """
    Reads Qt's data member 'QRotationSensor *
    QmlRotationSensorReading::m_sensor'.
    """
    #  reads the data member QRotationSensor *
    #      QmlRotationSensorReading::m_sensor
    address = self.uglySide.call(
        'ritual_get_24QmlRotationSensorReading8m_sensor',
    )
    from ..QtSensors import QRotationSensor
    return QRotationSensor._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QmlRotationSensorReading::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlrotationsensorreading.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QmlRotationSensorReading::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QmlRotationSensorReading10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def x(self) -> float:
    """
    Calls Qt's 'qreal QmlRotationSensorReading::x() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlrotationsensorreading.html#x
    """
    #  qreal QmlRotationSensorReading::x() const
    return self.uglySide.call('ritual_ZNK24QmlRotationSensorReading1xEv')

  def y(self) -> float:
    """
    Calls Qt's 'qreal QmlRotationSensorReading::y() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlrotationsensorreading.html#y
    """
    #  qreal QmlRotationSensorReading::y() const
    return self.uglySide.call('ritual_ZNK24QmlRotationSensorReading1yEv')

  def z(self) -> float:
    """
    Calls Qt's 'qreal QmlRotationSensorReading::z() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlrotationsensorreading.html#z
    """
    #  qreal QmlRotationSensorReading::z() const
    return self.uglySide.call('ritual_ZNK24QmlRotationSensorReading1zEv')

  def reading(self) -> Optional[QSensorReading]:
    """
    Calls Qt's 'QSensorReading *QmlRotationSensorReading::reading() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlrotationsensorreading.html#reading

    Returns
    -------

    Optional[QSensorReading]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSensorReading *QmlRotationSensorReading::reading() const
    ritual = 'ritual_ZNK24QmlRotationSensorReading7readingEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK24QmlRotationSensorReading7readingEv'
    address = self.uglySide.call(ritual)
    from ..QtSensors import QSensorReading
    return QSensorReading._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sensor.SET
  def _setM_sensor(self, value: QRotationSensor) -> None:
    """
    Writes Qt's data member 'QRotationSensor *
    QmlRotationSensorReading::m_sensor'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtSensors import QRotationSensor
    if not isinstance(value, (QRotationSensor, NoneType)):
      raise TypeException('m_sensor', value, QRotationSensor, NoneType)
    #  writes the data member QRotationSensor *
    #      QmlRotationSensorReading::m_sensor
    self.uglySide.call(
        'ritual_set_24QmlRotationSensorReading8m_sensor',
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

  @overload(QRotationSensor)
  @overload(NoneType)
  def __init__(self, sensor: Optional[QRotationSensor]) -> None:
    """
    Notes what was given, for Qt's
    'QmlRotationSensorReading::QmlRotationSensorReading(QRotationSensor
    *sensor)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlrotationsensorreading.html

    Parameters
    ----------

    sensor : Optional[QRotationSensor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QmlRotationSensorReading::QmlRotationSensorReading(QRotationSensor
    #      *sensor)
    self._noteCreation(QmlRotationSensorReading, lambda: Rituals.call(
        'ritual_ZN24QmlRotationSensorReadingC1EP15QRotationSensor',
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
    Calls Qt's 'void QmlRotationSensorReading::xChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlrotationsensorreading.html#xChanged
    """
    #  void QmlRotationSensorReading::xChanged()
    self.uglySide.call('ritual_ZN24QmlRotationSensorReading8xChangedEv')

  def yChanged(self) -> None:
    """
    Calls Qt's 'void QmlRotationSensorReading::yChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlrotationsensorreading.html#yChanged
    """
    #  void QmlRotationSensorReading::yChanged()
    self.uglySide.call('ritual_ZN24QmlRotationSensorReading8yChangedEv')

  def zChanged(self) -> None:
    """
    Calls Qt's 'void QmlRotationSensorReading::zChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlrotationsensorreading.html#zChanged
    """
    #  void QmlRotationSensorReading::zChanged()
    self.uglySide.call('ritual_ZN24QmlRotationSensorReading8zChangedEv')

  def readingUpdate(self) -> None:
    """
    Calls Qt's 'void QmlRotationSensorReading::readingUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlrotationsensorreading.html#readingUpdate
    """
    #  void QmlRotationSensorReading::readingUpdate()
    ritual = 'ritual_ZN24QmlRotationSensorReading13readingUpdateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QmlRotationSensorReading13readingUpdateEv'
    self.uglySide.call(ritual)

  @staticmethod
  def bindableX(*__, **_) -> Never:
    """
    Qt's 'QBindable<qreal> QmlRotationSensorReading::bindableX() const':
    gives a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QmlRotationSensorReading.bindableX' has no cute function yet. "
        "Qt's 'QBindable<qreal> QmlRotationSensorReading::bindableX() "
        "const': gives a binding of Qt's properties, 'QBindable<qreal>', "
        "which has no cute class: the property is read and written by its "
        "own getter and setter.")

  @staticmethod
  def bindableY(*__, **_) -> Never:
    """
    Qt's 'QBindable<qreal> QmlRotationSensorReading::bindableY() const':
    gives a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QmlRotationSensorReading.bindableY' has no cute function yet. "
        "Qt's 'QBindable<qreal> QmlRotationSensorReading::bindableY() "
        "const': gives a binding of Qt's properties, 'QBindable<qreal>', "
        "which has no cute class: the property is read and written by its "
        "own getter and setter.")

  @staticmethod
  def bindableZ(*__, **_) -> Never:
    """
    Qt's 'QBindable<qreal> QmlRotationSensorReading::bindableZ() const':
    gives a binding of Qt's properties, 'QBindable<qreal>', which has no cute
    class: the property is read and written by its own getter and setter.
    """
    raise NotImplementedError(
        "'QmlRotationSensorReading.bindableZ' has no cute function yet. "
        "Qt's 'QBindable<qreal> QmlRotationSensorReading::bindableZ() "
        "const': gives a binding of Qt's properties, 'QBindable<qreal>', "
        "which has no cute class: the property is read and written by its "
        "own getter and setter.")
