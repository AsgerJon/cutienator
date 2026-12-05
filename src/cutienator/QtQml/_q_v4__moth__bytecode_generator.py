"""
QV4::Moth::BytecodeGenerator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4bytecodegenerator_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QV4::Moth::BytecodeGenerator to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BytecodeGenerator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Moth::BytecodeGenerator: a plain Python object
  standing in front of one C++ QV4::Moth::BytecodeGenerator.

  What exists
  -----------

  Every function of Qt's QV4::Moth::BytecodeGenerator that has a ritual and
  that Python can call so far, 9 names in all: 'label', 'newLabel',
  'newExceptionHandler', 'exceptionHandler', 'registerCount',
  'currentRegister', 'clearLastInstruction', 'addLoopStart', 'setError'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QV4::Moth::BytecodeGenerator that Python can read are attributes, 13 in
  all: 'instructions', 'labels', 'currentExceptionHandler', 'regCount',
  'currentReg', 'startLine', 'currentLine', 'currentStatement',
  'currentSourceLocation', 'debugMode', 'hasError', 'lastInstrType',
  'lastInstr'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  24 of the 34 functions Qt declares: 13 leans on 'QV4; 5 cannot be called
  and cannot be called through the meta-object and cannot be copied; 4 not a
  gap; 2 a template.

  What to expect
  --------------

  - The C++ QV4::Moth::BytecodeGenerator is created at the first use, not by
    'QV4::Moth::BytecodeGenerator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Moth::BytecodeGenerator.
  - Each name of Qt's QV4::Moth::BytecodeGenerator that has no cute function
    yet, 'addCJumpInstruction', 'addInstruction', 'addJumpInstruction',
    'checkException', 'finalize', 'incrementStatement', 'jump', 'jumpFalse',
    'jumpNoException', 'jumpNotUndefined', 'jumpOptionalLookup',
    'jumpOptionalProperty', 'jumpStrictEqual', 'jumpStrictNotEqual',
    'jumpTrue', 'newRegister', 'newRegisterArray', 'setLocation',
    'setUnwindHandler', 'unwindToLabel', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QV4::Moth::BytecodeGenerator, each a class
  #  in here as in C++.

  class ExceptionHandler(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Moth::BytecodeGenerator::ExceptionHandler: a
    plain Python object standing in front of one C++
    QV4::Moth::BytecodeGenerator::ExceptionHandler.

    C++ hands a QV4::Moth::BytecodeGenerator::ExceptionHandler around as a
    copy, so every C++ QV4::Moth::BytecodeGenerator::ExceptionHandler behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Moth::BytecodeGenerator::ExceptionHandler
    that has a ritual and that Python can call so far, 1 name in all:
    'isValid'. It can be made from Python, in 3 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QV4::Moth::BytecodeGenerator::ExceptionHandler::~ExceptionHandler()':
      the destructor: Python removes its C++
      QV4::Moth::BytecodeGenerator::ExceptionHandler by it, and has no other
      use for it.
    - Qt's 'QV4::Moth::BytecodeGenerator::ExceptionHandler::ExceptionHandler(
      ExceptionHandler &&a0)': takes a type Python has no way to hand over
      yet.
    - Qt's 'ExceptionHandler
      &QV4::Moth::BytecodeGenerator::ExceptionHandler::operator=(const
      ExceptionHandler &a0)': assignment: Python binds a name and has no
      operator for it.
    - Qt's 'ExceptionHandler
      &QV4::Moth::BytecodeGenerator::ExceptionHandler::operator=(
      ExceptionHandler &&a0)': assignment: Python binds a name and has no
      operator for it.

    What to expect
    --------------

    - The C++ QV4::Moth::BytecodeGenerator::ExceptionHandler is created at
      the first use, not by
      'QV4::Moth::BytecodeGenerator::ExceptionHandler(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Moth::BytecodeGenerator::ExceptionHandler back
      gives a copy the ritual made for Python, in a new cute
      QV4::Moth::BytecodeGenerator::ExceptionHandler.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      BytecodeGenerator = WAIT['QV4.Moth.BytecodeGenerator']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Moth::BytecodeGenerator::ExceptionHandler'

    #  What C++ makes a QV4::Moth::BytecodeGenerator::ExceptionHandler of,
    #  unasked, where a QV4::Moth::BytecodeGenerator::ExceptionHandler is
    #  taken: the one argument of each constructor Qt does not declare
    #  'explicit'. A call given one of these where a
    #  QV4::Moth::BytecodeGenerator::ExceptionHandler is taken makes one of
    #  it; see 'CuteSpace'.
    __implicit_from__ = ('QV4.Moth.BytecodeGenerator',)

    #  Qt's '~QV4::Moth::BytecodeGenerator::ExceptionHandler()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QV4::Moth::BytecodeGenerator::ExceptionHandler behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV44Moth17BytecodeGenerator16ExceptionHandlerD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool
      QV4::Moth::BytecodeGenerator::ExceptionHandler::isValid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-exceptionhandler.html
      """
      #  bool QV4::Moth::BytecodeGenerator::ExceptionHandler::isValid() const
      return self.uglySide.call(
          'ritual_ZNK3QV44Moth17BytecodeGenerator16ExceptionHandler7isValid'
          'Ev',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExceptionHandler:
      """
      Gives a new QV4::Moth::BytecodeGenerator::ExceptionHandler made by Qt's
      copy constructor: a C++ QV4::Moth::BytecodeGenerator::ExceptionHandler
      of its own, which Python owns, holding what this one holds.
      """
      return BytecodeGenerator.ExceptionHandler(self)

    def __deepcopy__(self, memo: dict) -> ExceptionHandler:
      """As '__copy__': C++ copies a QV4::Moth::BytecodeGenerator::ExceptionHandler whole."""
      return BytecodeGenerator.ExceptionHandler(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Moth::BytecodeGenerator::ExceptionHandler::ExceptionHandler()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-exceptionhandler.html
      """
      #  QV4::Moth::BytecodeGenerator::ExceptionHandler::ExceptionHandler()
      self._noteCreation(
          BytecodeGenerator.ExceptionHandler, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV44Moth17BytecodeGenerator16ExceptionHandlerC1Ev',
          ))

    @overload(BytecodeGenerator)
    @overload(NoneType)
    def __init__(self, generator: Optional[BytecodeGenerator]) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Moth::BytecodeGenerator::ExceptionHandler::ExceptionHandler(
      BytecodeGenerator *generator)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-exceptionhandler.html

      Parameters
      ----------

      generator : Optional[BytecodeGenerator]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QV4::Moth::BytecodeGenerator::ExceptionHandler::
      #      ExceptionHandler(BytecodeGenerator *generator)
      self._noteCreation(
          BytecodeGenerator.ExceptionHandler, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV44Moth17BytecodeGenerator16ExceptionHandlerC1EPS'
              '1_',
              self._addressOf(generator),
          ))

    @overload(THIS)
    def __init__(self, a0: BytecodeGenerator.ExceptionHandler) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Moth::BytecodeGenerator::ExceptionHandler::ExceptionHandler(const
      ExceptionHandler &a0)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-exceptionhandler.html

      Parameters
      ----------

      a0 : BytecodeGenerator.ExceptionHandler
        Passed on as a value: Qt reads the C++
        QV4::Moth::BytecodeGenerator::ExceptionHandler, which stays Python's
        own.
      """
      #  QV4::Moth::BytecodeGenerator::ExceptionHandler::
      #      ExceptionHandler(const ExceptionHandler &a0)
      self._noteCreation(
          BytecodeGenerator.ExceptionHandler, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV44Moth17BytecodeGenerator16ExceptionHandlerC1ERK'
              'S2_',
              self._valueOf(a0),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class I(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Moth::BytecodeGenerator::I: a plain Python
    object standing in front of one C++ QV4::Moth::BytecodeGenerator::I.

    C++ hands a QV4::Moth::BytecodeGenerator::I around as a copy, so every
    C++ QV4::Moth::BytecodeGenerator::I behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QV4::Moth::BytecodeGenerator::I yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::Moth::BytecodeGenerator::I that Python can read are attributes, 7 in
    all: 'type', 'size', 'position', 'line', 'statement', 'offsetForJump',
    'linkedLabel'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Moth::BytecodeGenerator::I::~I()': the destructor: Python
      removes its C++ QV4::Moth::BytecodeGenerator::I by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QV4::Moth::BytecodeGenerator::I is created at the first use,
      not by 'QV4::Moth::BytecodeGenerator::I(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Moth::BytecodeGenerator::I back gives a copy
      the ritual made for Python, in a new cute
      QV4::Moth::BytecodeGenerator::I.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Moth::BytecodeGenerator::I'

    #  Qt's '~QV4::Moth::BytecodeGenerator::I()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Moth::BytecodeGenerator::I
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV44Moth17BytecodeGenerator1ID1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Moth::BytecodeGenerator::I, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    type = Field()
    size = Field()
    position = Field()
    line = Field()
    statement = Field()
    offsetForJump = Field()
    linkedLabel = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> QV4.Moth.Instr.Type:
      """
      Reads Qt's data member 'QV4::Moth::Instr::Type
      QV4::Moth::BytecodeGenerator::I::type'.
      """
      #  reads the data member Moth::Instr::Type
      #      QV4::Moth::BytecodeGenerator::I::type
      return QV4.Moth.Instr.Type(self.uglySide.call(
          'ritual_get_3QV44Moth17BytecodeGenerator1I4type',
      ))

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'short QV4::Moth::BytecodeGenerator::I::size'.
      """
      #  reads the data member short QV4::Moth::BytecodeGenerator::I::size
      return self.uglySide.call(
          'ritual_get_3QV44Moth17BytecodeGenerator1I4size',
      )

    @position.GET
    def _getPosition(self) -> int:
      """
      Reads Qt's data member 'uint
      QV4::Moth::BytecodeGenerator::I::position'.
      """
      #  reads the data member uint QV4::Moth::BytecodeGenerator::I::position
      return self.uglySide.call(
          'ritual_get_3QV44Moth17BytecodeGenerator1I8position',
      )

    @line.GET
    def _getLine(self) -> int:
      """
      Reads Qt's data member 'int QV4::Moth::BytecodeGenerator::I::line'.
      """
      #  reads the data member int QV4::Moth::BytecodeGenerator::I::line
      return self.uglySide.call(
          'ritual_get_3QV44Moth17BytecodeGenerator1I4line',
      )

    @statement.GET
    def _getStatement(self) -> int:
      """
      Reads Qt's data member 'int
      QV4::Moth::BytecodeGenerator::I::statement'.
      """
      #  reads the data member int QV4::Moth::BytecodeGenerator::I::statement
      return self.uglySide.call(
          'ritual_get_3QV44Moth17BytecodeGenerator1I9statement',
      )

    @offsetForJump.GET
    def _getOffsetForJump(self) -> int:
      """
      Reads Qt's data member 'int
      QV4::Moth::BytecodeGenerator::I::offsetForJump'.
      """
      #  reads the data member int
      #      QV4::Moth::BytecodeGenerator::I::offsetForJump
      return self.uglySide.call(
          'ritual_get_3QV44Moth17BytecodeGenerator1I13offsetForJump',
      )

    @linkedLabel.GET
    def _getLinkedLabel(self) -> int:
      """
      Reads Qt's data member 'int
      QV4::Moth::BytecodeGenerator::I::linkedLabel'.
      """
      #  reads the data member int
      #      QV4::Moth::BytecodeGenerator::I::linkedLabel
      return self.uglySide.call(
          'ritual_get_3QV44Moth17BytecodeGenerator1I11linkedLabel',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: QV4.Moth.Instr.Type) -> None:
      """
      Writes Qt's data member 'QV4::Moth::Instr::Type
      QV4::Moth::BytecodeGenerator::I::type'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QV4.Moth.Instr.Type):
        raise TypeException('type', value, QV4.Moth.Instr.Type)
      #  writes the data member Moth::Instr::Type
      #      QV4::Moth::BytecodeGenerator::I::type
      self.uglySide.call(
          'ritual_set_3QV44Moth17BytecodeGenerator1I4type', value.value,
      )

    @size.SET
    def _setSize(self, value: int) -> None:
      """
      Writes Qt's data member 'short QV4::Moth::BytecodeGenerator::I::size'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('size', value, int)
      #  writes the data member short QV4::Moth::BytecodeGenerator::I::size
      self.uglySide.call(
          'ritual_set_3QV44Moth17BytecodeGenerator1I4size', value,
      )

    @position.SET
    def _setPosition(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QV4::Moth::BytecodeGenerator::I::position'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('position', value, int)
      #  writes the data member uint
      #      QV4::Moth::BytecodeGenerator::I::position
      self.uglySide.call(
          'ritual_set_3QV44Moth17BytecodeGenerator1I8position', value,
      )

    @line.SET
    def _setLine(self, value: int) -> None:
      """
      Writes Qt's data member 'int QV4::Moth::BytecodeGenerator::I::line'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('line', value, int)
      #  writes the data member int QV4::Moth::BytecodeGenerator::I::line
      self.uglySide.call(
          'ritual_set_3QV44Moth17BytecodeGenerator1I4line', value,
      )

    @statement.SET
    def _setStatement(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QV4::Moth::BytecodeGenerator::I::statement'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('statement', value, int)
      #  writes the data member int
      #      QV4::Moth::BytecodeGenerator::I::statement
      self.uglySide.call(
          'ritual_set_3QV44Moth17BytecodeGenerator1I9statement', value,
      )

    @offsetForJump.SET
    def _setOffsetForJump(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QV4::Moth::BytecodeGenerator::I::offsetForJump'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offsetForJump', value, int)
      #  writes the data member int
      #      QV4::Moth::BytecodeGenerator::I::offsetForJump
      self.uglySide.call(
          'ritual_set_3QV44Moth17BytecodeGenerator1I13offsetForJump', value,
      )

    @linkedLabel.SET
    def _setLinkedLabel(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QV4::Moth::BytecodeGenerator::I::linkedLabel'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('linkedLabel', value, int)
      #  writes the data member int
      #      QV4::Moth::BytecodeGenerator::I::linkedLabel
      self.uglySide.call(
          'ritual_set_3QV44Moth17BytecodeGenerator1I11linkedLabel', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> I:
      """
      Gives a new QV4::Moth::BytecodeGenerator::I made by Qt's copy
      constructor: a C++ QV4::Moth::BytecodeGenerator::I of its own, which
      Python owns, holding what this one holds.
      """
      return BytecodeGenerator.I(self)

    def __deepcopy__(self, memo: dict) -> I:
      """As '__copy__': C++ copies a QV4::Moth::BytecodeGenerator::I whole."""
      return BytecodeGenerator.I(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Moth::BytecodeGenerator::I::I()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-i.html#I
      """
      #  QV4::Moth::BytecodeGenerator::I::I()
      self._noteCreation(BytecodeGenerator.I, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV44Moth17BytecodeGenerator1IC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: BytecodeGenerator.I) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Moth::BytecodeGenerator::I::I(const
      QV4::Moth::BytecodeGenerator::I &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-i.html#I

      Parameters
      ----------

      other : BytecodeGenerator.I
        Passed on as a value: Qt reads the C++
        QV4::Moth::BytecodeGenerator::I, which stays Python's own.
      """
      #  QV4::Moth::BytecodeGenerator::I::I(const
      #      QV4::Moth::BytecodeGenerator::I &other)
      self._noteCreation(BytecodeGenerator.I, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV44Moth17BytecodeGenerator1IC1ERKS2_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QV4::Moth::BytecodeGenerator::I>': the list of
  #  QV4::Moth::BytecodeGenerator::I, which 'QList[I]' gives. It is made
  #  here, so that there is one as soon as there can be a
  #  QV4::Moth::BytecodeGenerator::I.
  QList.createSpecialization(
      I, 'value',
      make='ritual_list_make_QV4__Moth__BytecodeGenerator__I',
      add='ritual_list_add_QV4__Moth__BytecodeGenerator__I',
      size='ritual_list_size_QV4__Moth__BytecodeGenerator__I',
      at='ritual_list_at_QV4__Moth__BytecodeGenerator__I',
      drop='ritual_list_drop_QV4__Moth__BytecodeGenerator__I',
  )

  class Jump(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Moth::BytecodeGenerator::Jump: a plain Python
    object standing in front of one C++ QV4::Moth::BytecodeGenerator::Jump.

    What exists
    -----------

    Every function of Qt's QV4::Moth::BytecodeGenerator::Jump that has a
    ritual and that Python can call so far, 1 name in all: 'link'. It can be
    made from Python, in 1 way; see '__init__'. The data members of Qt's
    QV4::Moth::BytecodeGenerator::Jump that Python can read are attributes, 2
    in all: 'generator', 'index'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Moth::BytecodeGenerator::Jump::~Jump()': the destructor:
      Python never removes a C++ QV4::Moth::BytecodeGenerator::Jump.
    - Qt's 'QV4::Moth::BytecodeGenerator::Jump::Jump(Jump &&j)': takes a type
      Python has no way to hand over yet.
    - Qt's 'void QV4::Moth::BytecodeGenerator::Jump::link(Label l)': names
      'QV4::Moth::BytecodeGenerator::Label', which stands beside this class
      inside 'QV4::Moth::BytecodeGenerator' and cannot be named from here.

    What has no ritual
    ------------------

    3 of the 8 functions Qt declares: 3 forbidden.

    What to expect
    --------------

    - The C++ QV4::Moth::BytecodeGenerator::Jump is created at the first use,
      not by 'QV4::Moth::BytecodeGenerator::Jump(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QV4::Moth::BytecodeGenerator::Jump.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      BytecodeGenerator = WAIT['QV4.Moth.BytecodeGenerator']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Moth::BytecodeGenerator::Jump'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Moth::BytecodeGenerator::Jump, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    generator = Field()
    index = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @generator.GET
    def _getGenerator(self) -> Optional[BytecodeGenerator]:
      """
      Reads Qt's data member 'QV4::Moth::BytecodeGenerator *
      QV4::Moth::BytecodeGenerator::Jump::generator'.
      """
      #  reads the data member BytecodeGenerator *
      #      QV4::Moth::BytecodeGenerator::Jump::generator
      address = self.uglySide.call(
          'ritual_get_3QV44Moth17BytecodeGenerator4Jump9generator',
      )
      return BytecodeGenerator._cuteAt(address)

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'int QV4::Moth::BytecodeGenerator::Jump::index'.
      """
      #  reads the data member int QV4::Moth::BytecodeGenerator::Jump::index
      return self.uglySide.call(
          'ritual_get_3QV44Moth17BytecodeGenerator4Jump5index',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @generator.SET
    def _setGenerator(self, value: BytecodeGenerator) -> None:
      """
      Writes Qt's data member 'QV4::Moth::BytecodeGenerator *
      QV4::Moth::BytecodeGenerator::Jump::generator'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (BytecodeGenerator, NoneType)):
        raise TypeException('generator', value, BytecodeGenerator, NoneType)
      #  writes the data member BytecodeGenerator *
      #      QV4::Moth::BytecodeGenerator::Jump::generator
      self.uglySide.call(
          'ritual_set_3QV44Moth17BytecodeGenerator4Jump9generator',
          self._addressOf(value),
      )

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QV4::Moth::BytecodeGenerator::Jump::index'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member int QV4::Moth::BytecodeGenerator::Jump::index
      self.uglySide.call(
          'ritual_set_3QV44Moth17BytecodeGenerator4Jump5index', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(BytecodeGenerator, int)
    @overload(NoneType, int)
    def __init__(
        self,
        generator: Optional[BytecodeGenerator],
        instruction: int,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Moth::BytecodeGenerator::Jump::Jump(BytecodeGenerator *generator,
      int instruction)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-jump.html#Jump

      Parameters
      ----------

      generator : Optional[BytecodeGenerator]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      instruction : int
        Passed on as it is.
      """
      #  QV4::Moth::BytecodeGenerator::Jump::Jump(BytecodeGenerator
      #      *generator, int instruction)
      self._noteCreation(BytecodeGenerator.Jump, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV44Moth17BytecodeGenerator4JumpC1EPS1_i',
          self._addressOf(generator), instruction,
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def link(self) -> None:
      """
      Calls Qt's 'void QV4::Moth::BytecodeGenerator::Jump::link()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-jump.html#link
      """
      #  void QV4::Moth::BytecodeGenerator::Jump::link()
      self.uglySide.call('ritual_ZN3QV44Moth17BytecodeGenerator4Jump4linkEv')

  class Label(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Moth::BytecodeGenerator::Label: a plain Python
    object standing in front of one C++ QV4::Moth::BytecodeGenerator::Label.

    C++ hands a QV4::Moth::BytecodeGenerator::Label around as a copy, so
    every C++ QV4::Moth::BytecodeGenerator::Label behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Moth::BytecodeGenerator::Label that has a
    ritual and that Python can call so far, 2 names in all: 'link',
    'isValid'. It can be made from Python, in 3 ways; see '__init__'. The
    data members of Qt's QV4::Moth::BytecodeGenerator::Label that Python can
    read are attributes, 2 in all: 'generator', 'index'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Moth::BytecodeGenerator::Label::~Label()': the destructor:
      Python removes its C++ QV4::Moth::BytecodeGenerator::Label by it, and
      has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Moth::BytecodeGenerator::Label is created at the first
      use, not by 'QV4::Moth::BytecodeGenerator::Label(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Moth::BytecodeGenerator::Label back gives a
      copy the ritual made for Python, in a new cute
      QV4::Moth::BytecodeGenerator::Label.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      BytecodeGenerator = WAIT['QV4.Moth.BytecodeGenerator']

    #  The enums Qt writes inside QV4::Moth::BytecodeGenerator::Label, each a
    #  class in here as in C++, and the names Qt has for the combinations of
    #  its flags enums.

    class LinkMode(CuteNum):
      """
      The enum 'QV4::Moth::BytecodeGenerator::Label::LinkMode' of Qt, with
      the 2 names Qt gives in it.
      """

      LinkNow = Kee[int](0)
      LinkLater = Kee[int](1)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Moth::BytecodeGenerator::Label'

    #  What C++ makes a QV4::Moth::BytecodeGenerator::Label of, unasked,
    #  where a QV4::Moth::BytecodeGenerator::Label is taken: the one argument
    #  of each constructor Qt does not declare 'explicit'. A call given one
    #  of these where a QV4::Moth::BytecodeGenerator::Label is taken makes
    #  one of it; see 'CuteSpace'.
    __implicit_from__ = ('QV4.Moth.BytecodeGenerator',)

    #  Qt's '~QV4::Moth::BytecodeGenerator::Label()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Moth::BytecodeGenerator::Label
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV44Moth17BytecodeGenerator5LabelD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Moth::BytecodeGenerator::Label, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    generator = Field()
    index = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @generator.GET
    def _getGenerator(self) -> Optional[BytecodeGenerator]:
      """
      Reads Qt's data member 'QV4::Moth::BytecodeGenerator *
      QV4::Moth::BytecodeGenerator::Label::generator'.
      """
      #  reads the data member BytecodeGenerator *
      #      QV4::Moth::BytecodeGenerator::Label::generator
      address = self.uglySide.call(
          'ritual_get_3QV44Moth17BytecodeGenerator5Label9generator',
      )
      return BytecodeGenerator._cuteAt(address)

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QV4::Moth::BytecodeGenerator::Label::index'.
      """
      #  reads the data member int QV4::Moth::BytecodeGenerator::Label::index
      return self.uglySide.call(
          'ritual_get_3QV44Moth17BytecodeGenerator5Label5index',
      )

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QV4::Moth::BytecodeGenerator::Label::isValid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-label.html#isValid
      """
      #  bool QV4::Moth::BytecodeGenerator::Label::isValid() const
      return self.uglySide.call(
          'ritual_ZNK3QV44Moth17BytecodeGenerator5Label7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @generator.SET
    def _setGenerator(self, value: BytecodeGenerator) -> None:
      """
      Writes Qt's data member 'QV4::Moth::BytecodeGenerator *
      QV4::Moth::BytecodeGenerator::Label::generator'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (BytecodeGenerator, NoneType)):
        raise TypeException('generator', value, BytecodeGenerator, NoneType)
      #  writes the data member BytecodeGenerator *
      #      QV4::Moth::BytecodeGenerator::Label::generator
      self.uglySide.call(
          'ritual_set_3QV44Moth17BytecodeGenerator5Label9generator',
          self._addressOf(value),
      )

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QV4::Moth::BytecodeGenerator::Label::index'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member int
      #      QV4::Moth::BytecodeGenerator::Label::index
      self.uglySide.call(
          'ritual_set_3QV44Moth17BytecodeGenerator5Label5index', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Label:
      """
      Gives a new QV4::Moth::BytecodeGenerator::Label made by Qt's copy
      constructor: a C++ QV4::Moth::BytecodeGenerator::Label of its own,
      which Python owns, holding what this one holds.
      """
      return BytecodeGenerator.Label(self)

    def __deepcopy__(self, memo: dict) -> Label:
      """As '__copy__': C++ copies a QV4::Moth::BytecodeGenerator::Label whole."""
      return BytecodeGenerator.Label(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Moth::BytecodeGenerator::Label::Label()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-label.html#Label
      """
      #  QV4::Moth::BytecodeGenerator::Label::Label()
      self._noteCreation(BytecodeGenerator.Label, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV44Moth17BytecodeGenerator5LabelC1Ev',
      ))

    @overload(BytecodeGenerator)
    @overload(NoneType)
    @overload(BytecodeGenerator, LinkMode)
    @overload(NoneType, LinkMode)
    def __init__(
        self,
        generator: Optional[BytecodeGenerator],
        mode: LinkMode = LinkMode.LinkNow,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Moth::BytecodeGenerator::Label::Label(BytecodeGenerator
      *generator, LinkMode mode)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-label.html#Label

      Parameters
      ----------

      generator : Optional[BytecodeGenerator]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      mode : LinkMode
        Passed on as its number. May be left out, as in Qt: it is then
        LinkMode.LinkNow.
      """
      #  QV4::Moth::BytecodeGenerator::Label::Label(BytecodeGenerator
      #      *generator, LinkMode mode)
      self._noteCreation(BytecodeGenerator.Label, lambda: Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV44Moth17BytecodeGenerator5LabelC1EPS1_NS2_8LinkModeE',
          self._addressOf(generator), mode.value,
      ))

    @overload(THIS)
    def __init__(self, other: BytecodeGenerator.Label) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Moth::BytecodeGenerator::Label::Label(const
      QV4::Moth::BytecodeGenerator::Label &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-label.html#Label

      Parameters
      ----------

      other : BytecodeGenerator.Label
        Passed on as a value: Qt reads the C++
        QV4::Moth::BytecodeGenerator::Label, which stays Python's own.
      """
      #  QV4::Moth::BytecodeGenerator::Label::Label(const
      #      QV4::Moth::BytecodeGenerator::Label &other)
      self._noteCreation(BytecodeGenerator.Label, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV44Moth17BytecodeGenerator5LabelC1ERKS2_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def link(self) -> None:
      """
      Calls Qt's 'void QV4::Moth::BytecodeGenerator::Label::link() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-label.html#link
      """
      #  void QV4::Moth::BytecodeGenerator::Label::link() const
      self.uglySide.call(
          'ritual_ZNK3QV44Moth17BytecodeGenerator5Label4linkEv',
      )

  class LabelInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Moth::BytecodeGenerator::LabelInfo: a plain
    Python object standing in front of one C++
    QV4::Moth::BytecodeGenerator::LabelInfo.

    C++ hands a QV4::Moth::BytecodeGenerator::LabelInfo around as a copy, so
    every C++ QV4::Moth::BytecodeGenerator::LabelInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QV4::Moth::BytecodeGenerator::LabelInfo yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::Moth::BytecodeGenerator::LabelInfo that Python can read are
    attributes, 1 in all: 'labelIndex'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Moth::BytecodeGenerator::LabelInfo::~LabelInfo()': the
      destructor: Python removes its C++
      QV4::Moth::BytecodeGenerator::LabelInfo by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Moth::BytecodeGenerator::LabelInfo is created at the first
      use, not by 'QV4::Moth::BytecodeGenerator::LabelInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Moth::BytecodeGenerator::LabelInfo back gives
      a copy the ritual made for Python, in a new cute
      QV4::Moth::BytecodeGenerator::LabelInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Moth::BytecodeGenerator::LabelInfo'

    #  Qt's '~QV4::Moth::BytecodeGenerator::LabelInfo()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QV4::Moth::BytecodeGenerator::LabelInfo behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV44Moth17BytecodeGenerator9LabelInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Moth::BytecodeGenerator::LabelInfo, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    labelIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @labelIndex.GET
    def _getLabelIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QV4::Moth::BytecodeGenerator::LabelInfo::labelIndex'.
      """
      #  reads the data member int
      #      QV4::Moth::BytecodeGenerator::LabelInfo::labelIndex
      return self.uglySide.call(
          'ritual_get_3QV44Moth17BytecodeGenerator9LabelInfo10labelIndex',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @labelIndex.SET
    def _setLabelIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QV4::Moth::BytecodeGenerator::LabelInfo::labelIndex'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('labelIndex', value, int)
      #  writes the data member int
      #      QV4::Moth::BytecodeGenerator::LabelInfo::labelIndex
      self.uglySide.call(
          'ritual_set_3QV44Moth17BytecodeGenerator9LabelInfo10labelIndex',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LabelInfo:
      """
      Gives a new QV4::Moth::BytecodeGenerator::LabelInfo made by Qt's copy
      constructor: a C++ QV4::Moth::BytecodeGenerator::LabelInfo of its own,
      which Python owns, holding what this one holds.
      """
      return BytecodeGenerator.LabelInfo(self)

    def __deepcopy__(self, memo: dict) -> LabelInfo:
      """As '__copy__': C++ copies a QV4::Moth::BytecodeGenerator::LabelInfo whole."""
      return BytecodeGenerator.LabelInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Moth::BytecodeGenerator::LabelInfo::LabelInfo()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-labelinfo.html
      """
      #  QV4::Moth::BytecodeGenerator::LabelInfo::LabelInfo()
      self._noteCreation(
          BytecodeGenerator.LabelInfo, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV44Moth17BytecodeGenerator9LabelInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: BytecodeGenerator.LabelInfo) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Moth::BytecodeGenerator::LabelInfo::LabelInfo(const
      QV4::Moth::BytecodeGenerator::LabelInfo &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator-labelinfo.html

      Parameters
      ----------

      other : BytecodeGenerator.LabelInfo
        Passed on as a value: Qt reads the C++
        QV4::Moth::BytecodeGenerator::LabelInfo, which stays Python's own.
      """
      #  QV4::Moth::BytecodeGenerator::LabelInfo::LabelInfo(const
      #      QV4::Moth::BytecodeGenerator::LabelInfo &other)
      self._noteCreation(
          BytecodeGenerator.LabelInfo, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV44Moth17BytecodeGenerator9LabelInfoC1ERKS2_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Moth::BytecodeGenerator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Moth::BytecodeGenerator, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  instructions = Field()
  labels = Field()
  currentExceptionHandler = Field()
  regCount = Field()
  currentReg = Field()
  startLine = Field()
  currentLine = Field()
  currentStatement = Field()
  currentSourceLocation = Field()
  debugMode = Field()
  hasError = Field()
  lastInstrType = Field()
  lastInstr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @instructions.GET
  def _getInstructions(self) -> QList[I]:
    """
    Reads Qt's data member 'QList<QV4::Moth::BytecodeGenerator::I>
    QV4::Moth::BytecodeGenerator::instructions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::Moth::BytecodeGenerator. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<I>
    #      QV4::Moth::BytecodeGenerator::instructions
    address = self.uglySide.call(
        'ritual_get_3QV44Moth17BytecodeGenerator12instructions',
    )
    return QList[QV4.Moth.BytecodeGenerator.I]._cuteInside(address, self)

  @labels.GET
  def _getLabels(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QV4::Moth::BytecodeGenerator::labels'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QV4::Moth::BytecodeGenerator. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<int> QV4::Moth::BytecodeGenerator::labels
    address = self.uglySide.call(
        'ritual_get_3QV44Moth17BytecodeGenerator6labels',
    )
    return QList[int]._cuteInside(address, self)

  @currentExceptionHandler.GET
  def _getCurrentExceptionHandler(self) -> Optional[ExceptionHandler]:
    """
    Reads Qt's data member 'QV4::Moth::BytecodeGenerator::ExceptionHandler *
    QV4::Moth::BytecodeGenerator::currentExceptionHandler'.
    """
    #  reads the data member ExceptionHandler *
    #      QV4::Moth::BytecodeGenerator::currentExceptionHandler
    address = self.uglySide.call(
        'ritual_get_3QV44Moth17BytecodeGenerator23currentExceptionHandler',
    )
    return QV4.Moth.BytecodeGenerator.ExceptionHandler._cuteAt(address)

  @regCount.GET
  def _getRegCount(self) -> int:
    """
    Reads Qt's data member 'int QV4::Moth::BytecodeGenerator::regCount'.
    """
    #  reads the data member int QV4::Moth::BytecodeGenerator::regCount
    return self.uglySide.call(
        'ritual_get_3QV44Moth17BytecodeGenerator8regCount',
    )

  @currentReg.GET
  def _getCurrentReg(self) -> int:
    """
    Reads Qt's data member 'int QV4::Moth::BytecodeGenerator::currentReg'.
    """
    #  reads the data member int QV4::Moth::BytecodeGenerator::currentReg
    return self.uglySide.call(
        'ritual_get_3QV44Moth17BytecodeGenerator10currentReg',
    )

  @startLine.GET
  def _getStartLine(self) -> int:
    """
    Reads Qt's data member 'int QV4::Moth::BytecodeGenerator::startLine'.
    """
    #  reads the data member int QV4::Moth::BytecodeGenerator::startLine
    return self.uglySide.call(
        'ritual_get_3QV44Moth17BytecodeGenerator9startLine',
    )

  @currentLine.GET
  def _getCurrentLine(self) -> int:
    """
    Reads Qt's data member 'int QV4::Moth::BytecodeGenerator::currentLine'.
    """
    #  reads the data member int QV4::Moth::BytecodeGenerator::currentLine
    return self.uglySide.call(
        'ritual_get_3QV44Moth17BytecodeGenerator11currentLine',
    )

  @currentStatement.GET
  def _getCurrentStatement(self) -> int:
    """
    Reads Qt's data member 'int
    QV4::Moth::BytecodeGenerator::currentStatement'.
    """
    #  reads the data member int
    #      QV4::Moth::BytecodeGenerator::currentStatement
    return self.uglySide.call(
        'ritual_get_3QV44Moth17BytecodeGenerator16currentStatement',
    )

  @currentSourceLocation.GET
  def _getCurrentSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QV4::Moth::BytecodeGenerator::currentSourceLocation' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QV4::Moth::BytecodeGenerator. It keeps this object alive while it is
    held.
    """
    #  reads the data member QQmlJS::SourceLocation
    #      QV4::Moth::BytecodeGenerator::currentSourceLocation
    address = self.uglySide.call(
        'ritual_get_3QV44Moth17BytecodeGenerator21currentSourceLocation',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @debugMode.GET
  def _getDebugMode(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Moth::BytecodeGenerator::debugMode'.
    """
    #  reads the data member bool QV4::Moth::BytecodeGenerator::debugMode
    return self.uglySide.call(
        'ritual_get_3QV44Moth17BytecodeGenerator9debugMode',
    )

  @hasError.GET
  def _getHasError(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Moth::BytecodeGenerator::hasError'.
    """
    #  reads the data member bool QV4::Moth::BytecodeGenerator::hasError
    return self.uglySide.call(
        'ritual_get_3QV44Moth17BytecodeGenerator8hasError',
    )

  @lastInstrType.GET
  def _getLastInstrType(self) -> int:
    """
    Reads Qt's data member 'int QV4::Moth::BytecodeGenerator::lastInstrType'.
    """
    #  reads the data member int QV4::Moth::BytecodeGenerator::lastInstrType
    return self.uglySide.call(
        'ritual_get_3QV44Moth17BytecodeGenerator13lastInstrType',
    )

  @lastInstr.GET
  def _getLastInstr(self) -> QV4.Moth.Instr:
    """
    Reads Qt's data member 'QV4::Moth::Instr
    QV4::Moth::BytecodeGenerator::lastInstr' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QV4::Moth::BytecodeGenerator. It keeps this object alive while it is
    held.
    """
    #  reads the data member Moth::Instr
    #      QV4::Moth::BytecodeGenerator::lastInstr
    address = self.uglySide.call(
        'ritual_get_3QV44Moth17BytecodeGenerator9lastInstr',
    )
    return QV4.Moth.Instr._cuteInside(address, self)

  def exceptionHandler(self) -> Optional[ExceptionHandler]:
    """
    Calls Qt's 'ExceptionHandler
    *QV4::Moth::BytecodeGenerator::exceptionHandler() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator.html#exceptionHandler

    Returns
    -------

    Optional[ExceptionHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ExceptionHandler *QV4::Moth::BytecodeGenerator::exceptionHandler()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK3QV44Moth17BytecodeGenerator16exceptionHandlerEv',
    )
    return QV4.Moth.BytecodeGenerator.ExceptionHandler._cuteAt(address)

  def registerCount(self) -> int:
    """
    Calls Qt's 'int QV4::Moth::BytecodeGenerator::registerCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator.html#registerCount
    """
    #  int QV4::Moth::BytecodeGenerator::registerCount() const
    return self.uglySide.call(
        'ritual_ZNK3QV44Moth17BytecodeGenerator13registerCountEv',
    )

  def currentRegister(self) -> int:
    """
    Calls Qt's 'int QV4::Moth::BytecodeGenerator::currentRegister() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator.html#currentRegister
    """
    #  int QV4::Moth::BytecodeGenerator::currentRegister() const
    return self.uglySide.call(
        'ritual_ZNK3QV44Moth17BytecodeGenerator15currentRegisterEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @instructions.SET
  def _setInstructions(self, value: QList[I]) -> None:
    """
    Writes Qt's data member 'QList<QV4::Moth::BytecodeGenerator::I>
    QV4::Moth::BytecodeGenerator::instructions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Moth.BytecodeGenerator.I](value)
    if not isinstance(value, QList[QV4.Moth.BytecodeGenerator.I]):
      raise TypeException(
          'instructions', value, QList[QV4.Moth.BytecodeGenerator.I])
    #  writes the data member QList<I>
    #      QV4::Moth::BytecodeGenerator::instructions
    self.uglySide.call(
        'ritual_set_3QV44Moth17BytecodeGenerator12instructions',
        self._valueOf(value),
    )

  @labels.SET
  def _setLabels(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QV4::Moth::BytecodeGenerator::labels'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('labels', value, QList[int])
    #  writes the data member QList<int> QV4::Moth::BytecodeGenerator::labels
    self.uglySide.call(
        'ritual_set_3QV44Moth17BytecodeGenerator6labels',
        self._valueOf(value),
    )

  @currentExceptionHandler.SET
  def _setCurrentExceptionHandler(self, value: ExceptionHandler) -> None:
    """
    Writes Qt's data member 'QV4::Moth::BytecodeGenerator::ExceptionHandler *
    QV4::Moth::BytecodeGenerator::currentExceptionHandler'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Moth.BytecodeGenerator.ExceptionHandler, NoneType)):
      raise TypeException(
          'currentExceptionHandler', value, QV4.Moth.BytecodeGenerator.ExceptionHandler, NoneType)
    #  writes the data member ExceptionHandler *
    #      QV4::Moth::BytecodeGenerator::currentExceptionHandler
    self.uglySide.call(
        'ritual_set_3QV44Moth17BytecodeGenerator23currentExceptionHandler',
        self._addressOf(value),
    )

  @regCount.SET
  def _setRegCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Moth::BytecodeGenerator::regCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('regCount', value, int)
    #  writes the data member int QV4::Moth::BytecodeGenerator::regCount
    self.uglySide.call(
        'ritual_set_3QV44Moth17BytecodeGenerator8regCount', value,
    )

  @currentReg.SET
  def _setCurrentReg(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Moth::BytecodeGenerator::currentReg'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentReg', value, int)
    #  writes the data member int QV4::Moth::BytecodeGenerator::currentReg
    self.uglySide.call(
        'ritual_set_3QV44Moth17BytecodeGenerator10currentReg', value,
    )

  @startLine.SET
  def _setStartLine(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Moth::BytecodeGenerator::startLine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('startLine', value, int)
    #  writes the data member int QV4::Moth::BytecodeGenerator::startLine
    self.uglySide.call(
        'ritual_set_3QV44Moth17BytecodeGenerator9startLine', value,
    )

  @currentLine.SET
  def _setCurrentLine(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Moth::BytecodeGenerator::currentLine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentLine', value, int)
    #  writes the data member int QV4::Moth::BytecodeGenerator::currentLine
    self.uglySide.call(
        'ritual_set_3QV44Moth17BytecodeGenerator11currentLine', value,
    )

  @currentStatement.SET
  def _setCurrentStatement(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QV4::Moth::BytecodeGenerator::currentStatement'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentStatement', value, int)
    #  writes the data member int
    #      QV4::Moth::BytecodeGenerator::currentStatement
    self.uglySide.call(
        'ritual_set_3QV44Moth17BytecodeGenerator16currentStatement', value,
    )

  @currentSourceLocation.SET
  def _setCurrentSourceLocation(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QV4::Moth::BytecodeGenerator::currentSourceLocation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException(
          'currentSourceLocation', value, QQmlJS.SourceLocation)
    #  writes the data member QQmlJS::SourceLocation
    #      QV4::Moth::BytecodeGenerator::currentSourceLocation
    self.uglySide.call(
        'ritual_set_3QV44Moth17BytecodeGenerator21currentSourceLocation',
        self._valueOf(value),
    )

  @debugMode.SET
  def _setDebugMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Moth::BytecodeGenerator::debugMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('debugMode', value, bool)
    #  writes the data member bool QV4::Moth::BytecodeGenerator::debugMode
    self.uglySide.call(
        'ritual_set_3QV44Moth17BytecodeGenerator9debugMode', value,
    )

  @hasError.SET
  def _setHasError(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Moth::BytecodeGenerator::hasError'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasError', value, bool)
    #  writes the data member bool QV4::Moth::BytecodeGenerator::hasError
    self.uglySide.call(
        'ritual_set_3QV44Moth17BytecodeGenerator8hasError', value,
    )

  @lastInstrType.SET
  def _setLastInstrType(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QV4::Moth::BytecodeGenerator::lastInstrType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastInstrType', value, int)
    #  writes the data member int QV4::Moth::BytecodeGenerator::lastInstrType
    self.uglySide.call(
        'ritual_set_3QV44Moth17BytecodeGenerator13lastInstrType', value,
    )

  @lastInstr.SET
  def _setLastInstr(self, value: QV4.Moth.Instr) -> None:
    """
    Writes Qt's data member 'QV4::Moth::Instr
    QV4::Moth::BytecodeGenerator::lastInstr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.Moth.Instr):
      raise TypeException('lastInstr', value, QV4.Moth.Instr)
    #  writes the data member Moth::Instr
    #      QV4::Moth::BytecodeGenerator::lastInstr
    self.uglySide.call(
        'ritual_set_3QV44Moth17BytecodeGenerator9lastInstr',
        self._valueOf(value),
    )

  @overload(bool)
  def setError(self, b: bool) -> None:
    """
    Calls Qt's 'void QV4::Moth::BytecodeGenerator::setError(bool b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator.html#setError

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QV4::Moth::BytecodeGenerator::setError(bool b)
    self.uglySide.call('ritual_ZN3QV44Moth17BytecodeGenerator8setErrorEb', b)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, bool)
  @overload(int, bool, bool)
  def __init__(
      self,
      line: int,
      debug: bool,
      storeSourceLocation: bool = False,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Moth::BytecodeGenerator::BytecodeGenerator(int line, bool debug,
    bool storeSourceLocation)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator.html#BytecodeGenerator

    Parameters
    ----------

    line : int
      Passed on as it is.

    debug : bool
      Passed on as it is.

    storeSourceLocation : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  QV4::Moth::BytecodeGenerator::BytecodeGenerator(int line, bool debug,
    #      bool storeSourceLocation)
    self._noteCreation(BytecodeGenerator, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Moth17BytecodeGeneratorC1Eibb',
        line, debug, storeSourceLocation,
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

  def label(self) -> Label:
    """
    Calls Qt's 'Label QV4::Moth::BytecodeGenerator::label()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator.html#label

    Returns
    -------

    Label
      A new cute QV4::Moth::BytecodeGenerator::Label around the copy Qt gave
      back. Python owns it.
    """
    #  Label QV4::Moth::BytecodeGenerator::label()
    address = self.uglySide.call(
        'ritual_ZN3QV44Moth17BytecodeGenerator5labelEv',
    )
    return QV4.Moth.BytecodeGenerator.Label._cuteOwning(address)

  def newLabel(self) -> Label:
    """
    Calls Qt's 'Label QV4::Moth::BytecodeGenerator::newLabel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator.html#newLabel

    Returns
    -------

    Label
      A new cute QV4::Moth::BytecodeGenerator::Label around the copy Qt gave
      back. Python owns it.
    """
    #  Label QV4::Moth::BytecodeGenerator::newLabel()
    address = self.uglySide.call(
        'ritual_ZN3QV44Moth17BytecodeGenerator8newLabelEv',
    )
    return QV4.Moth.BytecodeGenerator.Label._cuteOwning(address)

  def newExceptionHandler(self) -> ExceptionHandler:
    """
    Calls Qt's 'ExceptionHandler
    QV4::Moth::BytecodeGenerator::newExceptionHandler()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator.html

    Returns
    -------

    ExceptionHandler
      A new cute QV4::Moth::BytecodeGenerator::ExceptionHandler around the
      copy Qt gave back. Python owns it.
    """
    #  ExceptionHandler QV4::Moth::BytecodeGenerator::newExceptionHandler()
    address = self.uglySide.call(
        'ritual_ZN3QV44Moth17BytecodeGenerator19newExceptionHandlerEv',
    )
    return QV4.Moth.BytecodeGenerator.ExceptionHandler._cuteOwning(address)

  def clearLastInstruction(self) -> None:
    """
    Calls Qt's 'void QV4::Moth::BytecodeGenerator::clearLastInstruction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator.html
    """
    #  void QV4::Moth::BytecodeGenerator::clearLastInstruction()
    self.uglySide.call(
        'ritual_ZN3QV44Moth17BytecodeGenerator20clearLastInstructionEv',
    )

  @overload(Label)
  def addLoopStart(self, start: Label) -> None:
    """
    Calls Qt's 'void QV4::Moth::BytecodeGenerator::addLoopStart(const Label
    &start)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-moth-bytecodegenerator.html#addLoopStart

    Parameters
    ----------

    start : Label
      Passed on as a value: Qt reads the C++
      QV4::Moth::BytecodeGenerator::Label, which stays Python's own.
    """
    #  void QV4::Moth::BytecodeGenerator::addLoopStart(const Label &start)
    self.uglySide.call(
        'ritual_ZN3QV44Moth17BytecodeGenerator12addLoopStartERKNS1_5LabelE',
        self._valueOf(start),
    )

  @staticmethod
  def addCJumpInstruction(*__, **_) -> Never:
    """
    Qt's 'void QV4::Moth::BytecodeGenerator::addCJumpInstruction(bool
    jumpOnFalse, const Label *trueLabel, const Label *falseLabel)': leans on
    'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.addCJumpInstruction' has no cute "
        "function yet. Qt's 'void "
        "QV4::Moth::BytecodeGenerator::addCJumpInstruction(bool "
        "jumpOnFalse, const Label *trueLabel, const Label *falseLabel)': "
        "leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def addInstruction(*__, **_) -> Never:
    """
    Qt's 'QV4::Moth::BytecodeGenerator::addInstruction': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.addInstruction' has no cute function "
        "yet. Qt's 'QV4::Moth::BytecodeGenerator::addInstruction': a "
        "template: a pattern and no single function.")

  @staticmethod
  def addJumpInstruction(*__, **_) -> Never:
    """
    Qt's 'QV4::Moth::BytecodeGenerator::addJumpInstruction': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.addJumpInstruction' has no cute "
        "function yet. Qt's "
        "'QV4::Moth::BytecodeGenerator::addJumpInstruction': a template: a "
        "pattern and no single function.")

  @staticmethod
  def checkException(*__, **_) -> Never:
    """
    Qt's 'void QV4::Moth::BytecodeGenerator::checkException()': leans on
    'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.checkException' has no cute function "
        "yet. Qt's 'void QV4::Moth::BytecodeGenerator::checkException()': "
        "leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def finalize(*__, **_) -> Never:
    """
    Qt's 'void QV4::Moth::BytecodeGenerator::finalize(Compiler::Context
    *context)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.finalize' has no cute function yet. "
        "Qt's 'void "
        "QV4::Moth::BytecodeGenerator::finalize(Compiler::Context "
        "*context)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def incrementStatement(*__, **_) -> Never:
    """
    Qt's 'void QV4::Moth::BytecodeGenerator::incrementStatement()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.incrementStatement' has no cute "
        "function yet. Qt's 'void "
        "QV4::Moth::BytecodeGenerator::incrementStatement()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def jump(*__, **_) -> Never:
    """
    Qt's 'Jump QV4::Moth::BytecodeGenerator::jump()': leans on
    'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.jump' has no cute function yet. Qt's "
        "'Jump QV4::Moth::BytecodeGenerator::jump()': leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def jumpFalse(*__, **_) -> Never:
    """
    Qt's 'Jump QV4::Moth::BytecodeGenerator::jumpFalse()': leans on
    'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.jumpFalse' has no cute function yet. "
        "Qt's 'Jump QV4::Moth::BytecodeGenerator::jumpFalse()': leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def jumpNoException(*__, **_) -> Never:
    """
    Qt's 'Jump QV4::Moth::BytecodeGenerator::jumpNoException()': leans on
    'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.jumpNoException' has no cute function "
        "yet. Qt's 'Jump QV4::Moth::BytecodeGenerator::jumpNoException()': "
        "leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def jumpNotUndefined(*__, **_) -> Never:
    """
    Qt's 'Jump QV4::Moth::BytecodeGenerator::jumpNotUndefined()': leans on
    'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.jumpNotUndefined' has no cute function "
        "yet. Qt's 'Jump QV4::Moth::BytecodeGenerator::jumpNotUndefined()': "
        "leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def jumpOptionalLookup(*__, **_) -> Never:
    """
    Qt's 'Jump QV4::Moth::BytecodeGenerator::jumpOptionalLookup(int index)':
    leans on
    'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.jumpOptionalLookup' has no cute "
        "function yet. Qt's 'Jump "
        "QV4::Moth::BytecodeGenerator::jumpOptionalLookup(int index)': "
        "leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def jumpOptionalProperty(*__, **_) -> Never:
    """
    Qt's 'Jump QV4::Moth::BytecodeGenerator::jumpOptionalProperty(int name)':
    leans on
    'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.jumpOptionalProperty' has no cute "
        "function yet. Qt's 'Jump "
        "QV4::Moth::BytecodeGenerator::jumpOptionalProperty(int name)': "
        "leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def jumpStrictEqual(*__, **_) -> Never:
    """
    Qt's 'void QV4::Moth::BytecodeGenerator::jumpStrictEqual(const StackSlot
    &lhs, const Label &target)': leans on
    'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.jumpStrictEqual' has no cute function "
        "yet. Qt's 'void "
        "QV4::Moth::BytecodeGenerator::jumpStrictEqual(const StackSlot "
        "&lhs, const Label &target)': leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def jumpStrictNotEqual(*__, **_) -> Never:
    """
    Qt's 'void QV4::Moth::BytecodeGenerator::jumpStrictNotEqual(const
    StackSlot &lhs, const Label &target)': leans on
    'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.jumpStrictNotEqual' has no cute "
        "function yet. Qt's 'void "
        "QV4::Moth::BytecodeGenerator::jumpStrictNotEqual(const StackSlot "
        "&lhs, const Label &target)': leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def jumpTrue(*__, **_) -> Never:
    """
    Qt's 'Jump QV4::Moth::BytecodeGenerator::jumpTrue()': leans on
    'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.jumpTrue' has no cute function yet. "
        "Qt's 'Jump QV4::Moth::BytecodeGenerator::jumpTrue()': leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def newRegister(*__, **_) -> Never:
    """
    Qt's 'int QV4::Moth::BytecodeGenerator::newRegister()': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.newRegister' has no cute function yet. "
        "Qt's 'int QV4::Moth::BytecodeGenerator::newRegister()': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def newRegisterArray(*__, **_) -> Never:
    """
    Qt's 'int QV4::Moth::BytecodeGenerator::newRegisterArray(int n)': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.newRegisterArray' has no cute function "
        "yet. Qt's 'int QV4::Moth::BytecodeGenerator::newRegisterArray(int "
        "n)': cannot be called and cannot be called through the meta-object "
        "and cannot be copied: no header file has its code, Qt's source "
        "does not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def setLocation(*__, **_) -> Never:
    """
    Qt's 'void QV4::Moth::BytecodeGenerator::setLocation(const
    QQmlJS::SourceLocation &loc)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.setLocation' has no cute function yet. "
        "Qt's 'void QV4::Moth::BytecodeGenerator::setLocation(const "
        "QQmlJS::SourceLocation &loc)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def setUnwindHandler(*__, **_) -> Never:
    """
    Qt's 'void
    QV4::Moth::BytecodeGenerator::setUnwindHandler(ExceptionHandler
    *handler)': leans on
    'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.setUnwindHandler' has no cute function "
        "yet. Qt's 'void "
        "QV4::Moth::BytecodeGenerator::setUnwindHandler(ExceptionHandler "
        "*handler)': leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def unwindToLabel(*__, **_) -> Never:
    """
    Qt's 'void QV4::Moth::BytecodeGenerator::unwindToLabel(int level, const
    Label &target)': leans on
    'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Moth.BytecodeGenerator.unwindToLabel' has no cute function "
        "yet. Qt's 'void QV4::Moth::BytecodeGenerator::unwindToLabel(int "
        "level, const Label &target)': leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
