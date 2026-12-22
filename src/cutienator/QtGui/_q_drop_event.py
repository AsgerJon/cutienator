"""
QDropEvent binding of the Qt C++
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMimeData, QObject, QPoint, QPointF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMimeData = WAIT['QMimeData']
  QPointF = WAIT['QPointF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDropEvent(QEvent):
  """
  The cute side of Qt's QDropEvent: a plain Python object standing in front
  of one C++ QDropEvent.

  It is built on the cute 'QEvent', as Qt's QDropEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QDropEvent around as a copy, so every C++ QDropEvent behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDropEvent that has a ritual and that Python can
  call so far, 15 names in all: 'clone', 'pos', 'posF', 'mouseButtons',
  'keyboardModifiers', 'position', 'buttons', 'modifiers', 'possibleActions',
  'proposedAction', 'acceptProposedAction', 'dropAction', 'setDropAction',
  'source', 'mimeData'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QDropEvent that Python can read are
  attributes, 7 in all: 'm_pos', 'm_mouseState', 'm_modState', 'm_actions',
  'm_dropAction', 'm_defaultAction', 'm_data'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDropEvent &QDropEvent::operator=(const QDropEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QDropEvent::~QDropEvent()': the destructor: Python removes its C++
    QDropEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 21 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QDropEvent is created by 'QDropEvent(...)' at once, as C++
    creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDropEvent back gives a copy the ritual made for
    Python, in a new cute QDropEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDropEvent'

  #  A C++ QDropEvent Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDropEvent'

  #  Qt's '~QDropEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QDropEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QDropEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDropEvent, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_pos = Field()
  m_mouseState = Field()
  m_modState = Field()
  m_actions = Field()
  m_dropAction = Field()
  m_defaultAction = Field()
  m_data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pos.GET
  def _getM_pos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QDropEvent::m_pos' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDropEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF QDropEvent::m_pos
    address = self.uglySide.call('ritual_get_10QDropEvent5m_pos')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_mouseState.GET
  def _getM_mouseState(self) -> Qt.MouseButtons:
    """
    Reads Qt's data member 'Qt::MouseButtons QDropEvent::m_mouseState'.
    """
    #  reads the data member Qt::MouseButtons QDropEvent::m_mouseState
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_get_10QDropEvent12m_mouseState',
    ))

  @m_modState.GET
  def _getM_modState(self) -> Qt.KeyboardModifiers:
    """
    Reads Qt's data member 'Qt::KeyboardModifiers QDropEvent::m_modState'.
    """
    #  reads the data member Qt::KeyboardModifiers QDropEvent::m_modState
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_get_10QDropEvent10m_modState',
    ))

  @m_actions.GET
  def _getM_actions(self) -> Qt.DropActions:
    """
    Reads Qt's data member 'Qt::DropActions QDropEvent::m_actions'.
    """
    #  reads the data member Qt::DropActions QDropEvent::m_actions
    return Qt.DropActions(self.uglySide.call(
        'ritual_get_10QDropEvent9m_actions',
    ))

  @m_dropAction.GET
  def _getM_dropAction(self) -> Qt.DropAction:
    """
    Reads Qt's data member 'Qt::DropAction QDropEvent::m_dropAction'.
    """
    #  reads the data member Qt::DropAction QDropEvent::m_dropAction
    return Qt.DropAction(self.uglySide.call(
        'ritual_get_10QDropEvent12m_dropAction',
    ))

  @m_defaultAction.GET
  def _getM_defaultAction(self) -> Qt.DropAction:
    """
    Reads Qt's data member 'Qt::DropAction QDropEvent::m_defaultAction'.
    """
    #  reads the data member Qt::DropAction QDropEvent::m_defaultAction
    return Qt.DropAction(self.uglySide.call(
        'ritual_get_10QDropEvent15m_defaultAction',
    ))

  @m_data.GET
  def _getM_data(self) -> Optional[QMimeData]:
    """
    Reads Qt's data member 'const QMimeData * QDropEvent::m_data'.
    """
    #  reads the data member const QMimeData * QDropEvent::m_data
    address = self.uglySide.call('ritual_get_10QDropEvent6m_data')
    from ..QtCore import QMimeData
    return QMimeData._cuteAt(address)

  def clone(self) -> Optional[QDropEvent]:
    """
    Calls Qt's 'QDropEvent *QDropEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#clone

    Returns
    -------

    Optional[QDropEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QDropEvent *QDropEvent::clone() const
    ritual = 'ritual_ZNK10QDropEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QDropEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QDropEvent._cuteOwning(address)

  def pos(self) -> QPoint:
    """
    Calls Qt's 'QPoint QDropEvent::pos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#pos

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QDropEvent::pos() const
    address = self.uglySide.call('ritual_ZNK10QDropEvent3posEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def posF(self) -> QPointF:
    """
    Calls Qt's 'QPointF QDropEvent::posF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#posF

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QDropEvent::posF() const
    address = self.uglySide.call('ritual_ZNK10QDropEvent4posFEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def mouseButtons(self) -> Qt.MouseButtons:
    """
    Calls Qt's 'Qt::MouseButtons QDropEvent::mouseButtons() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#mouseButtons

    Returns
    -------

    Qt.MouseButtons
      The value standing for the combination Qt gave back.
    """
    #  Qt::MouseButtons QDropEvent::mouseButtons() const
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_ZNK10QDropEvent12mouseButtonsEv',
    ))

  def keyboardModifiers(self) -> Qt.KeyboardModifiers:
    """
    Calls Qt's 'Qt::KeyboardModifiers QDropEvent::keyboardModifiers() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#keyboardModifiers

    Returns
    -------

    Qt.KeyboardModifiers
      The value standing for the combination Qt gave back.
    """
    #  Qt::KeyboardModifiers QDropEvent::keyboardModifiers() const
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_ZNK10QDropEvent17keyboardModifiersEv',
    ))

  def position(self) -> QPointF:
    """
    Calls Qt's 'QPointF QDropEvent::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#position

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QDropEvent::position() const
    address = self.uglySide.call('ritual_ZNK10QDropEvent8positionEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def buttons(self) -> Qt.MouseButtons:
    """
    Calls Qt's 'Qt::MouseButtons QDropEvent::buttons() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#buttons

    Returns
    -------

    Qt.MouseButtons
      The value standing for the combination Qt gave back.
    """
    #  Qt::MouseButtons QDropEvent::buttons() const
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_ZNK10QDropEvent7buttonsEv',
    ))

  def modifiers(self) -> Qt.KeyboardModifiers:
    """
    Calls Qt's 'Qt::KeyboardModifiers QDropEvent::modifiers() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#modifiers

    Returns
    -------

    Qt.KeyboardModifiers
      The value standing for the combination Qt gave back.
    """
    #  Qt::KeyboardModifiers QDropEvent::modifiers() const
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_ZNK10QDropEvent9modifiersEv',
    ))

  def possibleActions(self) -> Qt.DropActions:
    """
    Calls Qt's 'Qt::DropActions QDropEvent::possibleActions() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#possibleActions

    Returns
    -------

    Qt.DropActions
      The value standing for the combination Qt gave back.
    """
    #  Qt::DropActions QDropEvent::possibleActions() const
    return Qt.DropActions(self.uglySide.call(
        'ritual_ZNK10QDropEvent15possibleActionsEv',
    ))

  def proposedAction(self) -> Qt.DropAction:
    """
    Calls Qt's 'Qt::DropAction QDropEvent::proposedAction() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#proposedAction

    Returns
    -------

    Qt.DropAction
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.DropAction(number)'
      gives.
    """
    #  Qt::DropAction QDropEvent::proposedAction() const
    return Qt.DropAction(self.uglySide.call(
        'ritual_ZNK10QDropEvent14proposedActionEv',
    ))

  def dropAction(self) -> Qt.DropAction:
    """
    Calls Qt's 'Qt::DropAction QDropEvent::dropAction() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#dropAction

    Returns
    -------

    Qt.DropAction
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.DropAction(number)'
      gives.
    """
    #  Qt::DropAction QDropEvent::dropAction() const
    return Qt.DropAction(self.uglySide.call(
        'ritual_ZNK10QDropEvent10dropActionEv',
    ))

  def source(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QDropEvent::source() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#source

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QDropEvent::source() const
    address = self.uglySide.call('ritual_ZNK10QDropEvent6sourceEv')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def mimeData(self) -> Optional[QMimeData]:
    """
    Calls Qt's 'const QMimeData *QDropEvent::mimeData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#mimeData

    Returns
    -------

    Optional[QMimeData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMimeData *QDropEvent::mimeData() const
    address = self.uglySide.call('ritual_ZNK10QDropEvent8mimeDataEv')
    from ..QtCore import QMimeData
    return QMimeData._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pos.SET
  def _setM_pos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QDropEvent::m_pos'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_pos', value, QPointF)
    #  writes the data member QPointF QDropEvent::m_pos
    self.uglySide.call('ritual_set_10QDropEvent5m_pos', self._valueOf(value))

  @m_mouseState.SET
  def _setM_mouseState(self, value: Qt.MouseButtons) -> None:
    """
    Writes Qt's data member 'Qt::MouseButtons QDropEvent::m_mouseState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseButtons):
      raise TypeException('m_mouseState', value, Qt.MouseButtons)
    #  writes the data member Qt::MouseButtons QDropEvent::m_mouseState
    self.uglySide.call('ritual_set_10QDropEvent12m_mouseState', value.value)

  @m_modState.SET
  def _setM_modState(self, value: Qt.KeyboardModifiers) -> None:
    """
    Writes Qt's data member 'Qt::KeyboardModifiers QDropEvent::m_modState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.KeyboardModifiers):
      raise TypeException('m_modState', value, Qt.KeyboardModifiers)
    #  writes the data member Qt::KeyboardModifiers QDropEvent::m_modState
    self.uglySide.call('ritual_set_10QDropEvent10m_modState', value.value)

  @m_actions.SET
  def _setM_actions(self, value: Qt.DropActions) -> None:
    """
    Writes Qt's data member 'Qt::DropActions QDropEvent::m_actions'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.DropActions):
      raise TypeException('m_actions', value, Qt.DropActions)
    #  writes the data member Qt::DropActions QDropEvent::m_actions
    self.uglySide.call('ritual_set_10QDropEvent9m_actions', value.value)

  @m_dropAction.SET
  def _setM_dropAction(self, value: Qt.DropAction) -> None:
    """
    Writes Qt's data member 'Qt::DropAction QDropEvent::m_dropAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.DropAction):
      raise TypeException('m_dropAction', value, Qt.DropAction)
    #  writes the data member Qt::DropAction QDropEvent::m_dropAction
    self.uglySide.call('ritual_set_10QDropEvent12m_dropAction', value.value)

  @m_defaultAction.SET
  def _setM_defaultAction(self, value: Qt.DropAction) -> None:
    """
    Writes Qt's data member 'Qt::DropAction QDropEvent::m_defaultAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.DropAction):
      raise TypeException('m_defaultAction', value, Qt.DropAction)
    #  writes the data member Qt::DropAction QDropEvent::m_defaultAction
    self.uglySide.call(
        'ritual_set_10QDropEvent15m_defaultAction', value.value,
    )

  @m_data.SET
  def _setM_data(self, value: QMimeData) -> None:
    """
    Writes Qt's data member 'const QMimeData * QDropEvent::m_data'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMimeData
    if not isinstance(value, (QMimeData, NoneType)):
      raise TypeException('m_data', value, QMimeData, NoneType)
    #  writes the data member const QMimeData * QDropEvent::m_data
    self.uglySide.call(
        'ritual_set_10QDropEvent6m_data', self._addressOf(value),
    )

  @overload(Qt.DropAction)
  def setDropAction(self, action: Qt.DropAction) -> None:
    """
    Calls Qt's 'void QDropEvent::setDropAction(Qt::DropAction action)'.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#setDropAction

    Parameters
    ----------

    action : Qt.DropAction
      Passed on as its number.
    """
    #  void QDropEvent::setDropAction(Qt::DropAction action)
    self.uglySide.call(
        'ritual_ZN10QDropEvent13setDropActionEN2Qt10DropActionE',
        action.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDropEvent:
    """
    Gives a new QDropEvent made by Qt's copy constructor: a C++ QDropEvent of
    its own, which Python owns, holding what this one holds.
    """
    return QDropEvent(self)

  def __deepcopy__(self, memo: dict) -> QDropEvent:
    """As '__copy__': C++ copies a QDropEvent whole."""
    return QDropEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QDropEvent) -> None:
    """
    Calls Qt's 'QDropEvent::QDropEvent(const QDropEvent &a0)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#QDropEvent

    Parameters
    ----------

    a0 : QDropEvent
      Passed on as a value: Qt reads the C++ QDropEvent, which stays Python's
      own.
    """
    #  QDropEvent::QDropEvent(const QDropEvent &a0)
    self._noteCreation(QDropEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QDropEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(
      QPointF, Qt.DropActions, QMimeData, Qt.MouseButtons,
      Qt.KeyboardModifiers,
  )
  @overload(
      QPointF, Qt.DropActions, NoneType, Qt.MouseButtons,
      Qt.KeyboardModifiers,
  )
  @overload(
      QPointF, Qt.DropActions, QMimeData, Qt.MouseButtons,
      Qt.KeyboardModifiers, QEvent.Type,
  )
  @overload(
      QPointF, Qt.DropActions, NoneType, Qt.MouseButtons,
      Qt.KeyboardModifiers, QEvent.Type,
  )
  def __init__(
      self,
      pos: QPointF,
      actions: Qt.DropActions,
      data: Optional[QMimeData],
      buttons: Qt.MouseButtons,
      modifiers: Qt.KeyboardModifiers,
      type: QEvent.Type = QEvent.Type.Drop,
  ) -> None:
    """
    Calls Qt's 'QDropEvent::QDropEvent(const QPointF &pos, Qt::DropActions
    actions, const QMimeData *data, Qt::MouseButtons buttons,
    Qt::KeyboardModifiers modifiers, Type type)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdropevent.html#QDropEvent

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    actions : Qt.DropActions
      Passed on as its number.

    data : Optional[QMimeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    buttons : Qt.MouseButtons
      Passed on as its number.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    type : QEvent.Type
      Passed on as its number. May be left out, as in Qt: it is then
      QEvent.Type.Drop.
    """
    #  QDropEvent::QDropEvent(const QPointF &pos, Qt::DropActions actions,
    #      const QMimeData *data, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers, Type type)
    self._noteCreation(QDropEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN10QDropEventC1ERK7QPointF6QFlagsIN2Qt10DropActionEEPK9QMi'
        'meDataS3_INS4_11MouseButtonEES3_INS4_16KeyboardModifierEEN6QEvent4'
        'TypeE',
        self._valueOf(pos), actions.value, self._addressOf(data),
        buttons.value, modifiers.value, type.value,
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

  def acceptProposedAction(self) -> None:
    """
    Calls Qt's 'void QDropEvent::acceptProposedAction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdropevent.html#acceptProposedAction
    """
    #  void QDropEvent::acceptProposedAction()
    self.uglySide.call('ritual_ZN10QDropEvent20acceptProposedActionEv')
