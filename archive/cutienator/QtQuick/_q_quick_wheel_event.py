"""
QQuickWheelEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickevents_p_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickWheelEvent to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPoint
  from ..QtGui import QPointingDevice, QWheelEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWheelEvent = WAIT['QWheelEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickWheelEvent(QObject):
  """
  The cute side of Qt's QQuickWheelEvent: a plain Python object standing in
  front of one C++ QQuickWheelEvent.

  It is built on the cute 'QObject', as Qt's QQuickWheelEvent is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickWheelEvent that has a ritual and that Python
  can call so far, 14 names in all: 'metaObject', 'tr', 'reset',
  'pointingDevice', 'x', 'y', 'angleDelta', 'pixelDelta', 'buttons',
  'modifiers', 'phase', 'inverted', 'isAccepted', 'setAccepted'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickWheelEvent that Python can read are attributes, 10 in all: '_device',
  '_x', '_y', '_angleDelta', '_pixelDelta', '_buttons', '_modifiers',
  '_phase', '_inverted', '_accepted'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickWheelEvent::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQuickWheelEvent::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickWheelEvent::qt_qmlMarker_uncreatable()': one of Qt's own
    inner workings.

  What has no ritual
  ------------------

  2 of the 20 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickWheelEvent is created at the first use, not by
    'QQuickWheelEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickWheelEvent.
  - Qt tells when it has removed the C++ QQuickWheelEvent. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickWheelEvent, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class QmlIsUncreatable(CuteNum, scoped=True):
    """
    The enum 'QQuickWheelEvent::QmlIsUncreatable' of Qt, with the 1 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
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
    Calls Qt's 'QString QQuickWheelEvent::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwheelevent.html#tr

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
    #  QString QQuickWheelEvent::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QQuickWheelEvent2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickWheelEvent'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickWheelEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  _device = Field()
  _x = Field()
  _y = Field()
  _angleDelta = Field()
  _pixelDelta = Field()
  _buttons = Field()
  _modifiers = Field()
  _phase = Field()
  _inverted = Field()
  _accepted = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_device.GET
  def _getDevice(self) -> Optional[QPointingDevice]:
    """
    Reads Qt's data member 'const QPointingDevice *
    QQuickWheelEvent::_device'.
    """
    #  reads the data member const QPointingDevice *
    #      QQuickWheelEvent::_device
    address = self.uglySide.call('ritual_get_16QQuickWheelEvent7_device')
    from ..QtGui import QPointingDevice
    return QPointingDevice._cuteAt(address)

  @_x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickWheelEvent::_x'.
    """
    #  reads the data member qreal QQuickWheelEvent::_x
    return self.uglySide.call('ritual_get_16QQuickWheelEvent2_x')

  @_y.GET
  def _getY(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickWheelEvent::_y'.
    """
    #  reads the data member qreal QQuickWheelEvent::_y
    return self.uglySide.call('ritual_get_16QQuickWheelEvent2_y')

  @_angleDelta.GET
  def _getAngleDelta(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QQuickWheelEvent::_angleDelta' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickWheelEvent. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint QQuickWheelEvent::_angleDelta
    address = self.uglySide.call(
        'ritual_get_16QQuickWheelEvent11_angleDelta',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @_pixelDelta.GET
  def _getPixelDelta(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QQuickWheelEvent::_pixelDelta' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickWheelEvent. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint QQuickWheelEvent::_pixelDelta
    address = self.uglySide.call(
        'ritual_get_16QQuickWheelEvent11_pixelDelta',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @_buttons.GET
  def _getButtons(self) -> Qt.MouseButtons:
    """
    Reads Qt's data member 'Qt::MouseButtons QQuickWheelEvent::_buttons'.
    """
    #  reads the data member Qt::MouseButtons QQuickWheelEvent::_buttons
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_get_16QQuickWheelEvent8_buttons',
    ))

  @_modifiers.GET
  def _getModifiers(self) -> Qt.KeyboardModifiers:
    """
    Reads Qt's data member 'Qt::KeyboardModifiers
    QQuickWheelEvent::_modifiers'.
    """
    #  reads the data member Qt::KeyboardModifiers
    #      QQuickWheelEvent::_modifiers
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_get_16QQuickWheelEvent10_modifiers',
    ))

  @_phase.GET
  def _getPhase(self) -> Qt.ScrollPhase:
    """
    Reads Qt's data member 'Qt::ScrollPhase QQuickWheelEvent::_phase'.
    """
    #  reads the data member Qt::ScrollPhase QQuickWheelEvent::_phase
    return Qt.ScrollPhase(self.uglySide.call(
        'ritual_get_16QQuickWheelEvent6_phase',
    ))

  @_inverted.GET
  def _getInverted(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWheelEvent::_inverted'.
    """
    #  reads the data member bool QQuickWheelEvent::_inverted
    return self.uglySide.call('ritual_get_16QQuickWheelEvent9_inverted')

  @_accepted.GET
  def _getAccepted(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickWheelEvent::_accepted'.
    """
    #  reads the data member bool QQuickWheelEvent::_accepted
    return self.uglySide.call('ritual_get_16QQuickWheelEvent9_accepted')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickWheelEvent::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwheelevent.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickWheelEvent::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickWheelEvent10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def pointingDevice(self) -> Optional[QPointingDevice]:
    """
    Calls Qt's 'const QPointingDevice *QQuickWheelEvent::pointingDevice()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwheelevent.html#pointingDevice

    Returns
    -------

    Optional[QPointingDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QPointingDevice *QQuickWheelEvent::pointingDevice() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickWheelEvent14pointingDeviceEv',
    )
    from ..QtGui import QPointingDevice
    return QPointingDevice._cuteAt(address)

  def x(self) -> float:
    """
    Calls Qt's 'qreal QQuickWheelEvent::x() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwheelevent.html#x
    """
    #  qreal QQuickWheelEvent::x() const
    return self.uglySide.call('ritual_ZNK16QQuickWheelEvent1xEv')

  def y(self) -> float:
    """
    Calls Qt's 'qreal QQuickWheelEvent::y() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwheelevent.html#y
    """
    #  qreal QQuickWheelEvent::y() const
    return self.uglySide.call('ritual_ZNK16QQuickWheelEvent1yEv')

  def angleDelta(self) -> QPoint:
    """
    Calls Qt's 'QPoint QQuickWheelEvent::angleDelta() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwheelevent.html#angleDelta

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QQuickWheelEvent::angleDelta() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickWheelEvent10angleDeltaEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def pixelDelta(self) -> QPoint:
    """
    Calls Qt's 'QPoint QQuickWheelEvent::pixelDelta() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwheelevent.html#pixelDelta

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QQuickWheelEvent::pixelDelta() const
    address = self.uglySide.call(
        'ritual_ZNK16QQuickWheelEvent10pixelDeltaEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def buttons(self) -> int:
    """
    Calls Qt's 'int QQuickWheelEvent::buttons() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwheelevent.html#buttons
    """
    #  int QQuickWheelEvent::buttons() const
    return self.uglySide.call('ritual_ZNK16QQuickWheelEvent7buttonsEv')

  def modifiers(self) -> int:
    """
    Calls Qt's 'int QQuickWheelEvent::modifiers() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwheelevent.html#modifiers
    """
    #  int QQuickWheelEvent::modifiers() const
    return self.uglySide.call('ritual_ZNK16QQuickWheelEvent9modifiersEv')

  def phase(self) -> Qt.ScrollPhase:
    """
    Calls Qt's 'Qt::ScrollPhase QQuickWheelEvent::phase() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwheelevent.html#phase

    Returns
    -------

    Qt.ScrollPhase
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.ScrollPhase(number)'
      gives.
    """
    #  Qt::ScrollPhase QQuickWheelEvent::phase() const
    return Qt.ScrollPhase(self.uglySide.call(
        'ritual_ZNK16QQuickWheelEvent5phaseEv',
    ))

  def inverted(self) -> bool:
    """
    Calls Qt's 'bool QQuickWheelEvent::inverted() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwheelevent.html#inverted
    """
    #  bool QQuickWheelEvent::inverted() const
    return self.uglySide.call('ritual_ZNK16QQuickWheelEvent8invertedEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_device.SET
  def _setDevice(self, value: QPointingDevice) -> None:
    """
    Writes Qt's data member 'const QPointingDevice *
    QQuickWheelEvent::_device'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtGui import QPointingDevice
    if not isinstance(value, (QPointingDevice, NoneType)):
      raise TypeException('_device', value, QPointingDevice, NoneType)
    #  writes the data member const QPointingDevice *
    #      QQuickWheelEvent::_device
    self.uglySide.call(
        'ritual_set_16QQuickWheelEvent7_device', self._addressOf(value),
    )

  @_x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickWheelEvent::_x'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('_x', value, int, float)
    #  writes the data member qreal QQuickWheelEvent::_x
    self.uglySide.call('ritual_set_16QQuickWheelEvent2_x', value)

  @_y.SET
  def _setY(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickWheelEvent::_y'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('_y', value, int, float)
    #  writes the data member qreal QQuickWheelEvent::_y
    self.uglySide.call('ritual_set_16QQuickWheelEvent2_y', value)

  @_angleDelta.SET
  def _setAngleDelta(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QQuickWheelEvent::_angleDelta'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('_angleDelta', value, QPoint)
    #  writes the data member QPoint QQuickWheelEvent::_angleDelta
    self.uglySide.call(
        'ritual_set_16QQuickWheelEvent11_angleDelta', self._valueOf(value),
    )

  @_pixelDelta.SET
  def _setPixelDelta(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QQuickWheelEvent::_pixelDelta'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('_pixelDelta', value, QPoint)
    #  writes the data member QPoint QQuickWheelEvent::_pixelDelta
    self.uglySide.call(
        'ritual_set_16QQuickWheelEvent11_pixelDelta', self._valueOf(value),
    )

  @_buttons.SET
  def _setButtons(self, value: Qt.MouseButtons) -> None:
    """
    Writes Qt's data member 'Qt::MouseButtons QQuickWheelEvent::_buttons'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseButtons):
      raise TypeException('_buttons', value, Qt.MouseButtons)
    #  writes the data member Qt::MouseButtons QQuickWheelEvent::_buttons
    self.uglySide.call('ritual_set_16QQuickWheelEvent8_buttons', value.value)

  @_modifiers.SET
  def _setModifiers(self, value: Qt.KeyboardModifiers) -> None:
    """
    Writes Qt's data member 'Qt::KeyboardModifiers
    QQuickWheelEvent::_modifiers'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.KeyboardModifiers):
      raise TypeException('_modifiers', value, Qt.KeyboardModifiers)
    #  writes the data member Qt::KeyboardModifiers
    #      QQuickWheelEvent::_modifiers
    self.uglySide.call(
        'ritual_set_16QQuickWheelEvent10_modifiers', value.value,
    )

  @_phase.SET
  def _setPhase(self, value: Qt.ScrollPhase) -> None:
    """
    Writes Qt's data member 'Qt::ScrollPhase QQuickWheelEvent::_phase'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ScrollPhase):
      raise TypeException('_phase', value, Qt.ScrollPhase)
    #  writes the data member Qt::ScrollPhase QQuickWheelEvent::_phase
    self.uglySide.call('ritual_set_16QQuickWheelEvent6_phase', value.value)

  @_inverted.SET
  def _setInverted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWheelEvent::_inverted'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_inverted', value, bool)
    #  writes the data member bool QQuickWheelEvent::_inverted
    self.uglySide.call('ritual_set_16QQuickWheelEvent9_inverted', value)

  @_accepted.SET
  def _setAccepted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickWheelEvent::_accepted'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_accepted', value, bool)
    #  writes the data member bool QQuickWheelEvent::_accepted
    self.uglySide.call('ritual_set_16QQuickWheelEvent9_accepted', value)

  @overload(bool)
  def setAccepted(self, accepted: bool) -> None:
    """
    Calls Qt's 'void QQuickWheelEvent::setAccepted(bool accepted)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwheelevent.html#setAccepted

    Parameters
    ----------

    accepted : bool
      Passed on as it is.
    """
    #  void QQuickWheelEvent::setAccepted(bool accepted)
    self.uglySide.call(
        'ritual_ZN16QQuickWheelEvent11setAcceptedEb', accepted,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuickWheelEvent::QQuickWheelEvent()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickwheelevent.html#QQuickWheelEvent
    """
    #  QQuickWheelEvent::QQuickWheelEvent()
    self._noteCreation(QQuickWheelEvent, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QQuickWheelEventC1Ev',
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

  @overload(QWheelEvent)
  @overload(NoneType)
  def reset(self, event: Optional[QWheelEvent]) -> None:
    """
    Calls Qt's 'void QQuickWheelEvent::reset(const QWheelEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwheelevent.html#reset

    Parameters
    ----------

    event : Optional[QWheelEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickWheelEvent::reset(const QWheelEvent *event)
    self.uglySide.call(
        'ritual_ZN16QQuickWheelEvent5resetEPK11QWheelEvent',
        self._addressOf(event),
    )

  def isAccepted(self) -> bool:
    """
    Calls Qt's 'bool QQuickWheelEvent::isAccepted()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickwheelevent.html#isAccepted
    """
    #  bool QQuickWheelEvent::isAccepted()
    return self.uglySide.call('ritual_ZN16QQuickWheelEvent10isAcceptedEv')
