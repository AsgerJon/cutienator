"""
QSinglePointEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost, save 'clone', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent
from . import QPointerEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject, QPointF
  from . import QEventPoint, QPointingDevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEventPoint = WAIT['QEventPoint']
  QObject = WAIT['QObject']
  QPointF = WAIT['QPointF']
  QPointingDevice = WAIT['QPointingDevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSinglePointEvent(QPointerEvent):
  """
  The cute side of Qt's QSinglePointEvent: a plain Python object standing in
  front of one C++ QSinglePointEvent.

  It is built on the cute 'QPointerEvent', as Qt's QSinglePointEvent is built
  on Qt's QPointerEvent, and has everything that class has.

  C++ hands a QSinglePointEvent around as a copy, so every C++
  QSinglePointEvent behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSinglePointEvent that has a ritual and that Python
  can call so far, 11 names in all: 'clone', 'button', 'buttons', 'position',
  'scenePosition', 'globalPosition', 'isBeginEvent', 'isUpdateEvent',
  'isEndEvent', 'exclusivePointGrabber', 'setExclusivePointGrabber'. It can
  be made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QSinglePointEvent that Python can read are attributes, 8 in all:
  'm_button', 'm_mouseState', 'm_source', 'm_reserved', 'm_reserved2',
  'm_doubleClick', 'm_phase', 'm_invertedScrolling'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSinglePointEvent &QSinglePointEvent::operator=(const
    QSinglePointEvent &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QSinglePointEvent::~QSinglePointEvent()': the destructor: Python
    removes its C++ QSinglePointEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  5 of the 21 functions Qt declares: 3 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QSinglePointEvent is created by 'QSinglePointEvent(...)' at once,
    as C++ creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSinglePointEvent back gives a copy the ritual made
    for Python, in a new cute QSinglePointEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSinglePointEvent'

  #  A C++ QSinglePointEvent Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSinglePointEvent'

  #  Qt's '~QSinglePointEvent()'. Naming it makes this a value class: Python
  #  owns every C++ QSinglePointEvent behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QSinglePointEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSinglePointEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_button = Field()
  m_mouseState = Field()
  m_source = Field()
  m_reserved = Field()
  m_reserved2 = Field()
  m_doubleClick = Field()
  m_phase = Field()
  m_invertedScrolling = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_button.GET
  def _getM_button(self) -> Qt.MouseButton:
    """
    Reads Qt's data member 'Qt::MouseButton QSinglePointEvent::m_button'.
    """
    #  reads the data member Qt::MouseButton QSinglePointEvent::m_button
    return Qt.MouseButton(self.uglySide.call(
        'ritual_get_17QSinglePointEvent8m_button',
    ))

  @m_mouseState.GET
  def _getM_mouseState(self) -> Qt.MouseButtons:
    """
    Reads Qt's data member 'Qt::MouseButtons
    QSinglePointEvent::m_mouseState'.
    """
    #  reads the data member Qt::MouseButtons QSinglePointEvent::m_mouseState
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_get_17QSinglePointEvent12m_mouseState',
    ))

  @m_source.GET
  def _getM_source(self) -> Qt.MouseEventSource:
    """
    Reads Qt's data member 'Qt::MouseEventSource
    QSinglePointEvent::m_source'.
    """
    #  reads the data member Qt::MouseEventSource QSinglePointEvent::m_source
    return Qt.MouseEventSource(self.uglySide.call(
        'ritual_get_17QSinglePointEvent8m_source',
    ))

  @m_reserved.GET
  def _getM_reserved(self) -> int:
    """
    Reads Qt's data member 'quint16 QSinglePointEvent::m_reserved'.
    """
    #  reads the data member quint16 QSinglePointEvent::m_reserved
    return self.uglySide.call('ritual_get_17QSinglePointEvent10m_reserved')

  @m_reserved2.GET
  def _getM_reserved2(self) -> int:
    """
    Reads Qt's data member 'quint16 QSinglePointEvent::m_reserved2'.
    """
    #  reads the data member quint16 QSinglePointEvent::m_reserved2
    return self.uglySide.call('ritual_get_17QSinglePointEvent11m_reserved2')

  @m_doubleClick.GET
  def _getM_doubleClick(self) -> int:
    """
    Reads Qt's data member 'quint16 QSinglePointEvent::m_doubleClick'.
    """
    #  reads the data member quint16 QSinglePointEvent::m_doubleClick
    return self.uglySide.call(
        'ritual_get_17QSinglePointEvent13m_doubleClick',
    )

  @m_phase.GET
  def _getM_phase(self) -> int:
    """
    Reads Qt's data member 'quint16 QSinglePointEvent::m_phase'.
    """
    #  reads the data member quint16 QSinglePointEvent::m_phase
    return self.uglySide.call('ritual_get_17QSinglePointEvent7m_phase')

  @m_invertedScrolling.GET
  def _getM_invertedScrolling(self) -> int:
    """
    Reads Qt's data member 'quint16 QSinglePointEvent::m_invertedScrolling'.
    """
    #  reads the data member quint16 QSinglePointEvent::m_invertedScrolling
    return self.uglySide.call(
        'ritual_get_17QSinglePointEvent19m_invertedScrolling',
    )

  def clone(self) -> Optional[QSinglePointEvent]:
    """
    Calls Qt's 'QSinglePointEvent *QSinglePointEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsinglepointevent.html#clone

    Returns
    -------

    Optional[QSinglePointEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QSinglePointEvent *QSinglePointEvent::clone() const
    ritual = 'ritual_ZNK17QSinglePointEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QSinglePointEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QSinglePointEvent._cuteOwning(address)

  def button(self) -> Qt.MouseButton:
    """
    Calls Qt's 'Qt::MouseButton QSinglePointEvent::button() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsinglepointevent.html#button

    Returns
    -------

    Qt.MouseButton
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.MouseButton(number)'
      gives.
    """
    #  Qt::MouseButton QSinglePointEvent::button() const
    return Qt.MouseButton(self.uglySide.call(
        'ritual_ZNK17QSinglePointEvent6buttonEv',
    ))

  def buttons(self) -> Qt.MouseButtons:
    """
    Calls Qt's 'Qt::MouseButtons QSinglePointEvent::buttons() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsinglepointevent.html#buttons

    Returns
    -------

    Qt.MouseButtons
      The value standing for the combination Qt gave back.
    """
    #  Qt::MouseButtons QSinglePointEvent::buttons() const
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_ZNK17QSinglePointEvent7buttonsEv',
    ))

  def position(self) -> QPointF:
    """
    Calls Qt's 'QPointF QSinglePointEvent::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsinglepointevent.html#position

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QSinglePointEvent::position() const
    address = self.uglySide.call('ritual_ZNK17QSinglePointEvent8positionEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def scenePosition(self) -> QPointF:
    """
    Calls Qt's 'QPointF QSinglePointEvent::scenePosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsinglepointevent.html#scenePosition

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QSinglePointEvent::scenePosition() const
    address = self.uglySide.call(
        'ritual_ZNK17QSinglePointEvent13scenePositionEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def globalPosition(self) -> QPointF:
    """
    Calls Qt's 'QPointF QSinglePointEvent::globalPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsinglepointevent.html#globalPosition

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QSinglePointEvent::globalPosition() const
    address = self.uglySide.call(
        'ritual_ZNK17QSinglePointEvent14globalPositionEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def isBeginEvent(self) -> bool:
    """
    Calls Qt's 'bool QSinglePointEvent::isBeginEvent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsinglepointevent.html#isBeginEvent
    """
    #  bool QSinglePointEvent::isBeginEvent() const
    ritual = 'ritual_ZNK17QSinglePointEvent12isBeginEventEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QSinglePointEvent12isBeginEventEv'
    return self.uglySide.call(ritual)

  def isUpdateEvent(self) -> bool:
    """
    Calls Qt's 'bool QSinglePointEvent::isUpdateEvent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsinglepointevent.html#isUpdateEvent
    """
    #  bool QSinglePointEvent::isUpdateEvent() const
    ritual = 'ritual_ZNK17QSinglePointEvent13isUpdateEventEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QSinglePointEvent13isUpdateEventEv'
    return self.uglySide.call(ritual)

  def isEndEvent(self) -> bool:
    """
    Calls Qt's 'bool QSinglePointEvent::isEndEvent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsinglepointevent.html#isEndEvent
    """
    #  bool QSinglePointEvent::isEndEvent() const
    ritual = 'ritual_ZNK17QSinglePointEvent10isEndEventEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QSinglePointEvent10isEndEventEv'
    return self.uglySide.call(ritual)

  def exclusivePointGrabber(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QSinglePointEvent::exclusivePointGrabber() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsinglepointevent.html#exclusivePointGrabber

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QSinglePointEvent::exclusivePointGrabber() const
    address = self.uglySide.call(
        'ritual_ZNK17QSinglePointEvent21exclusivePointGrabberEv',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_button.SET
  def _setM_button(self, value: Qt.MouseButton) -> None:
    """
    Writes Qt's data member 'Qt::MouseButton QSinglePointEvent::m_button'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseButton):
      raise TypeException('m_button', value, Qt.MouseButton)
    #  writes the data member Qt::MouseButton QSinglePointEvent::m_button
    self.uglySide.call(
        'ritual_set_17QSinglePointEvent8m_button', value.value,
    )

  @m_mouseState.SET
  def _setM_mouseState(self, value: Qt.MouseButtons) -> None:
    """
    Writes Qt's data member 'Qt::MouseButtons
    QSinglePointEvent::m_mouseState'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseButtons):
      raise TypeException('m_mouseState', value, Qt.MouseButtons)
    #  writes the data member Qt::MouseButtons
    #      QSinglePointEvent::m_mouseState
    self.uglySide.call(
        'ritual_set_17QSinglePointEvent12m_mouseState', value.value,
    )

  @m_source.SET
  def _setM_source(self, value: Qt.MouseEventSource) -> None:
    """
    Writes Qt's data member 'Qt::MouseEventSource
    QSinglePointEvent::m_source'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseEventSource):
      raise TypeException('m_source', value, Qt.MouseEventSource)
    #  writes the data member Qt::MouseEventSource
    #      QSinglePointEvent::m_source
    self.uglySide.call(
        'ritual_set_17QSinglePointEvent8m_source', value.value,
    )

  @m_reserved.SET
  def _setM_reserved(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QSinglePointEvent::m_reserved'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_reserved', value, int)
    #  writes the data member quint16 QSinglePointEvent::m_reserved
    self.uglySide.call('ritual_set_17QSinglePointEvent10m_reserved', value)

  @m_reserved2.SET
  def _setM_reserved2(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QSinglePointEvent::m_reserved2'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_reserved2', value, int)
    #  writes the data member quint16 QSinglePointEvent::m_reserved2
    self.uglySide.call('ritual_set_17QSinglePointEvent11m_reserved2', value)

  @m_doubleClick.SET
  def _setM_doubleClick(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QSinglePointEvent::m_doubleClick'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_doubleClick', value, int)
    #  writes the data member quint16 QSinglePointEvent::m_doubleClick
    self.uglySide.call(
        'ritual_set_17QSinglePointEvent13m_doubleClick', value,
    )

  @m_phase.SET
  def _setM_phase(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QSinglePointEvent::m_phase'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_phase', value, int)
    #  writes the data member quint16 QSinglePointEvent::m_phase
    self.uglySide.call('ritual_set_17QSinglePointEvent7m_phase', value)

  @m_invertedScrolling.SET
  def _setM_invertedScrolling(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QSinglePointEvent::m_invertedScrolling'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_invertedScrolling', value, int)
    #  writes the data member quint16 QSinglePointEvent::m_invertedScrolling
    self.uglySide.call(
        'ritual_set_17QSinglePointEvent19m_invertedScrolling', value,
    )

  @overload(QObject)
  @overload(NoneType)
  def setExclusivePointGrabber(
      self,
      exclusiveGrabber: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QSinglePointEvent::setExclusivePointGrabber(QObject
    *exclusiveGrabber)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsinglepointevent.html#setExclusivePointGrabber

    Parameters
    ----------

    exclusiveGrabber : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSinglePointEvent::setExclusivePointGrabber(QObject
    #      *exclusiveGrabber)
    self.uglySide.call(
        'ritual_ZN17QSinglePointEvent24setExclusivePointGrabberEP7QObject',
        self._addressOf(exclusiveGrabber),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSinglePointEvent:
    """
    Gives a new QSinglePointEvent made by Qt's copy constructor: a C++
    QSinglePointEvent of its own, which Python owns, holding what this one
    holds.
    """
    return QSinglePointEvent(self)

  def __deepcopy__(self, memo: dict) -> QSinglePointEvent:
    """As '__copy__': C++ copies a QSinglePointEvent whole."""
    return QSinglePointEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QSinglePointEvent) -> None:
    """
    Calls Qt's 'QSinglePointEvent::QSinglePointEvent(const QSinglePointEvent
    &a0)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qsinglepointevent.html#QSinglePointEvent

    Parameters
    ----------

    a0 : QSinglePointEvent
      Passed on as a value: Qt reads the C++ QSinglePointEvent, which stays
      Python's own.
    """
    #  QSinglePointEvent::QSinglePointEvent(const QSinglePointEvent &a0)
    self._noteCreation(QSinglePointEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QSinglePointEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(
      QEvent.Type, QPointingDevice, QEventPoint, Qt.MouseButton,
      Qt.MouseButtons, Qt.KeyboardModifiers, Qt.MouseEventSource,
  )
  @overload(
      QEvent.Type, NoneType, QEventPoint, Qt.MouseButton, Qt.MouseButtons,
      Qt.KeyboardModifiers, Qt.MouseEventSource,
  )
  def __init__(
      self,
      type: QEvent.Type,
      dev: Optional[QPointingDevice],
      point: QEventPoint,
      button: Qt.MouseButton,
      buttons: Qt.MouseButtons,
      modifiers: Qt.KeyboardModifiers,
      source: Qt.MouseEventSource,
  ) -> None:
    """
    Calls Qt's 'QSinglePointEvent::QSinglePointEvent(Type type, const
    QPointingDevice *dev, const QEventPoint &point, Qt::MouseButton button,
    Qt::MouseButtons buttons, Qt::KeyboardModifiers modifiers,
    Qt::MouseEventSource source)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qsinglepointevent.html#QSinglePointEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    dev : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    button : Qt.MouseButton
      Passed on as its number.

    buttons : Qt.MouseButtons
      Passed on as its number.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    source : Qt.MouseEventSource
      Passed on as its number.
    """
    #  QSinglePointEvent::QSinglePointEvent(Type type, const QPointingDevice
    #      *dev, const QEventPoint &point, Qt::MouseButton button,
    #      Qt::MouseButtons buttons, Qt::KeyboardModifiers modifiers,
    #      Qt::MouseEventSource source)
    self._noteCreation(QSinglePointEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN17QSinglePointEventC1EN6QEvent4TypeEPK15QPointingDeviceRK'
        '11QEventPointN2Qt11MouseButtonE6QFlagsIS9_ESA_INS8_16KeyboardModif'
        'ierEENS8_16MouseEventSourceE',
        type.value, self._addressOf(dev), self._valueOf(point), button.value,
        buttons.value, modifiers.value, source.value,
    ))
    self._getUglySide()

  @overload(
      QEvent.Type, QPointingDevice, QPointF, QPointF, QPointF,
      Qt.MouseButton, Qt.MouseButtons, Qt.KeyboardModifiers,
  )
  @overload(
      QEvent.Type, NoneType, QPointF, QPointF, QPointF, Qt.MouseButton,
      Qt.MouseButtons, Qt.KeyboardModifiers,
  )
  @overload(
      QEvent.Type, QPointingDevice, QPointF, QPointF, QPointF,
      Qt.MouseButton, Qt.MouseButtons, Qt.KeyboardModifiers,
      Qt.MouseEventSource,
  )
  @overload(
      QEvent.Type, NoneType, QPointF, QPointF, QPointF, Qt.MouseButton,
      Qt.MouseButtons, Qt.KeyboardModifiers, Qt.MouseEventSource,
  )
  def __init__(
      self,
      type: QEvent.Type,
      dev: Optional[QPointingDevice],
      localPos: QPointF,
      scenePos: QPointF,
      globalPos: QPointF,
      button: Qt.MouseButton,
      buttons: Qt.MouseButtons,
      modifiers: Qt.KeyboardModifiers,
      source: Qt.MouseEventSource = (
          Qt.MouseEventSource.MouseEventNotSynthesized),
  ) -> None:
    """
    Calls Qt's 'QSinglePointEvent::QSinglePointEvent(Type type, const
    QPointingDevice *dev, const QPointF &localPos, const QPointF &scenePos,
    const QPointF &globalPos, Qt::MouseButton button, Qt::MouseButtons
    buttons, Qt::KeyboardModifiers modifiers, Qt::MouseEventSource source)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qsinglepointevent.html#QSinglePointEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    dev : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    localPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    scenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    button : Qt.MouseButton
      Passed on as its number.

    buttons : Qt.MouseButtons
      Passed on as its number.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    source : Qt.MouseEventSource
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.MouseEventSource.MouseEventNotSynthesized.
    """
    #  QSinglePointEvent::QSinglePointEvent(Type type, const QPointingDevice
    #      *dev, const QPointF &localPos, const QPointF &scenePos, const
    #      QPointF &globalPos, Qt::MouseButton button, Qt::MouseButtons
    #      buttons, Qt::KeyboardModifiers modifiers, Qt::MouseEventSource
    #      source)
    self._noteCreation(QSinglePointEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN17QSinglePointEventC1EN6QEvent4TypeEPK15QPointingDeviceRK'
        '7QPointFS7_S7_N2Qt11MouseButtonE6QFlagsIS9_ESA_INS8_16KeyboardModi'
        'fierEENS8_16MouseEventSourceE',
        type.value, self._addressOf(dev), self._valueOf(localPos),
        self._valueOf(scenePos), self._valueOf(globalPos), button.value,
        buttons.value, modifiers.value, source.value,
    ))
    self._getUglySide()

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
