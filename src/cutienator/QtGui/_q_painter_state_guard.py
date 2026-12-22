"""
QPainterStateGuard binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qpainterstateguard.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', 'swap', '__doc__', written by hand on 2026-12-15, and
#  '__enter__', '__exit__', written by hand on 2026-12-22, and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

  from . import QPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']


class QPainterStateGuard(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPainterStateGuard: a plain Python object standing in
  front of one C++ QPainterStateGuard.

  Nothing of Qt takes a QPainterStateGuard over once a program made it, so
  the C++ QPainterStateGuard behind a cute one a program made is Python's
  own: it is removed, by the ritual named in '__delete_ritual__', when the
  cute object goes, and its destructor runs then, as it does in C++ at the
  end of a block: it takes back each 'save' still open on its painter. The
  painter lives as long as the guard, though the program lets go of it first.

  What exists
  -----------

  Every function of Qt's QPainterStateGuard that has a ritual and that Python
  can call so far, 3 names in all: 'swap', 'save', 'restore'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPainterStateGuard::QPainterStateGuard(QPainterStateGuard
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QPainterStateGuard
    &QPainterStateGuard::operator=(QPainterStateGuard &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QPainterStateGuard::~QPainterStateGuard()': the destructor: Python
    removes its C++ QPainterStateGuard by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 10 functions Qt declares: 2 forbidden; 1 not a gap.

  What to expect
  --------------

  - The C++ QPainterStateGuard is created by 'QPainterStateGuard(...)' at
    once, as C++ creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is refused for the painter: Qt saves the state of nothing then,
    which ends the program.
  - Python removes the C++ QPainterStateGuard a program made when its cute
    object goes. One Qt made and handed out is Qt's, and stays.
  """

  #  The enums Qt writes inside QPainterStateGuard, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class InitialState(CuteNum, scoped=True):
    """
    The enum 'QPainterStateGuard::InitialState' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Save = Kee[int](0)
    NoSave = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPainterStateGuard'

  #  Qt's '~QPainterStateGuard()'. C++ cannot copy the class, and nothing of
  #  Qt takes one over, so Python owns the C++ QPainterStateGuard behind a
  #  cute one a program made, and removes it by this ritual when the cute
  #  object goes.
  __delete_ritual__ = 'ritual_ZN18QPainterStateGuardD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __enter__(self) -> QPainterStateGuard:
    """
    Begins a 'with' block: gives this object.
    It saved the state of the painter as it was made.

    Raises
    ------

    RuntimeError
      The block of this object ended before.
    """
    _ = self.uglySide.getAddress()
    return self

  def __exit__(self, *_: Any) -> None:
    """
    Ends the 'with' block: removes the C++ object now, whose destructor
    restores each state of the painter this one saved, as the end of a block
    of C++ does. An exception of the block goes on.
    """
    self.uglySide.removeNow(
        "its 'with' block ended, and the state of the painter was restored")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPainter)
  @overload(QPainter, InitialState)
  def __init__(
      self,
      painter: QPainter,
      state: InitialState = InitialState.Save,
  ) -> None:
    """
    Calls Qt's 'QPainterStateGuard::QPainterStateGuard(QPainter *painter,
    InitialState state)' at once, as C++ does: Qt reads what it is handed as
    it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterstateguard.html#QPainterStateGuard

    Parameters
    ----------

    painter : QPainter
      Passed on as the address of its C++ object, which the guard keeps: it
      holds the painter for as long as it lives. None is refused.

    state : InitialState
      Passed on as its number. May be left out, as in Qt: it is then
      InitialState.Save.
    """
    #  QPainterStateGuard::QPainterStateGuard(QPainter *painter, InitialState
    #      state)
    self._noteCreation(QPainterStateGuard, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QPainterStateGuardC1EP8QPainterNS_12InitialStateE',
        self._addressOf(painter), state.value,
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

  @overload(THIS)
  def swap(self, other: QPainterStateGuard) -> None:
    """
    Calls Qt's 'void QPainterStateGuard::swap(QPainterStateGuard &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterstateguard.html#swap

    Parameters
    ----------

    other : QPainterStateGuard
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object, which stays Python's own.
      Each of the two guards holds both painters from then on.
    """
    #  void QPainterStateGuard::swap(QPainterStateGuard &other)
    self.uglySide.call(
        'ritual_ZN18QPainterStateGuard4swapERS_', self._valueOf(other),
    )
    self._readAlike(other)

  def save(self) -> None:
    """
    Calls Qt's 'void QPainterStateGuard::save()'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterstateguard.html#save
    """
    #  void QPainterStateGuard::save()
    self.uglySide.call('ritual_ZN18QPainterStateGuard4saveEv')

  def restore(self) -> None:
    """
    Calls Qt's 'void QPainterStateGuard::restore()'.

    Qt's own words: https://doc.qt.io/qt-6/qpainterstateguard.html#restore
    """
    #  void QPainterStateGuard::restore()
    self.uglySide.call('ritual_ZN18QPainterStateGuard7restoreEv')
