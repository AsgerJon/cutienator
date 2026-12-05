"""
QApplicationStateChangeEvent binding of the Qt C++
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

from ..occult import Rituals
from ..QtCore import Qt, QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QApplicationStateChangeEvent(QEvent):
  """
  The cute side of Qt's QApplicationStateChangeEvent: a plain Python object
  standing in front of one C++ QApplicationStateChangeEvent.

  It is built on the cute 'QEvent', as Qt's QApplicationStateChangeEvent is
  built on Qt's QEvent, and has everything that class has.

  C++ hands a QApplicationStateChangeEvent around as a copy, so every C++
  QApplicationStateChangeEvent behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QApplicationStateChangeEvent that has a ritual and
  that Python can call so far, 2 names in all: 'clone', 'applicationState'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QApplicationStateChangeEvent that Python can read are attributes, 1 in
  all: 'm_applicationState'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QApplicationStateChangeEvent
    &QApplicationStateChangeEvent::operator=(const
    QApplicationStateChangeEvent &other)': assignment: Python binds a name
    and has no operator for it.
  - Qt's 'QApplicationStateChangeEvent::~QApplicationStateChangeEvent()': the
    destructor: Python removes its C++ QApplicationStateChangeEvent by it,
    and has no other use for it.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QApplicationStateChangeEvent is created at the first use, not by
    'QApplicationStateChangeEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QApplicationStateChangeEvent back gives a copy the
    ritual made for Python, in a new cute QApplicationStateChangeEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QApplicationStateChangeEvent'

  #  A C++ QApplicationStateChangeEvent Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QApplicationStateChangeEvent'

  #  Qt's '~QApplicationStateChangeEvent()'. Naming it makes this a value
  #  class: Python owns every C++ QApplicationStateChangeEvent behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QApplicationStateChangeEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QApplicationStateChangeEvent, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_applicationState = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_applicationState.GET
  def _getM_applicationState(self) -> Qt.ApplicationState:
    """
    Reads Qt's data member 'Qt::ApplicationState
    QApplicationStateChangeEvent::m_applicationState'.
    """
    #  reads the data member Qt::ApplicationState
    #      QApplicationStateChangeEvent::m_applicationState
    return Qt.ApplicationState(self.uglySide.call(
        'ritual_get_28QApplicationStateChangeEvent18m_applicationState',
    ))

  def clone(self) -> Optional[QApplicationStateChangeEvent]:
    """
    Calls Qt's 'QApplicationStateChangeEvent
    *QApplicationStateChangeEvent::clone() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qapplicationstatechangeevent.html#clone

    Returns
    -------

    Optional[QApplicationStateChangeEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QApplicationStateChangeEvent *QApplicationStateChangeEvent::clone()
    #      const
    ritual = 'ritual_ZNK28QApplicationStateChangeEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK28QApplicationStateChangeEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QApplicationStateChangeEvent._cuteAt(address)

  def applicationState(self) -> Qt.ApplicationState:
    """
    Calls Qt's 'Qt::ApplicationState
    QApplicationStateChangeEvent::applicationState() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qapplicationstatechangeevent.html#applicationState

    Returns
    -------

    Qt.ApplicationState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.ApplicationState(number)' gives.
    """
    #  Qt::ApplicationState QApplicationStateChangeEvent::applicationState()
    #      const
    return Qt.ApplicationState(self.uglySide.call(
        'ritual_ZNK28QApplicationStateChangeEvent16applicationStateEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_applicationState.SET
  def _setM_applicationState(self, value: Qt.ApplicationState) -> None:
    """
    Writes Qt's data member 'Qt::ApplicationState
    QApplicationStateChangeEvent::m_applicationState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ApplicationState):
      raise TypeException('m_applicationState', value, Qt.ApplicationState)
    #  writes the data member Qt::ApplicationState
    #      QApplicationStateChangeEvent::m_applicationState
    self.uglySide.call(
        'ritual_set_28QApplicationStateChangeEvent18m_applicationState',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QApplicationStateChangeEvent:
    """
    Gives a new QApplicationStateChangeEvent made by Qt's copy constructor: a
    C++ QApplicationStateChangeEvent of its own, which Python owns, holding
    what this one holds.
    """
    return QApplicationStateChangeEvent(self)

  def __deepcopy__(self, memo: dict) -> QApplicationStateChangeEvent:
    """As '__copy__': C++ copies a QApplicationStateChangeEvent whole."""
    return QApplicationStateChangeEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, applicationState: QApplicationStateChangeEvent) -> None:
    """
    Notes what was given, for Qt's
    'QApplicationStateChangeEvent::QApplicationStateChangeEvent(const
    QApplicationStateChangeEvent &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qapplicationstatechangeevent.html

    Parameters
    ----------

    applicationState : QApplicationStateChangeEvent
      Passed on as a value: Qt reads the C++ QApplicationStateChangeEvent,
      which stays Python's own.
    """
    #  QApplicationStateChangeEvent::QApplicationStateChangeEvent(const
    #      QApplicationStateChangeEvent &a0)
    self._noteCreation(
        QApplicationStateChangeEvent, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN28QApplicationStateChangeEventC1ERKS_',
            self._valueOf(applicationState),
        ))

  @overload(Qt.ApplicationState)
  def __init__(self, state: Qt.ApplicationState) -> None:
    """
    Notes what was given, for Qt's
    'QApplicationStateChangeEvent::QApplicationStateChangeEvent(Qt::
    ApplicationState state)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qapplicationstatechangeevent.html

    Parameters
    ----------

    state : Qt.ApplicationState
      Passed on as its number.
    """
    #  QApplicationStateChangeEvent::QApplicationStateChangeEvent(Qt::
    #      ApplicationState state)
    self._noteCreation(
        QApplicationStateChangeEvent, lambda: Rituals.callFrom(
            'QtGui',
            'ritual_ZN28QApplicationStateChangeEventC1EN2Qt16ApplicationSta'
            'teE',
            state.value,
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
