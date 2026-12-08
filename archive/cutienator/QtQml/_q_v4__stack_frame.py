"""
QV4::StackFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4global_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QV4::StackFrame to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class StackFrame(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::StackFrame: a plain Python object standing in
  front of one C++ QV4::StackFrame.

  C++ hands a QV4::StackFrame around as a copy, so every C++ QV4::StackFrame
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::StackFrame yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QV4::StackFrame that Python
  can read are attributes, 4 in all: 'source', 'function', 'line', 'column';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::StackFrame::~StackFrame()': the destructor: Python removes its
    C++ QV4::StackFrame by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::StackFrame is created at the first use, not by
    'QV4::StackFrame(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::StackFrame back gives a copy the ritual made for
    Python, in a new cute QV4::StackFrame.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::StackFrame'

  #  Qt's '~QV4::StackFrame()'. Naming it makes this a value class: Python
  #  owns every C++ QV4::StackFrame behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN3QV410StackFrameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::StackFrame, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  source = Field()
  function = Field()
  line = Field()
  column = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.GET
  def _getSource(self) -> str:
    """
    Reads Qt's data member 'QString QV4::StackFrame::source'.
    """
    #  reads the data member QString QV4::StackFrame::source
    return self.uglySide.call('ritual_get_3QV410StackFrame6source')

  @function.GET
  def _getFunction(self) -> str:
    """
    Reads Qt's data member 'QString QV4::StackFrame::function'.
    """
    #  reads the data member QString QV4::StackFrame::function
    return self.uglySide.call('ritual_get_3QV410StackFrame8function')

  @line.GET
  def _getLine(self) -> int:
    """
    Reads Qt's data member 'int QV4::StackFrame::line'.
    """
    #  reads the data member int QV4::StackFrame::line
    return self.uglySide.call('ritual_get_3QV410StackFrame4line')

  @column.GET
  def _getColumn(self) -> int:
    """
    Reads Qt's data member 'int QV4::StackFrame::column'.
    """
    #  reads the data member int QV4::StackFrame::column
    return self.uglySide.call('ritual_get_3QV410StackFrame6column')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @source.SET
  def _setSource(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QV4::StackFrame::source'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('source', value, str)
    #  writes the data member QString QV4::StackFrame::source
    self.uglySide.call('ritual_set_3QV410StackFrame6source', value)

  @function.SET
  def _setFunction(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QV4::StackFrame::function'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('function', value, str)
    #  writes the data member QString QV4::StackFrame::function
    self.uglySide.call('ritual_set_3QV410StackFrame8function', value)

  @line.SET
  def _setLine(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::StackFrame::line'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('line', value, int)
    #  writes the data member int QV4::StackFrame::line
    self.uglySide.call('ritual_set_3QV410StackFrame4line', value)

  @column.SET
  def _setColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::StackFrame::column'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('column', value, int)
    #  writes the data member int QV4::StackFrame::column
    self.uglySide.call('ritual_set_3QV410StackFrame6column', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> StackFrame:
    """
    Gives a new QV4::StackFrame made by Qt's copy constructor: a C++
    QV4::StackFrame of its own, which Python owns, holding what this one
    holds.
    """
    return StackFrame(self)

  def __deepcopy__(self, memo: dict) -> StackFrame:
    """As '__copy__': C++ copies a QV4::StackFrame whole."""
    return StackFrame(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::StackFrame::StackFrame()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-stackframe.html#StackFrame
    """
    #  QV4::StackFrame::StackFrame()
    self._noteCreation(StackFrame, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV410StackFrameC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: StackFrame) -> None:
    """
    Notes what was given, for Qt's 'QV4::StackFrame::StackFrame(const
    QV4::StackFrame &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-stackframe.html#StackFrame

    Parameters
    ----------

    other : StackFrame
      Passed on as a value: Qt reads the C++ QV4::StackFrame, which stays
      Python's own.
    """
    #  QV4::StackFrame::StackFrame(const QV4::StackFrame &other)
    self._noteCreation(StackFrame, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV410StackFrameC1ERKS0_', self._valueOf(other),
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
