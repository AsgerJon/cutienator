"""
QQmlJSStorageInitializer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsstorageinitializer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQmlJSStorageInitializer to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..QtQml import QV4
from . import QQmlJSCompilePass

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlJSStorageInitializer(QQmlJSCompilePass):
  """
  The cute side of Qt's QQmlJSStorageInitializer: a plain Python object
  standing in front of one C++ QQmlJSStorageInitializer.

  It is built on the cute 'QQmlJSCompilePass', as Qt's
  QQmlJSStorageInitializer is built on Qt's QQmlJSCompilePass, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJSStorageInitializer that has a ritual and that
  Python can call so far, 3 names in all: 'run', 'startInstruction',
  'endInstruction'. None can be made from Python: one comes out of a function
  of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSStorageInitializer::QQmlJSStorageInitializer(const
    QV4::Compiler::JSUnitGenerator *jsUnitGenerator, const QQmlJSTypeResolver
    *typeResolver, QQmlJSLogger *logger, const BasicBlocks &basicBlocks,
    const InstructionAnnotations &annotations)': names
    'QQmlJSCompilePass::BasicBlocks', which has no cute class yet.

  What to expect
  --------------

  - The C++ QQmlJSStorageInitializer is created at the first use, not by
    'QQmlJSStorageInitializer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJSStorageInitializer.
  - Each name of Qt's QQmlJSStorageInitializer that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSStorageInitializer'

  #  A C++ QQmlJSStorageInitializer Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJSStorageInitializer'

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQmlJSStorageInitializer::QQmlJSStorageInitializer(const
    QV4::Compiler::JSUnitGenerator *jsUnitGenerator, const QQmlJSTypeResolver
    *typeResolver, QQmlJSLogger *logger, const BasicBlocks &basicBlocks,
    const InstructionAnnotations &annotations)': names
    'QQmlJSCompilePass::BasicBlocks', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSStorageInitializer.__init__' has no cute function yet. Qt's "
        "'QQmlJSStorageInitializer::QQmlJSStorageInitializer(const "
        "QV4::Compiler::JSUnitGenerator *jsUnitGenerator, const "
        "QQmlJSTypeResolver *typeResolver, QQmlJSLogger *logger, const "
        "BasicBlocks &basicBlocks, const InstructionAnnotations "
        "&annotations)': names 'QQmlJSCompilePass::BasicBlocks', which has "
        "no cute class yet.")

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

  @overload(QQmlJSCompilePass.Function)
  @overload(NoneType)
  def run(
      self,
      function: Optional[QQmlJSCompilePass.Function],
  ) -> QQmlJSCompilePass.BlocksAndAnnotations:
    """
    Calls Qt's 'BlocksAndAnnotations QQmlJSStorageInitializer::run(const
    Function *function)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsstorageinitializer.html#run

    Parameters
    ----------

    function : Optional[QQmlJSCompilePass.Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQmlJSCompilePass.BlocksAndAnnotations
      A new cute QQmlJSCompilePass::BlocksAndAnnotations around the copy Qt
      gave back. Python owns it.
    """
    #  BlocksAndAnnotations QQmlJSStorageInitializer::run(const Function
    #      *function)
    address = self.uglySide.call(
        'ritual_ZN24QQmlJSStorageInitializer3runEPKN17QQmlJSCompilePass8Fun'
        'ctionE',
        self._addressOf(function),
    )
    return QQmlJSCompilePass.BlocksAndAnnotations._cuteOwning(address)

  @overload(QV4.Moth.Instr.Type)
  def startInstruction(
      self,
      a0: QV4.Moth.Instr.Type,
  ) -> QV4.Moth.ByteCodeHandler.Verdict:
    """
    Calls Qt's 'Verdict
    QQmlJSStorageInitializer::startInstruction(QV4::Moth::Instr::Type a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsstorageinitializer.html#startInstruction

    Parameters
    ----------

    a0 : QV4.Moth.Instr.Type
      Passed on as its number.

    Returns
    -------

    QV4.Moth.ByteCodeHandler.Verdict
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QV4.Moth.ByteCodeHandler.Verdict(number)' gives.
    """
    #  Verdict
    #      QQmlJSStorageInitializer::startInstruction(QV4::Moth::Instr::Type
    #      a0)
    ritual = (
        'ritual_ZN24QQmlJSStorageInitializer16startInstructionEN3QV44Moth5I'
        'nstr4TypeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQmlJSStorageInitializer16startInstructionEN3QV44'
          'Moth5Instr4TypeE')
    return QV4.Moth.ByteCodeHandler.Verdict(self.uglySide.call(
        ritual, a0.value,
    ))

  @overload(QV4.Moth.Instr.Type)
  def endInstruction(self, a0: QV4.Moth.Instr.Type) -> None:
    """
    Calls Qt's 'void
    QQmlJSStorageInitializer::endInstruction(QV4::Moth::Instr::Type a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsstorageinitializer.html#endInstruction

    Parameters
    ----------

    a0 : QV4.Moth.Instr.Type
      Passed on as its number.
    """
    #  void QQmlJSStorageInitializer::endInstruction(QV4::Moth::Instr::Type
    #      a0)
    ritual = (
        'ritual_ZN24QQmlJSStorageInitializer14endInstructionEN3QV44Moth5Ins'
        'tr4TypeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQmlJSStorageInitializer14endInstructionEN3QV44Mo'
          'th5Instr4TypeE')
    self.uglySide.call(ritual, a0.value)
