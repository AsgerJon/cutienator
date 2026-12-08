"""
QV4::JIT::BaselineJIT binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4baselinejit_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::JIT::BaselineJIT to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QSet
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BaselineJIT(QV4.Moth.ByteCodeHandler):
  """
  The cute side of Qt's QV4::JIT::BaselineJIT: a plain Python object standing
  in front of one C++ QV4::JIT::BaselineJIT.

  It is built on the cute 'QV4::Moth::ByteCodeHandler', as Qt's
  QV4::JIT::BaselineJIT is built on Qt's QV4::Moth::ByteCodeHandler, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::JIT::BaselineJIT that has a ritual and that
  Python can call so far, 5 names in all: 'generate_Debug', 'generate_Yield',
  'generate_YieldStar', 'generate_Resume', 'endInstruction'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QV4::JIT::BaselineJIT that Python can read
  are attributes, 2 in all: 'function', 'labels'; see the section
  'NAMESPACE'.

  What has no ritual
  ------------------

  133 of the 138 functions Qt declares: 75 leans on 'QV4; 58 Qt's library has
  no name for it, and its code in Qt's source does not compile apart from its
  file.

  What to expect
  --------------

  - The C++ QV4::JIT::BaselineJIT is created at the first use, not by
    'QV4::JIT::BaselineJIT(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::JIT::BaselineJIT.
  - Each name of Qt's QV4::JIT::BaselineJIT that has no cute function yet,
    '__init__', 'generate', holds a function that raises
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
  __qt_class__ = 'QV4::JIT::BaselineJIT'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::JIT::BaselineJIT, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  function = Field()
  labels = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @function.GET
  def _getFunction(self) -> Optional[QV4.Function]:
    """
    Reads Qt's data member 'QV4::Function * QV4::JIT::BaselineJIT::function'.
    """
    #  reads the data member QV4::Function * QV4::JIT::BaselineJIT::function
    address = self.uglySide.call('ritual_get_3QV43JIT11BaselineJIT8function')
    return QV4.Function._cuteAt(address)

  @labels.GET
  def _getLabels(self) -> QSet[int]:
    """
    Reads Qt's data member 'QSet<int> QV4::JIT::BaselineJIT::labels' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QV4::JIT::BaselineJIT. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSet<int> QV4::JIT::BaselineJIT::labels
    address = self.uglySide.call('ritual_get_3QV43JIT11BaselineJIT6labels')
    return QSet[int]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @function.SET
  def _setFunction(self, value: QV4.Function) -> None:
    """
    Writes Qt's data member 'QV4::Function *
    QV4::JIT::BaselineJIT::function'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Function, NoneType)):
      raise TypeException('function', value, QV4.Function, NoneType)
    #  writes the data member QV4::Function * QV4::JIT::BaselineJIT::function
    self.uglySide.call(
        'ritual_set_3QV43JIT11BaselineJIT8function', self._addressOf(value),
    )

  @labels.SET
  def _setLabels(self, value: QSet[int]) -> None:
    """
    Writes Qt's data member 'QSet<int> QV4::JIT::BaselineJIT::labels'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[int](value)
    if not isinstance(value, QSet[int]):
      raise TypeException('labels', value, QSet[int])
    #  writes the data member QSet<int> QV4::JIT::BaselineJIT::labels
    self.uglySide.call(
        'ritual_set_3QV43JIT11BaselineJIT6labels', self._valueOf(value),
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
    Qt's 'QV4::JIT::BaselineJIT::BaselineJIT(QV4::Function *a0)': leans on
    'QV4::JIT::BaselineJIT::generate_As(int)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.JIT.BaselineJIT.__init__' has no cute function yet. Qt's "
        "'QV4::JIT::BaselineJIT::BaselineJIT(QV4::Function *a0)': leans on "
        "'QV4::JIT::BaselineJIT::generate_As(int)', which Qt's source does "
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

  def generate_Debug(self) -> None:
    """
    Calls Qt's 'void QV4::JIT::BaselineJIT::generate_Debug()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-jit-baselinejit.html#generate_Debug
    """
    #  void QV4::JIT::BaselineJIT::generate_Debug()
    self.uglySide.call('ritual_ZN3QV43JIT11BaselineJIT14generate_DebugEv')

  def generate_Yield(self) -> None:
    """
    Calls Qt's 'void QV4::JIT::BaselineJIT::generate_Yield()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-jit-baselinejit.html#generate_Yield
    """
    #  void QV4::JIT::BaselineJIT::generate_Yield()
    self.uglySide.call('ritual_ZN3QV43JIT11BaselineJIT14generate_YieldEv')

  def generate_YieldStar(self) -> None:
    """
    Calls Qt's 'void QV4::JIT::BaselineJIT::generate_YieldStar()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-jit-baselinejit.html#generate_YieldStar
    """
    #  void QV4::JIT::BaselineJIT::generate_YieldStar()
    self.uglySide.call(
        'ritual_ZN3QV43JIT11BaselineJIT18generate_YieldStarEv',
    )

  @overload(int)
  def generate_Resume(self, a0: int) -> None:
    """
    Calls Qt's 'void QV4::JIT::BaselineJIT::generate_Resume(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-jit-baselinejit.html#generate_Resume

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QV4::JIT::BaselineJIT::generate_Resume(int a0)
    self.uglySide.call(
        'ritual_ZN3QV43JIT11BaselineJIT15generate_ResumeEi', a0,
    )

  @overload(QV4.Moth.Instr.Type)
  def endInstruction(self, instr: QV4.Moth.Instr.Type) -> None:
    """
    Calls Qt's 'void QV4::JIT::BaselineJIT::endInstruction(Moth::Instr::Type
    instr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-jit-baselinejit.html#endInstruction

    Parameters
    ----------

    instr : QV4.Moth.Instr.Type
      Passed on as its number.
    """
    #  void QV4::JIT::BaselineJIT::endInstruction(Moth::Instr::Type instr)
    self.uglySide.call(
        'ritual_ZN3QV43JIT11BaselineJIT14endInstructionENS_4Moth5Instr4Type'
        'E',
        instr.value,
    )

  @staticmethod
  def generate(*__, **_) -> Never:
    """
    Qt's 'void QV4::JIT::BaselineJIT::generate()': leans on
    'QV4::JIT::BaselineAssembler::generateEpilogue()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.JIT.BaselineJIT.generate' has no cute function yet. Qt's "
        "'void QV4::JIT::BaselineJIT::generate()': leans on "
        "'QV4::JIT::BaselineAssembler::generateEpilogue()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
