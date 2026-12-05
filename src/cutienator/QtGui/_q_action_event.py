"""
QActionEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAction
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAction = WAIT['QAction']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QActionEvent(QEvent):
  """
  The cute side of Qt's QActionEvent: a plain Python object standing in front
  of one C++ QActionEvent.

  It is built on the cute 'QEvent', as Qt's QActionEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QActionEvent around as a copy, so every C++ QActionEvent behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QActionEvent that has a ritual and that Python can
  call so far, 3 names in all: 'clone', 'action', 'before'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QActionEvent that Python can read are attributes, 2 in all: 'm_action',
  'm_before'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QActionEvent &QActionEvent::operator=(const QActionEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QActionEvent::~QActionEvent()': the destructor: Python removes its
    C++ QActionEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QActionEvent is created at the first use, not by
    'QActionEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QActionEvent back gives a copy the ritual made for
    Python, in a new cute QActionEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QActionEvent'

  #  A C++ QActionEvent Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QActionEvent'

  #  Qt's '~QActionEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QActionEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QActionEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QActionEvent, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_action = Field()
  m_before = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_action.GET
  def _getM_action(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction * QActionEvent::m_action'.
    """
    #  reads the data member QAction * QActionEvent::m_action
    address = self.uglySide.call('ritual_get_12QActionEvent8m_action')
    from . import QAction
    return QAction._cuteAt(address)

  @m_before.GET
  def _getM_before(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction * QActionEvent::m_before'.
    """
    #  reads the data member QAction * QActionEvent::m_before
    address = self.uglySide.call('ritual_get_12QActionEvent8m_before')
    from . import QAction
    return QAction._cuteAt(address)

  def clone(self) -> Optional[QActionEvent]:
    """
    Calls Qt's 'QActionEvent *QActionEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qactionevent.html#clone

    Returns
    -------

    Optional[QActionEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QActionEvent *QActionEvent::clone() const
    ritual = 'ritual_ZNK12QActionEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QActionEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QActionEvent._cuteAt(address)

  def action(self) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *QActionEvent::action() const'.

    Qt's own words: https://doc.qt.io/qt-6/qactionevent.html#action

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction *QActionEvent::action() const
    address = self.uglySide.call('ritual_ZNK12QActionEvent6actionEv')
    from . import QAction
    return QAction._cuteAt(address)

  def before(self) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *QActionEvent::before() const'.

    Qt's own words: https://doc.qt.io/qt-6/qactionevent.html#before

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction *QActionEvent::before() const
    address = self.uglySide.call('ritual_ZNK12QActionEvent6beforeEv')
    from . import QAction
    return QAction._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_action.SET
  def _setM_action(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction * QActionEvent::m_action'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_action', value, QAction, NoneType)
    #  writes the data member QAction * QActionEvent::m_action
    self.uglySide.call(
        'ritual_set_12QActionEvent8m_action', self._addressOf(value),
    )

  @m_before.SET
  def _setM_before(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction * QActionEvent::m_before'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_before', value, QAction, NoneType)
    #  writes the data member QAction * QActionEvent::m_before
    self.uglySide.call(
        'ritual_set_12QActionEvent8m_before', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QActionEvent:
    """
    Gives a new QActionEvent made by Qt's copy constructor: a C++
    QActionEvent of its own, which Python owns, holding what this one holds.
    """
    return QActionEvent(self)

  def __deepcopy__(self, memo: dict) -> QActionEvent:
    """As '__copy__': C++ copies a QActionEvent whole."""
    return QActionEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QActionEvent) -> None:
    """
    Notes what was given, for Qt's 'QActionEvent::QActionEvent(const
    QActionEvent &a0)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qactionevent.html#QActionEvent

    Parameters
    ----------

    a0 : QActionEvent
      Passed on as a value: Qt reads the C++ QActionEvent, which stays
      Python's own.
    """
    #  QActionEvent::QActionEvent(const QActionEvent &a0)
    self._noteCreation(QActionEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QActionEventC1ERKS_', self._valueOf(a0),
    ))

  @overload(int, QAction)
  @overload(int, NoneType)
  @overload(int, QAction, QAction)
  @overload(int, QAction, NoneType)
  @overload(int, NoneType, QAction)
  @overload(int, NoneType, NoneType)
  def __init__(
      self,
      type: int,
      action: Optional[QAction],
      before: Optional[QAction] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QActionEvent::QActionEvent(int type,
    QAction *action, QAction *before)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qactionevent.html#QActionEvent

    Parameters
    ----------

    type : int
      Passed on as it is.

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    before : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QActionEvent::QActionEvent(int type, QAction *action, QAction *before)
    self._noteCreation(QActionEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QActionEventC1EiP7QActionS1_',
        type, self._addressOf(action), self._addressOf(before),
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
