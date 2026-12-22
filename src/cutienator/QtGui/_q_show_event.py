"""
QShowEvent binding of the Qt C++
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


class QShowEvent(QEvent):
  """
  The cute side of Qt's QShowEvent: a plain Python object standing in front
  of one C++ QShowEvent.

  It is built on the cute 'QEvent', as Qt's QShowEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QShowEvent around as a copy, so every C++ QShowEvent behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QShowEvent that has a ritual and that Python can
  call so far, 1 name in all: 'clone'. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QShowEvent &QShowEvent::operator=(const QShowEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QShowEvent::~QShowEvent()': the destructor: Python removes its C++
    QShowEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QShowEvent is created by 'QShowEvent(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QShowEvent back gives a copy the ritual made for
    Python, in a new cute QShowEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QShowEvent'

  #  A C++ QShowEvent Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QShowEvent'

  #  Qt's '~QShowEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QShowEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QShowEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def clone(self) -> Optional[QShowEvent]:
    """
    Calls Qt's 'QShowEvent *QShowEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qshowevent.html#clone

    Returns
    -------

    Optional[QShowEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QShowEvent *QShowEvent::clone() const
    ritual = 'ritual_ZNK10QShowEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QShowEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QShowEvent._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QShowEvent:
    """
    Gives a new QShowEvent made by Qt's copy constructor: a C++ QShowEvent of
    its own, which Python owns, holding what this one holds.
    """
    return QShowEvent(self)

  def __deepcopy__(self, memo: dict) -> QShowEvent:
    """As '__copy__': C++ copies a QShowEvent whole."""
    return QShowEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QShowEvent) -> None:
    """
    Calls Qt's 'QShowEvent::QShowEvent(const QShowEvent &a0)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qshowevent.html#QShowEvent

    Parameters
    ----------

    a0 : QShowEvent
      Passed on as a value: Qt reads the C++ QShowEvent, which stays Python's
      own.
    """
    #  QShowEvent::QShowEvent(const QShowEvent &a0)
    self._noteCreation(QShowEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QShowEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QShowEvent::QShowEvent()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qshowevent.html#QShowEvent
    """
    #  QShowEvent::QShowEvent()
    self._noteCreation(QShowEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QShowEventC1Ev',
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
