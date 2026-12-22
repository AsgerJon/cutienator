"""
QCloseEvent binding of the Qt C++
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


class QCloseEvent(QEvent):
  """
  The cute side of Qt's QCloseEvent: a plain Python object standing in front
  of one C++ QCloseEvent.

  It is built on the cute 'QEvent', as Qt's QCloseEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QCloseEvent around as a copy, so every C++ QCloseEvent behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCloseEvent that has a ritual and that Python can
  call so far, 1 name in all: 'clone'. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCloseEvent &QCloseEvent::operator=(const QCloseEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QCloseEvent::~QCloseEvent()': the destructor: Python removes its
    C++ QCloseEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QCloseEvent is created by 'QCloseEvent(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCloseEvent back gives a copy the ritual made for
    Python, in a new cute QCloseEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCloseEvent'

  #  A C++ QCloseEvent Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCloseEvent'

  #  Qt's '~QCloseEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QCloseEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QCloseEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def clone(self) -> Optional[QCloseEvent]:
    """
    Calls Qt's 'QCloseEvent *QCloseEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcloseevent.html#clone

    Returns
    -------

    Optional[QCloseEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QCloseEvent *QCloseEvent::clone() const
    ritual = 'ritual_ZNK11QCloseEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QCloseEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QCloseEvent._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCloseEvent:
    """
    Gives a new QCloseEvent made by Qt's copy constructor: a C++ QCloseEvent
    of its own, which Python owns, holding what this one holds.
    """
    return QCloseEvent(self)

  def __deepcopy__(self, memo: dict) -> QCloseEvent:
    """As '__copy__': C++ copies a QCloseEvent whole."""
    return QCloseEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QCloseEvent) -> None:
    """
    Calls Qt's 'QCloseEvent::QCloseEvent(const QCloseEvent &a0)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qcloseevent.html#QCloseEvent

    Parameters
    ----------

    a0 : QCloseEvent
      Passed on as a value: Qt reads the C++ QCloseEvent, which stays
      Python's own.
    """
    #  QCloseEvent::QCloseEvent(const QCloseEvent &a0)
    self._noteCreation(QCloseEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QCloseEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCloseEvent::QCloseEvent()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcloseevent.html#QCloseEvent
    """
    #  QCloseEvent::QCloseEvent()
    self._noteCreation(QCloseEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QCloseEventC1Ev',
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
