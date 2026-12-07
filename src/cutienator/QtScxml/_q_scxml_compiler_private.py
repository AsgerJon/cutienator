"""
QScxmlCompilerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QScxmlCompilerPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet, QStringList
from . import DocumentModel, QScxmlCompiler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QByteArray, QString, QXmlStreamAttributes
  from ..QtCore import QXmlStreamReader
  from . import QScxmlError, QScxmlStateMachine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QScxmlStateMachine = WAIT['QScxmlStateMachine']
  QString = WAIT['QString']
  QXmlStreamAttributes = WAIT['QXmlStreamAttributes']
  QXmlStreamReader = WAIT['QXmlStreamReader']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScxmlCompilerPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScxmlCompilerPrivate: a plain Python object standing
  in front of one C++ QScxmlCompilerPrivate.

  What exists
  -----------

  Every function of Qt's QScxmlCompilerPrivate that has a ritual and that
  Python can call so far, 79 names in all: 'get', 'verifyDocument',
  'scxmlDocument', 'fileName', 'setFileName', 'loader', 'setLoader',
  'readDocument', 'parseSubDocument', 'parseSubElement', 'load', 'errors',
  'addError', 'instantiateStateMachine', 'instantiateDataModel',
  'currentParent', 'xmlLocation', 'maybeId', 'lastIf', 'checkAttributes',
  'preReadElementScxml', 'preReadElementState', 'preReadElementParallel',
  'preReadElementInitial', 'preReadElementTransition', 'preReadElementFinal',
  'preReadElementHistory', 'preReadElementOnEntry', 'preReadElementOnExit',
  'preReadElementRaise', 'preReadElementIf', 'preReadElementElseIf',
  'preReadElementElse', 'preReadElementForeach', 'preReadElementLog',
  'preReadElementDataModel', 'preReadElementData', 'preReadElementAssign',
  'preReadElementDoneData', 'preReadElementContent', 'preReadElementParam',
  'preReadElementScript', 'preReadElementSend', 'preReadElementCancel',
  'preReadElementInvoke', 'preReadElementFinalize', 'postReadElementScxml',
  'postReadElementState', 'postReadElementParallel',
  'postReadElementInitial', 'postReadElementTransition',
  'postReadElementFinal', 'postReadElementHistory', 'postReadElementOnEntry',
  'postReadElementOnExit', 'postReadElementRaise', 'postReadElementIf',
  'postReadElementElseIf', 'postReadElementElse', 'postReadElementForeach',
  'postReadElementLog', 'postReadElementDataModel', 'postReadElementData',
  'postReadElementAssign', 'postReadElementDoneData',
  'postReadElementContent', 'postReadElementParam', 'postReadElementScript',
  'postReadElementSend', 'postReadElementCancel', 'postReadElementInvoke',
  'postReadElementFinalize', 'readElement', 'resetDocument',
  'currentStateUp', 'flushInstruction', 'current', 'previous', 'hasPrevious'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QScxmlCompilerPrivate that Python can read are attributes, 8 in all:
  'm_fileName', 'm_allIds', 'm_currentState', 'm_defaultLoader', 'm_loader',
  'm_reader', 'm_stack', 'm_errors'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool QScxmlCompilerPrivate::checkAttributes(const
    QXmlStreamAttributes &attributes,
    QScxmlCompilerPrivate::ParserState::Kind kind)': names the enum
    'QScxmlCompilerPrivate::ParserState::Kind', whose class cannot be named
    here.

  What to expect
  --------------

  - The C++ QScxmlCompilerPrivate is created at the first use, not by
    'QScxmlCompilerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScxmlCompilerPrivate.
  """

  #  The classes Qt writes inside QScxmlCompilerPrivate, each a class in here
  #  as in C++.

  class DefaultLoader(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QScxmlCompilerPrivate::DefaultLoader: a plain
    Python object standing in front of one C++
    QScxmlCompilerPrivate::DefaultLoader.

    C++ hands a QScxmlCompilerPrivate::DefaultLoader around as a copy, so
    every C++ QScxmlCompilerPrivate::DefaultLoader behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QScxmlCompilerPrivate::DefaultLoader that has a
    ritual and that Python can call so far, 1 name in all: 'load'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QScxmlCompilerPrivate::DefaultLoader::~DefaultLoader()': the
      destructor: Python removes its C++ QScxmlCompilerPrivate::DefaultLoader
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QScxmlCompilerPrivate::DefaultLoader is created at the first
      use, not by 'QScxmlCompilerPrivate::DefaultLoader(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QScxmlCompilerPrivate::DefaultLoader back gives a
      copy the ritual made for Python, in a new cute
      QScxmlCompilerPrivate::DefaultLoader.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QScxmlCompilerPrivate::DefaultLoader'

    #  Qt's '~QScxmlCompilerPrivate::DefaultLoader()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QScxmlCompilerPrivate::DefaultLoader behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN21QScxmlCompilerPrivate13DefaultLoaderD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DefaultLoader:
      """
      Gives a new QScxmlCompilerPrivate::DefaultLoader made by Qt's copy
      constructor: a C++ QScxmlCompilerPrivate::DefaultLoader of its own,
      which Python owns, holding what this one holds.
      """
      return QScxmlCompilerPrivate.DefaultLoader(self)

    def __deepcopy__(self, memo: dict) -> DefaultLoader:
      """As '__copy__': C++ copies a QScxmlCompilerPrivate::DefaultLoader whole."""
      return QScxmlCompilerPrivate.DefaultLoader(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlCompilerPrivate::DefaultLoader::DefaultLoader()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlcompilerprivate-defaultloader.html
      """
      #  QScxmlCompilerPrivate::DefaultLoader::DefaultLoader()
      self._noteCreation(
          QScxmlCompilerPrivate.DefaultLoader, lambda: Rituals.callFrom(
              'QtScxml',
              'ritual_ZN21QScxmlCompilerPrivate13DefaultLoaderC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QScxmlCompilerPrivate.DefaultLoader) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlCompilerPrivate::DefaultLoader::DefaultLoader(const
      QScxmlCompilerPrivate::DefaultLoader &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlcompilerprivate-defaultloader.html

      Parameters
      ----------

      other : QScxmlCompilerPrivate.DefaultLoader
        Passed on as a value: Qt reads the C++
        QScxmlCompilerPrivate::DefaultLoader, which stays Python's own.
      """
      #  QScxmlCompilerPrivate::DefaultLoader::DefaultLoader(const
      #      QScxmlCompilerPrivate::DefaultLoader &other)
      self._noteCreation(
          QScxmlCompilerPrivate.DefaultLoader, lambda: Rituals.callFrom(
              'QtScxml',
              'ritual_ZN21QScxmlCompilerPrivate13DefaultLoaderC1ERKS0_',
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

    @overload(str, str, int)
    @overload(str, str, NoneType)
    def load(
        self,
        name: str,
        baseDir: str,
        errors: Optional[int],
    ) -> QByteArray:
      """
      Calls Qt's 'QByteArray QScxmlCompilerPrivate::DefaultLoader::load(const
      QString &name, const QString &baseDir, QStringList *errors)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlcompilerprivate-defaultloader.html#load

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call.

      baseDir : str
        Passed on as it is: a QString is made of it for the call.

      errors : Optional[int]
        The address of a 'QStringList', which no cute class stands for, as a
        number: an int, passed on as it is. None is passed on as no address.

      Returns
      -------

      QByteArray
        A new cute QByteArray around the copy Qt gave back. Python owns it.
      """
      #  QByteArray QScxmlCompilerPrivate::DefaultLoader::load(const QString
      #      &name, const QString &baseDir, QStringList *errors)
      address = self.uglySide.call(
          'ritual_ZN21QScxmlCompilerPrivate13DefaultLoader4loadERK7QStringS'
          '3_P5QListIS1_E',
          name, baseDir, errors,
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteOwning(address)

  class ParserState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QScxmlCompilerPrivate::ParserState: a plain Python
    object standing in front of one C++ QScxmlCompilerPrivate::ParserState.

    C++ hands a QScxmlCompilerPrivate::ParserState around as a copy, so every
    C++ QScxmlCompilerPrivate::ParserState behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QScxmlCompilerPrivate::ParserState that has a
    ritual and that Python can call so far, 6 names in all: 'collectChars',
    'validChild', 'isExecutableContent', 'nameToParserStateKind',
    'requiredAttributes', 'optionalAttributes'. It can be made from Python,
    in 2 ways; see '__init__'. The data members of Qt's
    QScxmlCompilerPrivate::ParserState that Python can read are attributes, 4
    in all: 'kind', 'chars', 'instruction', 'instructionContainer'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QScxmlCompilerPrivate::ParserState::~ParserState()': the
      destructor: Python removes its C++ QScxmlCompilerPrivate::ParserState
      by it, and has no other use for it.
    - Qt's 'writes the data member DocumentModel::InstructionSequence *
      QScxmlCompilerPrivate::ParserState::instructionContainer': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QScxmlCompilerPrivate::ParserState is created at the first use,
      not by 'QScxmlCompilerPrivate::ParserState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QScxmlCompilerPrivate::ParserState back gives a
      copy the ritual made for Python, in a new cute
      QScxmlCompilerPrivate::ParserState.
    - Qt's QScxmlCompilerPrivate::ParserState has static functions beside
      functions of the object at 'validChild'. Through an object, as in C++,
      a call only a static function takes is handed to it, through the class.
    """

    #  The enums Qt writes inside QScxmlCompilerPrivate::ParserState, each a
    #  class in here as in C++, and the names Qt has for the combinations of
    #  its flags enums.

    class Kind(CuteNum):
      """
      The enum 'QScxmlCompilerPrivate::ParserState::Kind' of Qt, with the 27
      names Qt gives in it.
      """

      Scxml = Kee[int](0)
      State = Kee[int](1)
      Parallel = Kee[int](2)
      Transition = Kee[int](3)
      Initial = Kee[int](4)
      Final = Kee[int](5)
      OnEntry = Kee[int](6)
      OnExit = Kee[int](7)
      History = Kee[int](8)
      Raise = Kee[int](9)
      If = Kee[int](10)
      ElseIf = Kee[int](11)
      Else = Kee[int](12)
      Foreach = Kee[int](13)
      Log = Kee[int](14)
      DataModel = Kee[int](15)
      Data = Kee[int](16)
      Assign = Kee[int](17)
      DoneData = Kee[int](18)
      Content = Kee[int](19)
      Param = Kee[int](20)
      Script = Kee[int](21)
      Send = Kee[int](22)
      Cancel = Kee[int](23)
      Invoke = Kee[int](24)
      Finalize = Kee[int](25)
      NULL = Kee[int](26)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(Kind)
    def isExecutableContent(kind: Kind) -> bool:
      """
      Calls Qt's 'bool
      QScxmlCompilerPrivate::ParserState::isExecutableContent(ParserState::
      Kind kind)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlcompilerprivate-parserstate.html

      Parameters
      ----------

      kind : Kind
        Passed on as its number.
      """
      #  bool QScxmlCompilerPrivate::ParserState::isExecutableContent(
      #      ParserState::Kind kind)
      return Rituals.callFrom(
          'QtScxml',
          'ritual_ZN21QScxmlCompilerPrivate11ParserState19isExecutableConte'
          'ntENS0_4KindE',
          kind.value,
      )

    @staticmethod
    @overload(str)
    def nameToParserStateKind(name: str) -> Kind:
      """
      Calls Qt's 'Kind
      QScxmlCompilerPrivate::ParserState::nameToParserStateKind(QStringView
      name)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlcompilerprivate-parserstate.html

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call.

      Returns
      -------

      Kind
        The member standing for the number Qt gave back. For a number Qt
        gives no name it is the member without a name that 'Kind(number)'
        gives.
      """
      #  Kind QScxmlCompilerPrivate::ParserState::nameToParserStateKind(
      #      QStringView name)
      return QScxmlCompilerPrivate.ParserState.Kind(Rituals.callFrom(
          'QtScxml',
          'ritual_ZN21QScxmlCompilerPrivate11ParserState21nameToParserState'
          'KindE11QStringView',
          name,
      ))

    @staticmethod
    @overload(Kind)
    def requiredAttributes(kind: Kind) -> QStringList:
      """
      Calls Qt's 'QStringList
      QScxmlCompilerPrivate::ParserState::requiredAttributes(Kind kind)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlcompilerprivate-parserstate.html

      Parameters
      ----------

      kind : Kind
        Passed on as its number.

      Returns
      -------

      QStringList
        A new cute list around the copy Qt gave back. Python owns it.
      """
      #  QStringList
      #      QScxmlCompilerPrivate::ParserState::requiredAttributes(Kind
      #      kind)
      address = Rituals.callFrom(
          'QtScxml',
          'ritual_ZN21QScxmlCompilerPrivate11ParserState18requiredAttribute'
          'sENS0_4KindE',
          kind.value,
      )
      return QStringList._cuteOwning(address)

    @staticmethod
    @overload(Kind)
    def optionalAttributes(kind: Kind) -> QStringList:
      """
      Calls Qt's 'QStringList
      QScxmlCompilerPrivate::ParserState::optionalAttributes(Kind kind)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlcompilerprivate-parserstate.html

      Parameters
      ----------

      kind : Kind
        Passed on as its number.

      Returns
      -------

      QStringList
        A new cute list around the copy Qt gave back. Python owns it.
      """
      #  QStringList
      #      QScxmlCompilerPrivate::ParserState::optionalAttributes(Kind
      #      kind)
      address = Rituals.callFrom(
          'QtScxml',
          'ritual_ZN21QScxmlCompilerPrivate11ParserState18optionalAttribute'
          'sENS0_4KindE',
          kind.value,
      )
      return QStringList._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QScxmlCompilerPrivate::ParserState'

    #  What C++ makes a QScxmlCompilerPrivate::ParserState of, unasked, where
    #  a QScxmlCompilerPrivate::ParserState is taken: the one argument of
    #  each constructor Qt does not declare 'explicit'. A call given one of
    #  these where a QScxmlCompilerPrivate::ParserState is taken makes one of
    #  it; see 'CuteSpace'.
    __implicit_from__ = ('QScxmlCompilerPrivate.ParserState.Kind',)

    #  Qt's '~QScxmlCompilerPrivate::ParserState()'. Naming it makes this a
    #  value class: Python owns every C++ QScxmlCompilerPrivate::ParserState
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN21QScxmlCompilerPrivate11ParserStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QScxmlCompilerPrivate::ParserState, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    kind = Field()
    chars = Field()
    instruction = Field()
    instructionContainer = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @kind.GET
    def _getKind(self) -> Kind:
      """
      Reads Qt's data member 'QScxmlCompilerPrivate::ParserState::Kind
      QScxmlCompilerPrivate::ParserState::kind'.
      """
      #  reads the data member Kind QScxmlCompilerPrivate::ParserState::kind
      return QScxmlCompilerPrivate.ParserState.Kind(self.uglySide.call(
          'ritual_get_21QScxmlCompilerPrivate11ParserState4kind',
      ))

    @chars.GET
    def _getChars(self) -> str:
      """
      Reads Qt's data member 'QString
      QScxmlCompilerPrivate::ParserState::chars'.
      """
      #  reads the data member QString
      #      QScxmlCompilerPrivate::ParserState::chars
      return self.uglySide.call(
          'ritual_get_21QScxmlCompilerPrivate11ParserState5chars',
      )

    @instruction.GET
    def _getInstruction(self) -> Optional[DocumentModel.Instruction]:
      """
      Reads Qt's data member 'DocumentModel::Instruction *
      QScxmlCompilerPrivate::ParserState::instruction'.
      """
      #  reads the data member DocumentModel::Instruction *
      #      QScxmlCompilerPrivate::ParserState::instruction
      address = self.uglySide.call(
          'ritual_get_21QScxmlCompilerPrivate11ParserState11instruction',
      )
      return DocumentModel.Instruction._cuteAt(address)

    @instructionContainer.GET
    def _getInstructionContainer(self) -> Optional[int]:
      """
      Reads Qt's data member 'DocumentModel::InstructionSequence *
      QScxmlCompilerPrivate::ParserState::instructionContainer'.
      """
      #  reads the data member DocumentModel::InstructionSequence *
      #      QScxmlCompilerPrivate::ParserState::instructionContainer
      return self.uglySide.call(
          'ritual_get_21QScxmlCompilerPrivate11ParserState20instructionCont'
          'ainer',
      )

    @overload(Kind)
    def validChild(self, child: Kind) -> bool:
      """
      Calls Qt's 'bool
      QScxmlCompilerPrivate::ParserState::validChild(ParserState::Kind child)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlcompilerprivate-parserstate.html

      Parameters
      ----------

      child : Kind
        Passed on as its number.
      """
      #  bool
      #      QScxmlCompilerPrivate::ParserState::validChild(ParserState::Kind
      #      child) const
      return self.uglySide.call(
          'ritual_ZNK21QScxmlCompilerPrivate11ParserState10validChildENS0_4'
          'KindE',
          child.value,
      )

    @staticmethod
    @overload(Kind, Kind)
    def validChild(parent: Kind, child: Kind) -> bool:
      """
      Calls Qt's 'bool
      QScxmlCompilerPrivate::ParserState::validChild(ParserState::Kind
      parent, ParserState::Kind child)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlcompilerprivate-parserstate.html

      Parameters
      ----------

      parent : Kind
        Passed on as its number.

      child : Kind
        Passed on as its number.
      """
      #  bool
      #      QScxmlCompilerPrivate::ParserState::validChild(ParserState::Kind
      #      parent, ParserState::Kind child)
      return Rituals.callFrom(
          'QtScxml',
          'ritual_ZN21QScxmlCompilerPrivate11ParserState10validChildENS0_4K'
          'indES1_',
          parent.value, child.value,
      )

    @overload(Kind, Kind)
    def validChild(self, *args: object, **kwargs: object) -> bool:
      """
      Qt lets a static function be called through an object as well as
      through the class. This is the same call as
      'QScxmlCompilerPrivate.ParserState.validChild(...)', which calls Qt's
      'static bool
      QScxmlCompilerPrivate::ParserState::validChild(ParserState::Kind
      parent, ParserState::Kind child)'.
      """
      return QScxmlCompilerPrivate.ParserState.validChild(*args, **kwargs)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @kind.SET
    def _setKind(self, value: Kind) -> None:
      """
      Writes Qt's data member 'QScxmlCompilerPrivate::ParserState::Kind
      QScxmlCompilerPrivate::ParserState::kind'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QScxmlCompilerPrivate.ParserState.Kind):
        raise TypeException(
            'kind', value, QScxmlCompilerPrivate.ParserState.Kind)
      #  writes the data member Kind QScxmlCompilerPrivate::ParserState::kind
      self.uglySide.call(
          'ritual_set_21QScxmlCompilerPrivate11ParserState4kind',
          value.value,
      )

    @chars.SET
    def _setChars(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QScxmlCompilerPrivate::ParserState::chars'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('chars', value, str)
      #  writes the data member QString
      #      QScxmlCompilerPrivate::ParserState::chars
      self.uglySide.call(
          'ritual_set_21QScxmlCompilerPrivate11ParserState5chars', value,
      )

    @instruction.SET
    def _setInstruction(self, value: DocumentModel.Instruction) -> None:
      """
      Writes Qt's data member 'DocumentModel::Instruction *
      QScxmlCompilerPrivate::ParserState::instruction'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (DocumentModel.Instruction, NoneType)):
        raise TypeException(
            'instruction', value, DocumentModel.Instruction, NoneType)
      #  writes the data member DocumentModel::Instruction *
      #      QScxmlCompilerPrivate::ParserState::instruction
      self.uglySide.call(
          'ritual_set_21QScxmlCompilerPrivate11ParserState11instruction',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ParserState:
      """
      Gives a new QScxmlCompilerPrivate::ParserState made by Qt's copy
      constructor: a C++ QScxmlCompilerPrivate::ParserState of its own, which
      Python owns, holding what this one holds.
      """
      return QScxmlCompilerPrivate.ParserState(self)

    def __deepcopy__(self, memo: dict) -> ParserState:
      """As '__copy__': C++ copies a QScxmlCompilerPrivate::ParserState whole."""
      return QScxmlCompilerPrivate.ParserState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(Kind)
    def __init__(self, someKind: Kind = Kind.NULL) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlCompilerPrivate::ParserState::ParserState(Kind someKind)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlcompilerprivate-parserstate.html

      Parameters
      ----------

      someKind : Kind
        Passed on as its number. May be left out, as in Qt: it is then
        Kind.NULL.
      """
      #  QScxmlCompilerPrivate::ParserState::ParserState(Kind someKind)
      self._noteCreation(
          QScxmlCompilerPrivate.ParserState, lambda: Rituals.callFrom(
              'QtScxml',
              'ritual_ZN21QScxmlCompilerPrivate11ParserStateC1ENS0_4KindE',
              someKind.value,
          ))

    @overload(THIS)
    def __init__(self, other: QScxmlCompilerPrivate.ParserState) -> None:
      """
      Notes what was given, for Qt's
      'QScxmlCompilerPrivate::ParserState::ParserState(const
      QScxmlCompilerPrivate::ParserState &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlcompilerprivate-parserstate.html

      Parameters
      ----------

      other : QScxmlCompilerPrivate.ParserState
        Passed on as a value: Qt reads the C++
        QScxmlCompilerPrivate::ParserState, which stays Python's own.
      """
      #  QScxmlCompilerPrivate::ParserState::ParserState(const
      #      QScxmlCompilerPrivate::ParserState &other)
      self._noteCreation(
          QScxmlCompilerPrivate.ParserState, lambda: Rituals.callFrom(
              'QtScxml',
              'ritual_ZN21QScxmlCompilerPrivate11ParserStateC1ERKS0_',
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

    def collectChars(self) -> bool:
      """
      Calls Qt's 'bool QScxmlCompilerPrivate::ParserState::collectChars()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qscxmlcompilerprivate-parserstate.html
      """
      #  bool QScxmlCompilerPrivate::ParserState::collectChars()
      return self.uglySide.call(
          'ritual_ZN21QScxmlCompilerPrivate11ParserState12collectCharsEv',
      )

  #  Qt's 'QList<QScxmlCompilerPrivate::ParserState>': the list of
  #  QScxmlCompilerPrivate::ParserState, which 'QList[ParserState]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  QScxmlCompilerPrivate::ParserState.
  QList.createSpecialization(
      ParserState, 'value',
      make='ritual_list_make_QScxmlCompilerPrivate__ParserState',
      add='ritual_list_add_QScxmlCompilerPrivate__ParserState',
      size='ritual_list_size_QScxmlCompilerPrivate__ParserState',
      at='ritual_list_at_QScxmlCompilerPrivate__ParserState',
      drop='ritual_list_drop_QScxmlCompilerPrivate__ParserState',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QScxmlCompiler)
  @overload(NoneType)
  def get(
      compiler: Optional[QScxmlCompiler],
  ) -> Optional[QScxmlCompilerPrivate]:
    """
    Calls Qt's 'QScxmlCompilerPrivate
    *QScxmlCompilerPrivate::get(QScxmlCompiler *compiler)'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#get

    Parameters
    ----------

    compiler : Optional[QScxmlCompiler]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QScxmlCompilerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlCompilerPrivate *QScxmlCompilerPrivate::get(QScxmlCompiler
    #      *compiler)
    address = Rituals.callFrom(
        'QtScxml', 'ritual_ZN21QScxmlCompilerPrivate3getEP14QScxmlCompiler',
        CuteMixin._addressOf(compiler),
    )
    return QScxmlCompilerPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlCompilerPrivate'

  #  What C++ makes a QScxmlCompilerPrivate of, unasked, where a
  #  QScxmlCompilerPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QScxmlCompilerPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QXmlStreamReader',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScxmlCompilerPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_fileName = Field()
  m_allIds = Field()
  m_currentState = Field()
  m_defaultLoader = Field()
  m_loader = Field()
  m_reader = Field()
  m_stack = Field()
  m_errors = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fileName.GET
  def _getM_fileName(self) -> str:
    """
    Reads Qt's data member 'QString QScxmlCompilerPrivate::m_fileName'.
    """
    #  reads the data member QString QScxmlCompilerPrivate::m_fileName
    return self.uglySide.call(
        'ritual_get_21QScxmlCompilerPrivate10m_fileName',
    )

  @m_allIds.GET
  def _getM_allIds(self) -> QSet[str]:
    """
    Reads Qt's data member 'QSet<QString> QScxmlCompilerPrivate::m_allIds' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QScxmlCompilerPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSet<QString> QScxmlCompilerPrivate::m_allIds
    address = self.uglySide.call(
        'ritual_get_21QScxmlCompilerPrivate8m_allIds',
    )
    return QSet[str]._cuteInside(address, self)

  @m_currentState.GET
  def _getM_currentState(self) -> Optional[DocumentModel.StateContainer]:
    """
    Reads Qt's data member 'DocumentModel::StateContainer *
    QScxmlCompilerPrivate::m_currentState'.
    """
    #  reads the data member DocumentModel::StateContainer *
    #      QScxmlCompilerPrivate::m_currentState
    address = self.uglySide.call(
        'ritual_get_21QScxmlCompilerPrivate14m_currentState',
    )
    return DocumentModel.StateContainer._cuteAt(address)

  @m_defaultLoader.GET
  def _getM_defaultLoader(self) -> DefaultLoader:
    """
    Reads Qt's data member 'QScxmlCompilerPrivate::DefaultLoader
    QScxmlCompilerPrivate::m_defaultLoader' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QScxmlCompilerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member DefaultLoader
    #      QScxmlCompilerPrivate::m_defaultLoader
    address = self.uglySide.call(
        'ritual_get_21QScxmlCompilerPrivate15m_defaultLoader',
    )
    return QScxmlCompilerPrivate.DefaultLoader._cuteInside(address, self)

  @m_loader.GET
  def _getM_loader(self) -> Optional[QScxmlCompiler.Loader]:
    """
    Reads Qt's data member 'QScxmlCompiler::Loader *
    QScxmlCompilerPrivate::m_loader'.
    """
    #  reads the data member QScxmlCompiler::Loader *
    #      QScxmlCompilerPrivate::m_loader
    address = self.uglySide.call(
        'ritual_get_21QScxmlCompilerPrivate8m_loader',
    )
    return QScxmlCompiler.Loader._cuteAt(address)

  @m_reader.GET
  def _getM_reader(self) -> Optional[QXmlStreamReader]:
    """
    Reads Qt's data member 'QXmlStreamReader *
    QScxmlCompilerPrivate::m_reader'.
    """
    #  reads the data member QXmlStreamReader *
    #      QScxmlCompilerPrivate::m_reader
    address = self.uglySide.call(
        'ritual_get_21QScxmlCompilerPrivate8m_reader',
    )
    from ..QtCore import QXmlStreamReader
    return QXmlStreamReader._cuteAt(address)

  @m_stack.GET
  def _getM_stack(self) -> QList[ParserState]:
    """
    Reads Qt's data member 'QList<QScxmlCompilerPrivate::ParserState>
    QScxmlCompilerPrivate::m_stack' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QScxmlCompilerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ParserState>
    #      QScxmlCompilerPrivate::m_stack
    address = self.uglySide.call(
        'ritual_get_21QScxmlCompilerPrivate7m_stack',
    )
    return QList[QScxmlCompilerPrivate.ParserState]._cuteInside(address, self)

  @m_errors.GET
  def _getM_errors(self) -> QList[QScxmlError]:
    """
    Reads Qt's data member 'QList<QScxmlError>
    QScxmlCompilerPrivate::m_errors' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QScxmlCompilerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QScxmlError>
    #      QScxmlCompilerPrivate::m_errors
    address = self.uglySide.call(
        'ritual_get_21QScxmlCompilerPrivate8m_errors',
    )
    from . import QScxmlError
    return QList[QScxmlError]._cuteInside(address, self)

  def scxmlDocument(self) -> Optional[DocumentModel.ScxmlDocument]:
    """
    Calls Qt's 'DocumentModel::ScxmlDocument
    *QScxmlCompilerPrivate::scxmlDocument() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#scxmlDocument

    Returns
    -------

    Optional[DocumentModel.ScxmlDocument]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DocumentModel::ScxmlDocument *QScxmlCompilerPrivate::scxmlDocument()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK21QScxmlCompilerPrivate13scxmlDocumentEv',
    )
    return DocumentModel.ScxmlDocument._cuteAt(address)

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QScxmlCompilerPrivate::fileName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QScxmlCompilerPrivate::fileName() const
    return self.uglySide.call('ritual_ZNK21QScxmlCompilerPrivate8fileNameEv')

  def loader(self) -> Optional[QScxmlCompiler.Loader]:
    """
    Calls Qt's 'QScxmlCompiler::Loader *QScxmlCompilerPrivate::loader()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#loader

    Returns
    -------

    Optional[QScxmlCompiler.Loader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlCompiler::Loader *QScxmlCompilerPrivate::loader() const
    address = self.uglySide.call(
        'ritual_ZNK21QScxmlCompilerPrivate6loaderEv',
    )
    return QScxmlCompiler.Loader._cuteAt(address)

  def errors(self) -> QList[QScxmlError]:
    """
    Calls Qt's 'QList<QScxmlError> QScxmlCompilerPrivate::errors() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#errors

    Returns
    -------

    QList[QScxmlError]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QScxmlError> QScxmlCompilerPrivate::errors() const
    address = self.uglySide.call(
        'ritual_ZNK21QScxmlCompilerPrivate6errorsEv',
    )
    from . import QScxmlError
    return QList[QScxmlError]._cuteOwning(address)

  def instantiateStateMachine(self) -> Optional[QScxmlStateMachine]:
    """
    Calls Qt's 'QScxmlStateMachine
    *QScxmlCompilerPrivate::instantiateStateMachine() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#instantiateStateMachine

    Returns
    -------

    Optional[QScxmlStateMachine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScxmlStateMachine *QScxmlCompilerPrivate::instantiateStateMachine()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK21QScxmlCompilerPrivate23instantiateStateMachineEv',
    )
    from . import QScxmlStateMachine
    return QScxmlStateMachine._cuteAt(address)

  def currentParent(self) -> Optional[DocumentModel.AbstractState]:
    """
    Calls Qt's 'DocumentModel::AbstractState
    *QScxmlCompilerPrivate::currentParent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#currentParent

    Returns
    -------

    Optional[DocumentModel.AbstractState]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DocumentModel::AbstractState *QScxmlCompilerPrivate::currentParent()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK21QScxmlCompilerPrivate13currentParentEv',
    )
    return DocumentModel.AbstractState._cuteAt(address)

  def xmlLocation(self) -> DocumentModel.XmlLocation:
    """
    Calls Qt's 'DocumentModel::XmlLocation
    QScxmlCompilerPrivate::xmlLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#xmlLocation

    Returns
    -------

    DocumentModel.XmlLocation
      A new cute DocumentModel::XmlLocation around the copy Qt gave back.
      Python owns it.
    """
    #  DocumentModel::XmlLocation QScxmlCompilerPrivate::xmlLocation() const
    address = self.uglySide.call(
        'ritual_ZNK21QScxmlCompilerPrivate11xmlLocationEv',
    )
    return DocumentModel.XmlLocation._cuteOwning(address)

  def hasPrevious(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::hasPrevious() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#hasPrevious
    """
    #  bool QScxmlCompilerPrivate::hasPrevious() const
    return self.uglySide.call(
        'ritual_ZNK21QScxmlCompilerPrivate11hasPreviousEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fileName.SET
  def _setM_fileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QScxmlCompilerPrivate::m_fileName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_fileName', value, str)
    #  writes the data member QString QScxmlCompilerPrivate::m_fileName
    self.uglySide.call(
        'ritual_set_21QScxmlCompilerPrivate10m_fileName', value,
    )

  @m_allIds.SET
  def _setM_allIds(self, value: QSet[str]) -> None:
    """
    Writes Qt's data member 'QSet<QString> QScxmlCompilerPrivate::m_allIds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[str](value)
    if not isinstance(value, QSet[str]):
      raise TypeException('m_allIds', value, QSet[str])
    #  writes the data member QSet<QString> QScxmlCompilerPrivate::m_allIds
    self.uglySide.call(
        'ritual_set_21QScxmlCompilerPrivate8m_allIds', self._valueOf(value),
    )

  @m_currentState.SET
  def _setM_currentState(self, value: DocumentModel.StateContainer) -> None:
    """
    Writes Qt's data member 'DocumentModel::StateContainer *
    QScxmlCompilerPrivate::m_currentState'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (DocumentModel.StateContainer, NoneType)):
      raise TypeException(
          'm_currentState', value, DocumentModel.StateContainer, NoneType)
    #  writes the data member DocumentModel::StateContainer *
    #      QScxmlCompilerPrivate::m_currentState
    self.uglySide.call(
        'ritual_set_21QScxmlCompilerPrivate14m_currentState',
        self._addressOf(value),
    )

  @m_defaultLoader.SET
  def _setM_defaultLoader(self, value: DefaultLoader) -> None:
    """
    Writes Qt's data member 'QScxmlCompilerPrivate::DefaultLoader
    QScxmlCompilerPrivate::m_defaultLoader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QScxmlCompilerPrivate.DefaultLoader):
      raise TypeException(
          'm_defaultLoader', value, QScxmlCompilerPrivate.DefaultLoader)
    #  writes the data member DefaultLoader
    #      QScxmlCompilerPrivate::m_defaultLoader
    self.uglySide.call(
        'ritual_set_21QScxmlCompilerPrivate15m_defaultLoader',
        self._valueOf(value),
    )

  @m_loader.SET
  def _setM_loader(self, value: QScxmlCompiler.Loader) -> None:
    """
    Writes Qt's data member 'QScxmlCompiler::Loader *
    QScxmlCompilerPrivate::m_loader'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QScxmlCompiler.Loader, NoneType)):
      raise TypeException('m_loader', value, QScxmlCompiler.Loader, NoneType)
    #  writes the data member QScxmlCompiler::Loader *
    #      QScxmlCompilerPrivate::m_loader
    self.uglySide.call(
        'ritual_set_21QScxmlCompilerPrivate8m_loader',
        self._addressOf(value),
    )

  @m_reader.SET
  def _setM_reader(self, value: QXmlStreamReader) -> None:
    """
    Writes Qt's data member 'QXmlStreamReader *
    QScxmlCompilerPrivate::m_reader'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QXmlStreamReader
    if not isinstance(value, (QXmlStreamReader, NoneType)):
      raise TypeException('m_reader', value, QXmlStreamReader, NoneType)
    #  writes the data member QXmlStreamReader *
    #      QScxmlCompilerPrivate::m_reader
    self.uglySide.call(
        'ritual_set_21QScxmlCompilerPrivate8m_reader',
        self._addressOf(value),
    )

  @m_stack.SET
  def _setM_stack(self, value: QList[ParserState]) -> None:
    """
    Writes Qt's data member 'QList<QScxmlCompilerPrivate::ParserState>
    QScxmlCompilerPrivate::m_stack'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QScxmlCompilerPrivate.ParserState](value)
    if not isinstance(value, QList[QScxmlCompilerPrivate.ParserState]):
      raise TypeException(
          'm_stack', value, QList[QScxmlCompilerPrivate.ParserState])
    #  writes the data member QList<ParserState>
    #      QScxmlCompilerPrivate::m_stack
    self.uglySide.call(
        'ritual_set_21QScxmlCompilerPrivate7m_stack', self._valueOf(value),
    )

  @m_errors.SET
  def _setM_errors(self, value: QList[QScxmlError]) -> None:
    """
    Writes Qt's data member 'QList<QScxmlError>
    QScxmlCompilerPrivate::m_errors'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QScxmlError
    if isinstance(value, (list, tuple)):
      value = QList[QScxmlError](value)
    if not isinstance(value, QList[QScxmlError]):
      raise TypeException('m_errors', value, QList[QScxmlError])
    #  writes the data member QList<QScxmlError>
    #      QScxmlCompilerPrivate::m_errors
    self.uglySide.call(
        'ritual_set_21QScxmlCompilerPrivate8m_errors', self._valueOf(value),
    )

  @overload(str)
  def setFileName(self, fileName: str) -> None:
    """
    Calls Qt's 'void QScxmlCompilerPrivate::setFileName(const QString
    &fileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#setFileName

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QScxmlCompilerPrivate::setFileName(const QString &fileName)
    self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate11setFileNameERK7QString', fileName,
    )

  @overload(QScxmlCompiler.Loader)
  @overload(NoneType)
  def setLoader(self, loader: Optional[QScxmlCompiler.Loader]) -> None:
    """
    Calls Qt's 'void QScxmlCompilerPrivate::setLoader(QScxmlCompiler::Loader
    *loader)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#setLoader

    Parameters
    ----------

    loader : Optional[QScxmlCompiler.Loader]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScxmlCompilerPrivate::setLoader(QScxmlCompiler::Loader *loader)
    self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate9setLoaderEPN14QScxmlCompiler6Load'
        'erE',
        self._addressOf(loader),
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

  @overload(QXmlStreamReader)
  @overload(NoneType)
  def __init__(self, reader: Optional[QXmlStreamReader]) -> None:
    """
    Notes what was given, for Qt's
    'QScxmlCompilerPrivate::QScxmlCompilerPrivate(QXmlStreamReader *reader)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#QScxmlCompilerPrivate

    Parameters
    ----------

    reader : Optional[QXmlStreamReader]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QScxmlCompilerPrivate::QScxmlCompilerPrivate(QXmlStreamReader *reader)
    self._noteCreation(QScxmlCompilerPrivate, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN21QScxmlCompilerPrivateC1EP16QXmlStreamReader',
        self._addressOf(reader),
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

  def verifyDocument(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::verifyDocument()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#verifyDocument
    """
    #  bool QScxmlCompilerPrivate::verifyDocument()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate14verifyDocumentEv',
    )

  def readDocument(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::readDocument()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#readDocument
    """
    #  bool QScxmlCompilerPrivate::readDocument()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate12readDocumentEv',
    )

  @overload(WAIT['DocumentModel.Invoke'], QXmlStreamReader, str)
  @overload(WAIT['DocumentModel.Invoke'], NoneType, str)
  @overload(NoneType, QXmlStreamReader, str)
  @overload(NoneType, NoneType, str)
  def parseSubDocument(
      self,
      parentInvoke: Optional[DocumentModel.Invoke],
      reader: Optional[QXmlStreamReader],
      fileName: str,
  ) -> None:
    """
    Calls Qt's 'void
    QScxmlCompilerPrivate::parseSubDocument(DocumentModel::Invoke
    *parentInvoke, QXmlStreamReader *reader, const QString &fileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#parseSubDocument

    Parameters
    ----------

    parentInvoke : Optional[DocumentModel.Invoke]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    reader : Optional[QXmlStreamReader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QScxmlCompilerPrivate::parseSubDocument(DocumentModel::Invoke
    #      *parentInvoke, QXmlStreamReader *reader, const QString &fileName)
    self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate16parseSubDocumentEPN13DocumentMod'
        'el6InvokeEP16QXmlStreamReaderRK7QString',
        self._addressOf(parentInvoke), self._addressOf(reader), fileName,
    )

  @overload(WAIT['DocumentModel.Invoke'], QXmlStreamReader, str)
  @overload(WAIT['DocumentModel.Invoke'], NoneType, str)
  @overload(NoneType, QXmlStreamReader, str)
  @overload(NoneType, NoneType, str)
  def parseSubElement(
      self,
      parentInvoke: Optional[DocumentModel.Invoke],
      reader: Optional[QXmlStreamReader],
      fileName: str,
  ) -> bool:
    """
    Calls Qt's 'bool
    QScxmlCompilerPrivate::parseSubElement(DocumentModel::Invoke
    *parentInvoke, QXmlStreamReader *reader, const QString &fileName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#parseSubElement

    Parameters
    ----------

    parentInvoke : Optional[DocumentModel.Invoke]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    reader : Optional[QXmlStreamReader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QScxmlCompilerPrivate::parseSubElement(DocumentModel::Invoke
    #      *parentInvoke, QXmlStreamReader *reader, const QString &fileName)
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate15parseSubElementEPN13DocumentMode'
        'l6InvokeEP16QXmlStreamReaderRK7QString',
        self._addressOf(parentInvoke), self._addressOf(reader), fileName,
    )

  @overload(str)
  def load(self, name: str) -> Tuple[QByteArray, bool]:
    """
    Calls Qt's 'QByteArray QScxmlCompilerPrivate::load(const QString &name,
    bool *ok)'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#load

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[QByteArray, bool]
      A new cute QByteArray around the copy Qt gave back. Python owns it.
      Then what Qt left in 'ok'.
    """
    #  QByteArray QScxmlCompilerPrivate::load(const QString &name, bool *ok)
    ok = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate4loadERK7QStringPb',
        name, ctypes.addressof(ok),
    )
    from ..QtCore import QByteArray
    given = QByteArray._cuteOwning(address)
    return given, ok.value

  @overload(str)
  def addError(self, msg: str) -> None:
    """
    Calls Qt's 'void QScxmlCompilerPrivate::addError(const QString &msg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#addError

    Parameters
    ----------

    msg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QScxmlCompilerPrivate::addError(const QString &msg)
    self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate8addErrorERK7QString', msg,
    )

  @overload(str, WAIT['DocumentModel.XmlLocation'], str)
  def addError(
      self,
      fileName: str,
      location: DocumentModel.XmlLocation,
      msg: str,
  ) -> None:
    """
    Calls Qt's 'void QScxmlCompilerPrivate::addError(const QString &fileName,
    const DocumentModel::XmlLocation &location, const QString &msg)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#addError

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    location : DocumentModel.XmlLocation
      Passed on as a value: Qt reads the C++ DocumentModel::XmlLocation,
      which stays Python's own.

    msg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QScxmlCompilerPrivate::addError(const QString &fileName, const
    #      DocumentModel::XmlLocation &location, const QString &msg)
    self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate8addErrorERK7QStringRKN13DocumentM'
        'odel11XmlLocationES2_',
        fileName, self._valueOf(location), msg,
    )

  @overload(QScxmlStateMachine)
  @overload(NoneType)
  def instantiateDataModel(
      self,
      stateMachine: Optional[QScxmlStateMachine],
  ) -> None:
    """
    Calls Qt's 'void
    QScxmlCompilerPrivate::instantiateDataModel(QScxmlStateMachine
    *stateMachine) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#instantiateDataModel

    Parameters
    ----------

    stateMachine : Optional[QScxmlStateMachine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScxmlCompilerPrivate::instantiateDataModel(QScxmlStateMachine
    #      *stateMachine) const
    self.uglySide.call(
        'ritual_ZNK21QScxmlCompilerPrivate20instantiateDataModelEP18QScxmlS'
        'tateMachine',
        self._addressOf(stateMachine),
    )

  @overload(QXmlStreamAttributes, QString)
  @overload(QXmlStreamAttributes, NoneType)
  def maybeId(
      self,
      attributes: QXmlStreamAttributes,
      id: Optional[QString],
  ) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::maybeId(const
    QXmlStreamAttributes &attributes, QString *id)'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#maybeId

    Parameters
    ----------

    attributes : QXmlStreamAttributes
      Passed on as a value: Qt reads the C++ QXmlStreamAttributes, which
      stays Python's own.

    id : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QScxmlCompilerPrivate::maybeId(const QXmlStreamAttributes
    #      &attributes, QString *id)
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate7maybeIdERK20QXmlStreamAttributesP'
        '7QString',
        self._valueOf(attributes), self._addressOf(id),
    )

  def lastIf(self) -> Optional[DocumentModel.If]:
    """
    Calls Qt's 'DocumentModel::If *QScxmlCompilerPrivate::lastIf()'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#lastIf

    Returns
    -------

    Optional[DocumentModel.If]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DocumentModel::If *QScxmlCompilerPrivate::lastIf()
    address = self.uglySide.call('ritual_ZN21QScxmlCompilerPrivate6lastIfEv')
    return DocumentModel.If._cuteAt(address)

  @overload(QXmlStreamAttributes, QStringList, QStringList)
  def checkAttributes(
      self,
      attributes: QXmlStreamAttributes,
      requiredNames: QStringList,
      optionalNames: QStringList,
  ) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::checkAttributes(const
    QXmlStreamAttributes &attributes, const QStringList &requiredNames, const
    QStringList &optionalNames)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#checkAttributes

    Parameters
    ----------

    attributes : QXmlStreamAttributes
      Passed on as a value: Qt reads the C++ QXmlStreamAttributes, which
      stays Python's own.

    requiredNames : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    optionalNames : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  bool QScxmlCompilerPrivate::checkAttributes(const QXmlStreamAttributes
    #      &attributes, const QStringList &requiredNames, const QStringList
    #      &optionalNames)
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate15checkAttributesERK20QXmlStreamAt'
        'tributesRK5QListI7QStringES7_',
        self._valueOf(attributes), self._valueOf(requiredNames),
        self._valueOf(optionalNames),
    )

  def preReadElementScxml(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementScxml()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementScxml
    """
    #  bool QScxmlCompilerPrivate::preReadElementScxml()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate19preReadElementScxmlEv',
    )

  def preReadElementState(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementState
    """
    #  bool QScxmlCompilerPrivate::preReadElementState()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate19preReadElementStateEv',
    )

  def preReadElementParallel(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementParallel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementParallel
    """
    #  bool QScxmlCompilerPrivate::preReadElementParallel()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate22preReadElementParallelEv',
    )

  def preReadElementInitial(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementInitial()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementInitial
    """
    #  bool QScxmlCompilerPrivate::preReadElementInitial()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate21preReadElementInitialEv',
    )

  def preReadElementTransition(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementTransition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html
    """
    #  bool QScxmlCompilerPrivate::preReadElementTransition()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate24preReadElementTransitionEv',
    )

  def preReadElementFinal(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementFinal()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementFinal
    """
    #  bool QScxmlCompilerPrivate::preReadElementFinal()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate19preReadElementFinalEv',
    )

  def preReadElementHistory(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementHistory()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementHistory
    """
    #  bool QScxmlCompilerPrivate::preReadElementHistory()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate21preReadElementHistoryEv',
    )

  def preReadElementOnEntry(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementOnEntry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementOnEntry
    """
    #  bool QScxmlCompilerPrivate::preReadElementOnEntry()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate21preReadElementOnEntryEv',
    )

  def preReadElementOnExit(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementOnExit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementOnExit
    """
    #  bool QScxmlCompilerPrivate::preReadElementOnExit()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate20preReadElementOnExitEv',
    )

  def preReadElementRaise(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementRaise()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementRaise
    """
    #  bool QScxmlCompilerPrivate::preReadElementRaise()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate19preReadElementRaiseEv',
    )

  def preReadElementIf(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementIf()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementIf
    """
    #  bool QScxmlCompilerPrivate::preReadElementIf()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate16preReadElementIfEv',
    )

  def preReadElementElseIf(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementElseIf()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementElseIf
    """
    #  bool QScxmlCompilerPrivate::preReadElementElseIf()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate20preReadElementElseIfEv',
    )

  def preReadElementElse(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementElse()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementElse
    """
    #  bool QScxmlCompilerPrivate::preReadElementElse()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate18preReadElementElseEv',
    )

  def preReadElementForeach(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementForeach()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementForeach
    """
    #  bool QScxmlCompilerPrivate::preReadElementForeach()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate21preReadElementForeachEv',
    )

  def preReadElementLog(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementLog()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementLog
    """
    #  bool QScxmlCompilerPrivate::preReadElementLog()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate17preReadElementLogEv',
    )

  def preReadElementDataModel(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementDataModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementDataModel
    """
    #  bool QScxmlCompilerPrivate::preReadElementDataModel()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate23preReadElementDataModelEv',
    )

  def preReadElementData(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementData
    """
    #  bool QScxmlCompilerPrivate::preReadElementData()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate18preReadElementDataEv',
    )

  def preReadElementAssign(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementAssign()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementAssign
    """
    #  bool QScxmlCompilerPrivate::preReadElementAssign()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate20preReadElementAssignEv',
    )

  def preReadElementDoneData(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementDoneData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementDoneData
    """
    #  bool QScxmlCompilerPrivate::preReadElementDoneData()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate22preReadElementDoneDataEv',
    )

  def preReadElementContent(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementContent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementContent
    """
    #  bool QScxmlCompilerPrivate::preReadElementContent()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate21preReadElementContentEv',
    )

  def preReadElementParam(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementParam()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementParam
    """
    #  bool QScxmlCompilerPrivate::preReadElementParam()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate19preReadElementParamEv',
    )

  def preReadElementScript(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementScript()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementScript
    """
    #  bool QScxmlCompilerPrivate::preReadElementScript()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate20preReadElementScriptEv',
    )

  def preReadElementSend(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementSend()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementSend
    """
    #  bool QScxmlCompilerPrivate::preReadElementSend()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate18preReadElementSendEv',
    )

  def preReadElementCancel(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementCancel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementCancel
    """
    #  bool QScxmlCompilerPrivate::preReadElementCancel()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate20preReadElementCancelEv',
    )

  def preReadElementInvoke(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementInvoke()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementInvoke
    """
    #  bool QScxmlCompilerPrivate::preReadElementInvoke()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate20preReadElementInvokeEv',
    )

  def preReadElementFinalize(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::preReadElementFinalize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#preReadElementFinalize
    """
    #  bool QScxmlCompilerPrivate::preReadElementFinalize()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate22preReadElementFinalizeEv',
    )

  def postReadElementScxml(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementScxml()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementScxml
    """
    #  bool QScxmlCompilerPrivate::postReadElementScxml()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate20postReadElementScxmlEv',
    )

  def postReadElementState(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementState
    """
    #  bool QScxmlCompilerPrivate::postReadElementState()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate20postReadElementStateEv',
    )

  def postReadElementParallel(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementParallel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementParallel
    """
    #  bool QScxmlCompilerPrivate::postReadElementParallel()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate23postReadElementParallelEv',
    )

  def postReadElementInitial(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementInitial()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementInitial
    """
    #  bool QScxmlCompilerPrivate::postReadElementInitial()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate22postReadElementInitialEv',
    )

  def postReadElementTransition(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementTransition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html
    """
    #  bool QScxmlCompilerPrivate::postReadElementTransition()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate25postReadElementTransitionEv',
    )

  def postReadElementFinal(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementFinal()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementFinal
    """
    #  bool QScxmlCompilerPrivate::postReadElementFinal()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate20postReadElementFinalEv',
    )

  def postReadElementHistory(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementHistory()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementHistory
    """
    #  bool QScxmlCompilerPrivate::postReadElementHistory()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate22postReadElementHistoryEv',
    )

  def postReadElementOnEntry(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementOnEntry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementOnEntry
    """
    #  bool QScxmlCompilerPrivate::postReadElementOnEntry()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate22postReadElementOnEntryEv',
    )

  def postReadElementOnExit(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementOnExit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementOnExit
    """
    #  bool QScxmlCompilerPrivate::postReadElementOnExit()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate21postReadElementOnExitEv',
    )

  def postReadElementRaise(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementRaise()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementRaise
    """
    #  bool QScxmlCompilerPrivate::postReadElementRaise()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate20postReadElementRaiseEv',
    )

  def postReadElementIf(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementIf()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementIf
    """
    #  bool QScxmlCompilerPrivate::postReadElementIf()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate17postReadElementIfEv',
    )

  def postReadElementElseIf(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementElseIf()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementElseIf
    """
    #  bool QScxmlCompilerPrivate::postReadElementElseIf()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate21postReadElementElseIfEv',
    )

  def postReadElementElse(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementElse()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementElse
    """
    #  bool QScxmlCompilerPrivate::postReadElementElse()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate19postReadElementElseEv',
    )

  def postReadElementForeach(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementForeach()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementForeach
    """
    #  bool QScxmlCompilerPrivate::postReadElementForeach()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate22postReadElementForeachEv',
    )

  def postReadElementLog(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementLog()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementLog
    """
    #  bool QScxmlCompilerPrivate::postReadElementLog()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate18postReadElementLogEv',
    )

  def postReadElementDataModel(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementDataModel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html
    """
    #  bool QScxmlCompilerPrivate::postReadElementDataModel()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate24postReadElementDataModelEv',
    )

  def postReadElementData(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementData
    """
    #  bool QScxmlCompilerPrivate::postReadElementData()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate19postReadElementDataEv',
    )

  def postReadElementAssign(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementAssign()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementAssign
    """
    #  bool QScxmlCompilerPrivate::postReadElementAssign()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate21postReadElementAssignEv',
    )

  def postReadElementDoneData(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementDoneData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementDoneData
    """
    #  bool QScxmlCompilerPrivate::postReadElementDoneData()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate23postReadElementDoneDataEv',
    )

  def postReadElementContent(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementContent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementContent
    """
    #  bool QScxmlCompilerPrivate::postReadElementContent()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate22postReadElementContentEv',
    )

  def postReadElementParam(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementParam()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementParam
    """
    #  bool QScxmlCompilerPrivate::postReadElementParam()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate20postReadElementParamEv',
    )

  def postReadElementScript(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementScript()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementScript
    """
    #  bool QScxmlCompilerPrivate::postReadElementScript()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate21postReadElementScriptEv',
    )

  def postReadElementSend(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementSend()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementSend
    """
    #  bool QScxmlCompilerPrivate::postReadElementSend()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate19postReadElementSendEv',
    )

  def postReadElementCancel(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementCancel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementCancel
    """
    #  bool QScxmlCompilerPrivate::postReadElementCancel()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate21postReadElementCancelEv',
    )

  def postReadElementInvoke(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementInvoke()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementInvoke
    """
    #  bool QScxmlCompilerPrivate::postReadElementInvoke()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate21postReadElementInvokeEv',
    )

  def postReadElementFinalize(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::postReadElementFinalize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#postReadElementFinalize
    """
    #  bool QScxmlCompilerPrivate::postReadElementFinalize()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate23postReadElementFinalizeEv',
    )

  def readElement(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::readElement()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#readElement
    """
    #  bool QScxmlCompilerPrivate::readElement()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate11readElementEv',
    )

  def resetDocument(self) -> None:
    """
    Calls Qt's 'void QScxmlCompilerPrivate::resetDocument()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#resetDocument
    """
    #  void QScxmlCompilerPrivate::resetDocument()
    self.uglySide.call('ritual_ZN21QScxmlCompilerPrivate13resetDocumentEv')

  def currentStateUp(self) -> None:
    """
    Calls Qt's 'void QScxmlCompilerPrivate::currentStateUp()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#currentStateUp
    """
    #  void QScxmlCompilerPrivate::currentStateUp()
    self.uglySide.call('ritual_ZN21QScxmlCompilerPrivate14currentStateUpEv')

  def flushInstruction(self) -> bool:
    """
    Calls Qt's 'bool QScxmlCompilerPrivate::flushInstruction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#flushInstruction
    """
    #  bool QScxmlCompilerPrivate::flushInstruction()
    return self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate16flushInstructionEv',
    )

  def current(self) -> Optional[ParserState]:
    """
    Calls Qt's 'ParserState &QScxmlCompilerPrivate::current()'.

    Qt's own words: https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#current

    Returns
    -------

    Optional[ParserState]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  ParserState &QScxmlCompilerPrivate::current()
    address = self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate7currentEv',
    )
    return QScxmlCompilerPrivate.ParserState._cuteAt(address)

  def previous(self) -> Optional[ParserState]:
    """
    Calls Qt's 'ParserState &QScxmlCompilerPrivate::previous()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlcompilerprivate.html#previous

    Returns
    -------

    Optional[ParserState]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  ParserState &QScxmlCompilerPrivate::previous()
    address = self.uglySide.call(
        'ritual_ZN21QScxmlCompilerPrivate8previousEv',
    )
    return QScxmlCompilerPrivate.ParserState._cuteAt(address)
