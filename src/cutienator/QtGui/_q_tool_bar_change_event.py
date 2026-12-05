"""
QToolBarChangeEvent binding of the Qt C++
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
from ..QtCore import QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QToolBarChangeEvent(QEvent):
  """
  The cute side of Qt's QToolBarChangeEvent: a plain Python object standing
  in front of one C++ QToolBarChangeEvent.

  It is built on the cute 'QEvent', as Qt's QToolBarChangeEvent is built on
  Qt's QEvent, and has everything that class has.

  C++ hands a QToolBarChangeEvent around as a copy, so every C++
  QToolBarChangeEvent behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QToolBarChangeEvent that has a ritual and that
  Python can call so far, 2 names in all: 'clone', 'toggle'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QToolBarChangeEvent that Python can read are attributes, 1 in all:
  'm_toggle'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QToolBarChangeEvent &QToolBarChangeEvent::operator=(const
    QToolBarChangeEvent &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QToolBarChangeEvent::~QToolBarChangeEvent()': the destructor:
    Python removes its C++ QToolBarChangeEvent by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QToolBarChangeEvent is created at the first use, not by
    'QToolBarChangeEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QToolBarChangeEvent back gives a copy the ritual made
    for Python, in a new cute QToolBarChangeEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QToolBarChangeEvent'

  #  A C++ QToolBarChangeEvent Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QToolBarChangeEvent'

  #  Qt's '~QToolBarChangeEvent()'. Naming it makes this a value class:
  #  Python owns every C++ QToolBarChangeEvent behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QToolBarChangeEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QToolBarChangeEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_toggle = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_toggle.GET
  def _getM_toggle(self) -> bool:
    """
    Reads Qt's data member 'bool QToolBarChangeEvent::m_toggle'.
    """
    #  reads the data member bool QToolBarChangeEvent::m_toggle
    return self.uglySide.call('ritual_get_19QToolBarChangeEvent8m_toggle')

  def clone(self) -> Optional[QToolBarChangeEvent]:
    """
    Calls Qt's 'QToolBarChangeEvent *QToolBarChangeEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarchangeevent.html#clone

    Returns
    -------

    Optional[QToolBarChangeEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QToolBarChangeEvent *QToolBarChangeEvent::clone() const
    ritual = 'ritual_ZNK19QToolBarChangeEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK19QToolBarChangeEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QToolBarChangeEvent._cuteAt(address)

  def toggle(self) -> bool:
    """
    Calls Qt's 'bool QToolBarChangeEvent::toggle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarchangeevent.html#toggle
    """
    #  bool QToolBarChangeEvent::toggle() const
    return self.uglySide.call('ritual_ZNK19QToolBarChangeEvent6toggleEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_toggle.SET
  def _setM_toggle(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QToolBarChangeEvent::m_toggle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_toggle', value, bool)
    #  writes the data member bool QToolBarChangeEvent::m_toggle
    self.uglySide.call('ritual_set_19QToolBarChangeEvent8m_toggle', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QToolBarChangeEvent:
    """
    Gives a new QToolBarChangeEvent made by Qt's copy constructor: a C++
    QToolBarChangeEvent of its own, which Python owns, holding what this one
    holds.
    """
    return QToolBarChangeEvent(self)

  def __deepcopy__(self, memo: dict) -> QToolBarChangeEvent:
    """As '__copy__': C++ copies a QToolBarChangeEvent whole."""
    return QToolBarChangeEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, t: QToolBarChangeEvent) -> None:
    """
    Notes what was given, for Qt's
    'QToolBarChangeEvent::QToolBarChangeEvent(const QToolBarChangeEvent
    &a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbarchangeevent.html#QToolBarChangeEvent

    Parameters
    ----------

    t : QToolBarChangeEvent
      Passed on as a value: Qt reads the C++ QToolBarChangeEvent, which stays
      Python's own.
    """
    #  QToolBarChangeEvent::QToolBarChangeEvent(const QToolBarChangeEvent
    #      &a0)
    self._noteCreation(QToolBarChangeEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QToolBarChangeEventC1ERKS_', self._valueOf(t),
    ))

  @overload(bool)
  def __init__(self, t: bool) -> None:
    """
    Notes what was given, for Qt's
    'QToolBarChangeEvent::QToolBarChangeEvent(bool t)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbarchangeevent.html#QToolBarChangeEvent

    Parameters
    ----------

    t : bool
      Passed on as it is.
    """
    #  QToolBarChangeEvent::QToolBarChangeEvent(bool t)
    self._noteCreation(QToolBarChangeEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QToolBarChangeEventC1Eb', t,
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
