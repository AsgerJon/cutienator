"""
QWindowStateChangeEvent binding of the Qt C++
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


class QWindowStateChangeEvent(QEvent):
  """
  The cute side of Qt's QWindowStateChangeEvent: a plain Python object
  standing in front of one C++ QWindowStateChangeEvent.

  It is built on the cute 'QEvent', as Qt's QWindowStateChangeEvent is built
  on Qt's QEvent, and has everything that class has.

  C++ hands a QWindowStateChangeEvent around as a copy, so every C++
  QWindowStateChangeEvent behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QWindowStateChangeEvent that has a ritual and that
  Python can call so far, 3 names in all: 'clone', 'oldState', 'isOverride'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QWindowStateChangeEvent that Python can read are attributes, 2 in all:
  'm_oldStates', 'm_override'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWindowStateChangeEvent &QWindowStateChangeEvent::operator=(const
    QWindowStateChangeEvent &other)': assignment: Python binds a name and has
    no operator for it.
  - Qt's 'QWindowStateChangeEvent::~QWindowStateChangeEvent()': the
    destructor: Python removes its C++ QWindowStateChangeEvent by it, and has
    no other use for it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QWindowStateChangeEvent is created at the first use, not by
    'QWindowStateChangeEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWindowStateChangeEvent back gives a copy the ritual
    made for Python, in a new cute QWindowStateChangeEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWindowStateChangeEvent'

  #  A C++ QWindowStateChangeEvent Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWindowStateChangeEvent'

  #  Qt's '~QWindowStateChangeEvent()'. Naming it makes this a value class:
  #  Python owns every C++ QWindowStateChangeEvent behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QWindowStateChangeEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWindowStateChangeEvent, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_oldStates = Field()
  m_override = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_oldStates.GET
  def _getM_oldStates(self) -> Qt.WindowStates:
    """
    Reads Qt's data member 'Qt::WindowStates
    QWindowStateChangeEvent::m_oldStates'.
    """
    #  reads the data member Qt::WindowStates
    #      QWindowStateChangeEvent::m_oldStates
    return Qt.WindowStates(self.uglySide.call(
        'ritual_get_23QWindowStateChangeEvent11m_oldStates',
    ))

  @m_override.GET
  def _getM_override(self) -> bool:
    """
    Reads Qt's data member 'bool QWindowStateChangeEvent::m_override'.
    """
    #  reads the data member bool QWindowStateChangeEvent::m_override
    return self.uglySide.call(
        'ritual_get_23QWindowStateChangeEvent10m_override',
    )

  def clone(self) -> Optional[QWindowStateChangeEvent]:
    """
    Calls Qt's 'QWindowStateChangeEvent *QWindowStateChangeEvent::clone()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowstatechangeevent.html#clone

    Returns
    -------

    Optional[QWindowStateChangeEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindowStateChangeEvent *QWindowStateChangeEvent::clone() const
    ritual = 'ritual_ZNK23QWindowStateChangeEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QWindowStateChangeEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QWindowStateChangeEvent._cuteAt(address)

  def oldState(self) -> Qt.WindowStates:
    """
    Calls Qt's 'Qt::WindowStates QWindowStateChangeEvent::oldState() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowstatechangeevent.html#oldState

    Returns
    -------

    Qt.WindowStates
      The value standing for the combination Qt gave back.
    """
    #  Qt::WindowStates QWindowStateChangeEvent::oldState() const
    return Qt.WindowStates(self.uglySide.call(
        'ritual_ZNK23QWindowStateChangeEvent8oldStateEv',
    ))

  def isOverride(self) -> bool:
    """
    Calls Qt's 'bool QWindowStateChangeEvent::isOverride() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowstatechangeevent.html#isOverride
    """
    #  bool QWindowStateChangeEvent::isOverride() const
    return self.uglySide.call(
        'ritual_ZNK23QWindowStateChangeEvent10isOverrideEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_oldStates.SET
  def _setM_oldStates(self, value: Qt.WindowStates) -> None:
    """
    Writes Qt's data member 'Qt::WindowStates
    QWindowStateChangeEvent::m_oldStates'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.WindowStates):
      raise TypeException('m_oldStates', value, Qt.WindowStates)
    #  writes the data member Qt::WindowStates
    #      QWindowStateChangeEvent::m_oldStates
    self.uglySide.call(
        'ritual_set_23QWindowStateChangeEvent11m_oldStates', value.value,
    )

  @m_override.SET
  def _setM_override(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWindowStateChangeEvent::m_override'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_override', value, bool)
    #  writes the data member bool QWindowStateChangeEvent::m_override
    self.uglySide.call(
        'ritual_set_23QWindowStateChangeEvent10m_override', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWindowStateChangeEvent:
    """
    Gives a new QWindowStateChangeEvent made by Qt's copy constructor: a C++
    QWindowStateChangeEvent of its own, which Python owns, holding what this
    one holds.
    """
    return QWindowStateChangeEvent(self)

  def __deepcopy__(self, memo: dict) -> QWindowStateChangeEvent:
    """As '__copy__': C++ copies a QWindowStateChangeEvent whole."""
    return QWindowStateChangeEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QWindowStateChangeEvent) -> None:
    """
    Notes what was given, for Qt's
    'QWindowStateChangeEvent::QWindowStateChangeEvent(const
    QWindowStateChangeEvent &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowstatechangeevent.html

    Parameters
    ----------

    a0 : QWindowStateChangeEvent
      Passed on as a value: Qt reads the C++ QWindowStateChangeEvent, which
      stays Python's own.
    """
    #  QWindowStateChangeEvent::QWindowStateChangeEvent(const
    #      QWindowStateChangeEvent &a0)
    self._noteCreation(QWindowStateChangeEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN23QWindowStateChangeEventC1ERKS_',
        self._valueOf(a0),
    ))

  @overload(Qt.WindowStates)
  @overload(Qt.WindowStates, bool)
  def __init__(
      self,
      oldState: Qt.WindowStates,
      isOverride: bool = False,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QWindowStateChangeEvent::QWindowStateChangeEvent(Qt::WindowStates
    oldState, bool isOverride)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowstatechangeevent.html

    Parameters
    ----------

    oldState : Qt.WindowStates
      Passed on as its number.

    isOverride : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  QWindowStateChangeEvent::QWindowStateChangeEvent(Qt::WindowStates
    #      oldState, bool isOverride)
    self._noteCreation(QWindowStateChangeEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN23QWindowStateChangeEventC1E6QFlagsIN2Qt11WindowStateEEb',
        oldState.value, isOverride,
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
