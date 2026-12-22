"""
QDragLeaveEvent binding of the Qt C++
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

from ..occult import Rituals
from ..QtCore import QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QDragLeaveEvent(QEvent):
  """
  The cute side of Qt's QDragLeaveEvent: a plain Python object standing in
  front of one C++ QDragLeaveEvent.

  It is built on the cute 'QEvent', as Qt's QDragLeaveEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QDragLeaveEvent around as a copy, so every C++ QDragLeaveEvent
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDragLeaveEvent that has a ritual and that Python
  can call so far, 1 name in all: 'clone'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDragLeaveEvent &QDragLeaveEvent::operator=(const QDragLeaveEvent
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QDragLeaveEvent::~QDragLeaveEvent()': the destructor: Python
    removes its C++ QDragLeaveEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QDragLeaveEvent is created by 'QDragLeaveEvent(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDragLeaveEvent back gives a copy the ritual made for
    Python, in a new cute QDragLeaveEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDragLeaveEvent'

  #  A C++ QDragLeaveEvent Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDragLeaveEvent'

  #  Qt's '~QDragLeaveEvent()'. Naming it makes this a value class: Python
  #  owns every C++ QDragLeaveEvent behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QDragLeaveEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def clone(self) -> Optional[QDragLeaveEvent]:
    """
    Calls Qt's 'QDragLeaveEvent *QDragLeaveEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdragleaveevent.html#clone

    Returns
    -------

    Optional[QDragLeaveEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QDragLeaveEvent *QDragLeaveEvent::clone() const
    ritual = 'ritual_ZNK15QDragLeaveEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QDragLeaveEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QDragLeaveEvent._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDragLeaveEvent:
    """
    Gives a new QDragLeaveEvent made by Qt's copy constructor: a C++
    QDragLeaveEvent of its own, which Python owns, holding what this one
    holds.
    """
    return QDragLeaveEvent(self)

  def __deepcopy__(self, memo: dict) -> QDragLeaveEvent:
    """As '__copy__': C++ copies a QDragLeaveEvent whole."""
    return QDragLeaveEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QDragLeaveEvent) -> None:
    """
    Calls Qt's 'QDragLeaveEvent::QDragLeaveEvent(const QDragLeaveEvent &a0)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qdragleaveevent.html#QDragLeaveEvent

    Parameters
    ----------

    a0 : QDragLeaveEvent
      Passed on as a value: Qt reads the C++ QDragLeaveEvent, which stays
      Python's own.
    """
    #  QDragLeaveEvent::QDragLeaveEvent(const QDragLeaveEvent &a0)
    self._noteCreation(QDragLeaveEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QDragLeaveEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDragLeaveEvent::QDragLeaveEvent()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdragleaveevent.html#QDragLeaveEvent
    """
    #  QDragLeaveEvent::QDragLeaveEvent()
    self._noteCreation(QDragLeaveEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QDragLeaveEventC1Ev',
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
