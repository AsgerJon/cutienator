"""
QV4::Compiler::ControlFlowCatch binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compilercontrolflow_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QV4::Compiler::ControlFlowCatch to be private: it declares the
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


class ControlFlowCatch(QV4.Compiler.ControlFlowUnwind):
  """
  The cute side of Qt's QV4::Compiler::ControlFlowCatch: a plain Python
  object standing in front of one C++ QV4::Compiler::ControlFlowCatch.

  It is built on the cute 'QV4::Compiler::ControlFlowUnwind', as Qt's
  QV4::Compiler::ControlFlowCatch is built on Qt's
  QV4::Compiler::ControlFlowUnwind, and has everything that class has.

  C++ hands a QV4::Compiler::ControlFlowCatch around as a copy, so every C++
  QV4::Compiler::ControlFlowCatch behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QV4::Compiler::ControlFlowCatch that has a ritual
  and that Python can call so far, 1 name in all: 'requiresUnwind'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QV4::Compiler::ControlFlowCatch
  that Python can read are attributes, 2 in all: 'catchExpression',
  'insideCatch'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Compiler::ControlFlowCatch::~ControlFlowCatch()': the
    destructor: Python removes its C++ QV4::Compiler::ControlFlowCatch by it,
    and has no other use for it.

  What has no ritual
  ------------------

  3 of the 5 functions Qt declares: 2 leans on 'QV4; 1 the compiler refuses
  its ritual as it would be written here.

  What to expect
  --------------

  - The C++ QV4::Compiler::ControlFlowCatch is created at the first use, not
    by 'QV4::Compiler::ControlFlowCatch(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Compiler::ControlFlowCatch back gives a copy the
    ritual made for Python, in a new cute QV4::Compiler::ControlFlowCatch.
  - Each name of Qt's QV4::Compiler::ControlFlowCatch that has no cute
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
  __qt_class__ = 'QV4::Compiler::ControlFlowCatch'

  #  A C++ QV4::Compiler::ControlFlowCatch Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QV4_Compiler_ControlFlowCatch'

  #  Qt's '~QV4::Compiler::ControlFlowCatch()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::Compiler::ControlFlowCatch behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV48Compiler16ControlFlowCatchD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Compiler::ControlFlowCatch, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  catchExpression = Field()
  insideCatch = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @catchExpression.GET
  def _getCatchExpression(self) -> Optional[QQmlJS.AST.Catch]:
    """
    Reads Qt's data member 'QQmlJS::AST::Catch *
    QV4::Compiler::ControlFlowCatch::catchExpression'.
    """
    #  reads the data member QQmlJS::AST::Catch *
    #      QV4::Compiler::ControlFlowCatch::catchExpression
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler16ControlFlowCatch15catchExpression',
    )
    return QQmlJS.AST.Catch._cuteAt(address)

  @insideCatch.GET
  def _getInsideCatch(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::Compiler::ControlFlowCatch::insideCatch'.
    """
    #  reads the data member bool
    #      QV4::Compiler::ControlFlowCatch::insideCatch
    return self.uglySide.call(
        'ritual_get_3QV48Compiler16ControlFlowCatch11insideCatch',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @catchExpression.SET
  def _setCatchExpression(self, value: QQmlJS.AST.Catch) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Catch *
    QV4::Compiler::ControlFlowCatch::catchExpression'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Catch, NoneType)):
      raise TypeException(
          'catchExpression', value, QQmlJS.AST.Catch, NoneType)
    #  writes the data member QQmlJS::AST::Catch *
    #      QV4::Compiler::ControlFlowCatch::catchExpression
    self.uglySide.call(
        'ritual_set_3QV48Compiler16ControlFlowCatch15catchExpression',
        self._addressOf(value),
    )

  @insideCatch.SET
  def _setInsideCatch(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::Compiler::ControlFlowCatch::insideCatch'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('insideCatch', value, bool)
    #  writes the data member bool
    #      QV4::Compiler::ControlFlowCatch::insideCatch
    self.uglySide.call(
        'ritual_set_3QV48Compiler16ControlFlowCatch11insideCatch', value,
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
    - Qt's 'QV4::Compiler::ControlFlowCatch::ControlFlowCatch(Codegen *cg,
      QQmlJS::AST::Catch *catchExpression)': leans on
      'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
      Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    - Qt's 'QV4::Compiler::ControlFlowCatch::ControlFlowCatch(const
      QV4::Compiler::ControlFlowCatch &other)': leans on
      'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
      Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Compiler.ControlFlowCatch.__init__' has no cute function yet. "
        "Qt's 'QV4::Compiler::ControlFlowCatch::ControlFlowCatch(Codegen "
        "*cg, QQmlJS::AST::Catch *catchExpression)': leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken. Qt's "
        "'QV4::Compiler::ControlFlowCatch::ControlFlowCatch(const "
        "QV4::Compiler::ControlFlowCatch &other)': leans on "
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
    Calls Qt's 'bool QV4::Compiler::ControlFlowCatch::requiresUnwind()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-controlflowcatch.html#requiresUnwind
    """
    #  bool QV4::Compiler::ControlFlowCatch::requiresUnwind()
    ritual = 'ritual_ZN3QV48Compiler16ControlFlowCatch14requiresUnwindEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler16ControlFlowCatch14requiresUnwindEv')
    return self.uglySide.call(ritual)
