"""
QV4::Compiler::ControlFlowUnwind binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compilercontrolflow_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QV4::Compiler::ControlFlowUnwind to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ControlFlowUnwind(QV4.Compiler.ControlFlow):
  """
  The cute side of Qt's QV4::Compiler::ControlFlowUnwind: a plain Python
  object standing in front of one C++ QV4::Compiler::ControlFlowUnwind.

  It is built on the cute 'QV4::Compiler::ControlFlow', as Qt's
  QV4::Compiler::ControlFlowUnwind is built on Qt's
  QV4::Compiler::ControlFlow, and has everything that class has.

  C++ hands a QV4::Compiler::ControlFlowUnwind around as a copy, so every C++
  QV4::Compiler::ControlFlowUnwind behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QV4::Compiler::ControlFlowUnwind that has a ritual
  and that Python can call so far, 1 name in all: 'setupUnwindHandler'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Compiler::ControlFlowUnwind::~ControlFlowUnwind()': the
    destructor: Python removes its C++ QV4::Compiler::ControlFlowUnwind by
    it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 6 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here; 1 leans on 'QV4.

  What to expect
  --------------

  - The C++ QV4::Compiler::ControlFlowUnwind is created at the first use, not
    by 'QV4::Compiler::ControlFlowUnwind(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Compiler::ControlFlowUnwind back gives a copy
    the ritual made for Python, in a new cute
    QV4::Compiler::ControlFlowUnwind.
  - Each name of Qt's QV4::Compiler::ControlFlowUnwind that has no cute
    function yet, 'emitUnwindHandler', holds a function that raises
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
  __qt_class__ = 'QV4::Compiler::ControlFlowUnwind'

  #  A C++ QV4::Compiler::ControlFlowUnwind Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QV4_Compiler_ControlFlowUnwind'

  #  Qt's '~QV4::Compiler::ControlFlowUnwind()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::Compiler::ControlFlowUnwind behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV48Compiler17ControlFlowUnwindD1Ev'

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

  def __copy__(self) -> ControlFlowUnwind:
    """
    Gives a new QV4::Compiler::ControlFlowUnwind made by Qt's copy
    constructor: a C++ QV4::Compiler::ControlFlowUnwind of its own, which
    Python owns, holding what this one holds.
    """
    return ControlFlowUnwind(self)

  def __deepcopy__(self, memo: dict) -> ControlFlowUnwind:
    """As '__copy__': C++ copies a QV4::Compiler::ControlFlowUnwind whole."""
    return ControlFlowUnwind(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QV4.Compiler.Codegen'], QV4.Compiler.ControlFlow.Type)
  @overload(NoneType, QV4.Compiler.ControlFlow.Type)
  def __init__(
      self,
      cg: Optional[QV4.Compiler.Codegen],
      type: QV4.Compiler.ControlFlow.Type,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Compiler::ControlFlowUnwind::ControlFlowUnwind(Codegen *cg, Type
    type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-controlflowunwind.html

    Parameters
    ----------

    cg : Optional[QV4.Compiler.Codegen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : QV4.Compiler.ControlFlow.Type
      Passed on as its number.
    """
    #  QV4::Compiler::ControlFlowUnwind::ControlFlowUnwind(Codegen *cg, Type
    #      type)
    self._noteCreation(ControlFlowUnwind, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV48Compiler17ControlFlowUnwindC1EPNS0_7CodegenENS0_11Co'
        'ntrolFlow4TypeE',
        self._addressOf(cg), type.value,
    ))

  @overload(THIS)
  def __init__(self, other: ControlFlowUnwind) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Compiler::ControlFlowUnwind::ControlFlowUnwind(const
    QV4::Compiler::ControlFlowUnwind &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-controlflowunwind.html

    Parameters
    ----------

    other : ControlFlowUnwind
      Passed on as a value: Qt reads the C++
      QV4::Compiler::ControlFlowUnwind, which stays Python's own.
    """
    #  QV4::Compiler::ControlFlowUnwind::ControlFlowUnwind(const
    #      QV4::Compiler::ControlFlowUnwind &other)
    self._noteCreation(ControlFlowUnwind, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler17ControlFlowUnwindC1ERKS1_',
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

  def setupUnwindHandler(self) -> None:
    """
    Calls Qt's 'void QV4::Compiler::ControlFlowUnwind::setupUnwindHandler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-controlflowunwind.html
    """
    #  void QV4::Compiler::ControlFlowUnwind::setupUnwindHandler()
    self.uglySide.call(
        'ritual_ZN3QV48Compiler17ControlFlowUnwind18setupUnwindHandlerEv',
    )

  @staticmethod
  def emitUnwindHandler(*__, **_) -> Never:
    """
    Qt's 'void QV4::Compiler::ControlFlowUnwind::emitUnwindHandler()': leans
    on 'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Compiler.ControlFlowUnwind.emitUnwindHandler' has no cute "
        "function yet. Qt's 'void "
        "QV4::Compiler::ControlFlowUnwind::emitUnwindHandler()': leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
