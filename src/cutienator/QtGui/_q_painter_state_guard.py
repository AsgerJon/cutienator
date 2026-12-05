"""
QPainterStateGuard binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qpainterstateguard.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPainterStateGuard(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPainterStateGuard: a plain Python object standing in
  front of one C++ QPainterStateGuard.

  What exists
  -----------

  Every function of Qt's QPainterStateGuard that has a ritual and that Python
  can call so far, 4 names in all: 'swap', 'save', 'restore',
  'verifyPainter'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QPainterStateGuard that Python can read are
  attributes, 2 in all: 'm_painter', 'm_level'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPainterStateGuard::QPainterStateGuard(QPainterStateGuard
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QPainterStateGuard
    &QPainterStateGuard::operator=(QPainterStateGuard &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QPainterStateGuard::~QPainterStateGuard()': the destructor: Python
    never removes a C++ QPainterStateGuard.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QPainterStateGuard is created at the first use, not by
    'QPainterStateGuard(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPainterStateGuard.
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

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPainterStateGuard, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_painter = Field()
  m_level = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_painter.GET
  def _getM_painter(self) -> Optional[QPainter]:
    """
    Reads Qt's data member 'QPainter * QPainterStateGuard::m_painter'.
    """
    #  reads the data member QPainter * QPainterStateGuard::m_painter
    address = self.uglySide.call('ritual_get_18QPainterStateGuard9m_painter')
    from . import QPainter
    return QPainter._cuteAt(address)

  @m_level.GET
  def _getM_level(self) -> int:
    """
    Reads Qt's data member 'int QPainterStateGuard::m_level'.
    """
    #  reads the data member int QPainterStateGuard::m_level
    return self.uglySide.call('ritual_get_18QPainterStateGuard7m_level')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_painter.SET
  def _setM_painter(self, value: QPainter) -> None:
    """
    Writes Qt's data member 'QPainter * QPainterStateGuard::m_painter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPainter
    if not isinstance(value, (QPainter, NoneType)):
      raise TypeException('m_painter', value, QPainter, NoneType)
    #  writes the data member QPainter * QPainterStateGuard::m_painter
    self.uglySide.call(
        'ritual_set_18QPainterStateGuard9m_painter', self._addressOf(value),
    )

  @m_level.SET
  def _setM_level(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPainterStateGuard::m_level'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_level', value, int)
    #  writes the data member int QPainterStateGuard::m_level
    self.uglySide.call('ritual_set_18QPainterStateGuard7m_level', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPainter)
  @overload(NoneType)
  @overload(QPainter, InitialState)
  @overload(NoneType, InitialState)
  def __init__(
      self,
      painter: Optional[QPainter],
      state: InitialState = InitialState.Save,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QPainterStateGuard::QPainterStateGuard(QPainter *painter, InitialState
    state)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterstateguard.html#QPainterStateGuard

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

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
      change: the change is seen in the object.
    """
    #  void QPainterStateGuard::swap(QPainterStateGuard &other)
    self.uglySide.call(
        'ritual_ZN18QPainterStateGuard4swapERS_', self._addressOf(other),
    )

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

  def verifyPainter(self) -> None:
    """
    Calls Qt's 'void QPainterStateGuard::verifyPainter()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpainterstateguard.html#verifyPainter
    """
    #  void QPainterStateGuard::verifyPainter()
    self.uglySide.call('ritual_ZN18QPainterStateGuard13verifyPainterEv')
