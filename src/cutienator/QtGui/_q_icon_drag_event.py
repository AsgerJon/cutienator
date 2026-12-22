"""
QIconDragEvent binding of the Qt C++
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


class QIconDragEvent(QEvent):
  """
  The cute side of Qt's QIconDragEvent: a plain Python object standing in
  front of one C++ QIconDragEvent.

  It is built on the cute 'QEvent', as Qt's QIconDragEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QIconDragEvent around as a copy, so every C++ QIconDragEvent
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QIconDragEvent that has a ritual and that Python can
  call so far, 1 name in all: 'clone'. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIconDragEvent &QIconDragEvent::operator=(const QIconDragEvent
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QIconDragEvent::~QIconDragEvent()': the destructor: Python removes
    its C++ QIconDragEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QIconDragEvent is created by 'QIconDragEvent(...)' at once where
    it is handed a cute object, a list, a map or memory, which Qt reads as it
    is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QIconDragEvent back gives a copy the ritual made for
    Python, in a new cute QIconDragEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIconDragEvent'

  #  A C++ QIconDragEvent Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QIconDragEvent'

  #  Qt's '~QIconDragEvent()'. Naming it makes this a value class: Python
  #  owns every C++ QIconDragEvent behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QIconDragEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def clone(self) -> Optional[QIconDragEvent]:
    """
    Calls Qt's 'QIconDragEvent *QIconDragEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qicondragevent.html#clone

    Returns
    -------

    Optional[QIconDragEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QIconDragEvent *QIconDragEvent::clone() const
    ritual = 'ritual_ZNK14QIconDragEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QIconDragEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QIconDragEvent._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QIconDragEvent:
    """
    Gives a new QIconDragEvent made by Qt's copy constructor: a C++
    QIconDragEvent of its own, which Python owns, holding what this one
    holds.
    """
    return QIconDragEvent(self)

  def __deepcopy__(self, memo: dict) -> QIconDragEvent:
    """As '__copy__': C++ copies a QIconDragEvent whole."""
    return QIconDragEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QIconDragEvent) -> None:
    """
    Calls Qt's 'QIconDragEvent::QIconDragEvent(const QIconDragEvent &a0)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qicondragevent.html#QIconDragEvent

    Parameters
    ----------

    a0 : QIconDragEvent
      Passed on as a value: Qt reads the C++ QIconDragEvent, which stays
      Python's own.
    """
    #  QIconDragEvent::QIconDragEvent(const QIconDragEvent &a0)
    self._noteCreation(QIconDragEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QIconDragEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QIconDragEvent::QIconDragEvent()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qicondragevent.html#QIconDragEvent
    """
    #  QIconDragEvent::QIconDragEvent()
    self._noteCreation(QIconDragEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QIconDragEventC1Ev',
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
