"""
QScxmlExecutableContent::Instruction binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QScxmlExecutableContent::Instruction to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class Instruction(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScxmlExecutableContent::Instruction: a plain Python
  object standing in front of one C++ QScxmlExecutableContent::Instruction.

  C++ hands a QScxmlExecutableContent::Instruction around as a copy, so every
  C++ QScxmlExecutableContent::Instruction behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QScxmlExecutableContent::Instruction yet. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScxmlExecutableContent::Instruction::~Instruction()': the
    destructor: Python removes its C++ QScxmlExecutableContent::Instruction
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QScxmlExecutableContent::Instruction is created at the first use,
    not by 'QScxmlExecutableContent::Instruction(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScxmlExecutableContent::Instruction back gives a
    copy the ritual made for Python, in a new cute
    QScxmlExecutableContent::Instruction.
  """

  #  The enums Qt writes inside QScxmlExecutableContent::Instruction, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class InstructionType(CuteNum):
    """
    The enum 'QScxmlExecutableContent::Instruction::InstructionType' of Qt,
    with the 12 names Qt gives in it.
    """

    Sequence = Kee[int](1)
    Sequences = Kee[int](2)
    Send = Kee[int](3)
    Raise = Kee[int](4)
    Log = Kee[int](5)
    JavaScript = Kee[int](6)
    Assign = Kee[int](7)
    Initialize = Kee[int](8)
    If = Kee[int](9)
    Foreach = Kee[int](10)
    Cancel = Kee[int](11)
    DoneData = Kee[int](12)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlExecutableContent::Instruction'

  #  Qt's '~QScxmlExecutableContent::Instruction()'. Naming it makes this a
  #  value class: Python owns every C++ QScxmlExecutableContent::Instruction
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QScxmlExecutableContent11InstructionD1Ev'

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

  def __copy__(self) -> Instruction:
    """
    Gives a new QScxmlExecutableContent::Instruction made by Qt's copy
    constructor: a C++ QScxmlExecutableContent::Instruction of its own, which
    Python owns, holding what this one holds.
    """
    return Instruction(self)

  def __deepcopy__(self, memo: dict) -> Instruction:
    """As '__copy__': C++ copies a QScxmlExecutableContent::Instruction whole."""
    return Instruction(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::Instruction::Instruction()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-instruction.html
    """
    #  QScxmlExecutableContent::Instruction::Instruction()
    self._noteCreation(Instruction, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent11InstructionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Instruction) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlExecutableContent::Instruction::Instruction(const
    QScxmlExecutableContent::Instruction &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlexecutablecontent-instruction.html

    Parameters
    ----------

    other : Instruction
      Passed on as a value: Qt reads the C++
      QScxmlExecutableContent::Instruction, which stays Python's own.
    """
    #  QScxmlExecutableContent::Instruction::Instruction(const
    #      QScxmlExecutableContent::Instruction &other)
    self._noteCreation(Instruction, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN23QScxmlExecutableContent11InstructionC1ERKS0_',
        self._valueOf(other),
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
