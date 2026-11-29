"""
QV4::Compiler::ControlFlowBlock binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compilercontrolflow_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QV4::Compiler::ControlFlowBlock to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ControlFlowBlock(QV4.Compiler.ControlFlowUnwind):
  """
  The cute side of Qt's QV4::Compiler::ControlFlowBlock: a plain Python
  object standing in front of one C++ QV4::Compiler::ControlFlowBlock.

  It is built on the cute 'QV4::Compiler::ControlFlowUnwind', as Qt's
  QV4::Compiler::ControlFlowBlock is built on Qt's
  QV4::Compiler::ControlFlowUnwind, and has everything that class has.

  C++ hands a QV4::Compiler::ControlFlowBlock around as a copy, so every C++
  QV4::Compiler::ControlFlowBlock behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QV4::Compiler::ControlFlowBlock that has a ritual
  and that Python can call so far, 1 name in all: 'requiresUnwind'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QV4::Compiler::ControlFlowBlock
  that Python can read are attributes, 1 in all: 'block'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Compiler::ControlFlowBlock::~ControlFlowBlock()': the
    destructor: Python removes its C++ QV4::Compiler::ControlFlowBlock by it,
    and has no other use for it.

  What has no ritual
  ------------------

  2 of the 4 functions Qt declares: 2 leans on 'QV4.

  What to expect
  --------------

  - The C++ QV4::Compiler::ControlFlowBlock is created at the first use, not
    by 'QV4::Compiler::ControlFlowBlock(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Compiler::ControlFlowBlock back gives a copy the
    ritual made for Python, in a new cute QV4::Compiler::ControlFlowBlock.
  - Each name of Qt's QV4::Compiler::ControlFlowBlock that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Compiler::ControlFlowBlock'

  #  A C++ QV4::Compiler::ControlFlowBlock Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QV4_Compiler_ControlFlowBlock'

  #  Qt's '~QV4::Compiler::ControlFlowBlock()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::Compiler::ControlFlowBlock behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV48Compiler16ControlFlowBlockD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Compiler::ControlFlowBlock, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  block = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @block.GET
  def _getBlock(self) -> Optional[QV4.Compiler.Context]:
    """
    Reads Qt's data member 'QV4::Compiler::Context *
    QV4::Compiler::ControlFlowBlock::block'.
    """
    #  reads the data member Context * QV4::Compiler::ControlFlowBlock::block
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler16ControlFlowBlock5block',
    )
    return QV4.Compiler.Context._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @block.SET
  def _setBlock(self, value: QV4.Compiler.Context) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::Context *
    QV4::Compiler::ControlFlowBlock::block'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Compiler.Context, NoneType)):
      raise TypeException('block', value, QV4.Compiler.Context, NoneType)
    #  writes the data member Context *
    #      QV4::Compiler::ControlFlowBlock::block
    self.uglySide.call(
        'ritual_set_3QV48Compiler16ControlFlowBlock5block',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QV4::Compiler::ControlFlowBlock::ControlFlowBlock(Codegen *cg,
      QQmlJS::AST::Node *ast)': leans on
      'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
      Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    - Qt's 'QV4::Compiler::ControlFlowBlock::ControlFlowBlock(const
      QV4::Compiler::ControlFlowBlock &other)': leans on
      'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
      Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Compiler.ControlFlowBlock.__init__' has no cute function yet. "
        "Qt's 'QV4::Compiler::ControlFlowBlock::ControlFlowBlock(Codegen "
        "*cg, QQmlJS::AST::Node *ast)': leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken. Qt's "
        "'QV4::Compiler::ControlFlowBlock::ControlFlowBlock(const "
        "QV4::Compiler::ControlFlowBlock &other)': leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  def requiresUnwind(self) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::ControlFlowBlock::requiresUnwind()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-controlflowblock.html#requiresUnwind
    """
    #  bool QV4::Compiler::ControlFlowBlock::requiresUnwind()
    ritual = 'ritual_ZN3QV48Compiler16ControlFlowBlock14requiresUnwindEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler16ControlFlowBlock14requiresUnwindEv')
    return self.uglySide.call(ritual)
