"""
QTextStreamPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qtextstream_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QTextStreamPrivate to be private: it declares the class in a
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
from . import QIODeviceBase, QMetaObject, QStringConverter, QTextStream

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QChar, QIODevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextStreamPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextStreamPrivate: a plain Python object standing in
  front of one C++ QTextStreamPrivate.

  What exists
  -----------

  Every function of Qt's QTextStreamPrivate that has a ritual and that Python
  can call so far, 19 names in all: 'q_func', 'reset', 'setupDevice',
  'disconnectFromDevice', 'read', 'scan', 'readPtr', 'consumeLastToken',
  'consume', 'saveConverterState', 'restoreToSavedConverterState', 'getChar',
  'ungetChar', 'getReal', 'writePadding', 'padding', 'fillReadBuffer',
  'resetReadBuffer', 'flushWriteBuffer'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QTextStreamPrivate that
  Python can read are attributes, 20 in all: 'device',
  'aboutToCloseConnection', 'string', 'stringOffset', 'stringOpenMode',
  'encoding', 'writeBuffer', 'readBuffer', 'readBufferOffset',
  'readConverterSavedStateOffset', 'readBufferStartDevicePos', 'params',
  'status', 'locale', 'q_ptr', 'lastTokenSize', 'deleteDevice',
  'autoDetectUnicode', 'hasWrittenData', 'generateBOM'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QTextStream *QTextStreamPrivate::q_func() const': takes in
    Python what 'QTextStream *QTextStreamPrivate::q_func()' takes.
  - Qt's 'QTextStreamPrivate::~QTextStreamPrivate()': the destructor: Python
    never removes a C++ QTextStreamPrivate.

  What has no ritual
  ------------------

  11 of the 33 functions Qt declares: 8 leans on 'void QTextStreamPrivate; 2
  a template; 1 Qt's library has no name for it, and its code in Qt's source
  does not compile apart from its file.

  What to expect
  --------------

  - The C++ QTextStreamPrivate is created at the first use, not by
    'QTextStreamPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTextStreamPrivate.
  - Each name of Qt's QTextStreamPrivate that has no cute function yet,
    'getNumber', 'putChar', 'putNumber', 'putString', 'putStringImpl',
    'write', 'writeImpl', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The enums Qt writes inside QTextStreamPrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class NumberParsingStatus(CuteNum):
    """
    The enum 'QTextStreamPrivate::NumberParsingStatus' of Qt, with the 3
    names Qt gives in it.
    """

    npsOk = Kee[int](0)
    npsMissingDigit = Kee[int](1)
    npsInvalidPrefix = Kee[int](2)

  class PutStringMode(CuteNum, scoped=True):
    """
    The enum 'QTextStreamPrivate::PutStringMode' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    String = Kee[int](0)
    Number = Kee[int](1)

  class TokenDelimiter(CuteNum):
    """
    The enum 'QTextStreamPrivate::TokenDelimiter' of Qt, with the 3 names Qt
    gives in it.
    """

    Space = Kee[int](0)
    NotSpace = Kee[int](1)
    EndOfLine = Kee[int](2)

  #  The classes Qt writes inside QTextStreamPrivate, each a class in here as
  #  in C++.

  class PaddingResult(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTextStreamPrivate::PaddingResult: a plain Python
    object standing in front of one C++ QTextStreamPrivate::PaddingResult.

    C++ hands a QTextStreamPrivate::PaddingResult around as a copy, so every
    C++ QTextStreamPrivate::PaddingResult behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QTextStreamPrivate::PaddingResult yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QTextStreamPrivate::PaddingResult that Python can read are attributes, 2
    in all: 'left', 'right'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTextStreamPrivate::PaddingResult::~PaddingResult()': the
      destructor: Python removes its C++ QTextStreamPrivate::PaddingResult by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QTextStreamPrivate::PaddingResult is created at the first use,
      not by 'QTextStreamPrivate::PaddingResult(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTextStreamPrivate::PaddingResult back gives a copy
      the ritual made for Python, in a new cute
      QTextStreamPrivate::PaddingResult.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextStreamPrivate::PaddingResult'

    #  Qt's '~QTextStreamPrivate::PaddingResult()'. Naming it makes this a
    #  value class: Python owns every C++ QTextStreamPrivate::PaddingResult
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QTextStreamPrivate13PaddingResultD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTextStreamPrivate::PaddingResult, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    left = Field()
    right = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @left.GET
    def _getLeft(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QTextStreamPrivate::PaddingResult::left'.
      """
      #  reads the data member qsizetype
      #      QTextStreamPrivate::PaddingResult::left
      return self.uglySide.call(
          'ritual_get_18QTextStreamPrivate13PaddingResult4left',
      )

    @right.GET
    def _getRight(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QTextStreamPrivate::PaddingResult::right'.
      """
      #  reads the data member qsizetype
      #      QTextStreamPrivate::PaddingResult::right
      return self.uglySide.call(
          'ritual_get_18QTextStreamPrivate13PaddingResult5right',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @left.SET
    def _setLeft(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QTextStreamPrivate::PaddingResult::left'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('left', value, int)
      #  writes the data member qsizetype
      #      QTextStreamPrivate::PaddingResult::left
      self.uglySide.call(
          'ritual_set_18QTextStreamPrivate13PaddingResult4left', value,
      )

    @right.SET
    def _setRight(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QTextStreamPrivate::PaddingResult::right'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('right', value, int)
      #  writes the data member qsizetype
      #      QTextStreamPrivate::PaddingResult::right
      self.uglySide.call(
          'ritual_set_18QTextStreamPrivate13PaddingResult5right', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PaddingResult:
      """
      Gives a new QTextStreamPrivate::PaddingResult made by Qt's copy
      constructor: a C++ QTextStreamPrivate::PaddingResult of its own, which
      Python owns, holding what this one holds.
      """
      return QTextStreamPrivate.PaddingResult(self)

    def __deepcopy__(self, memo: dict) -> PaddingResult:
      """As '__copy__': C++ copies a QTextStreamPrivate::PaddingResult whole."""
      return QTextStreamPrivate.PaddingResult(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QTextStreamPrivate::PaddingResult::PaddingResult()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextstreamprivate-paddingresult.html
      """
      #  QTextStreamPrivate::PaddingResult::PaddingResult()
      self._noteCreation(
          QTextStreamPrivate.PaddingResult, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN18QTextStreamPrivate13PaddingResultC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QTextStreamPrivate.PaddingResult) -> None:
      """
      Notes what was given, for Qt's
      'QTextStreamPrivate::PaddingResult::PaddingResult(const
      QTextStreamPrivate::PaddingResult &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextstreamprivate-paddingresult.html

      Parameters
      ----------

      other : QTextStreamPrivate.PaddingResult
        Passed on as a value: Qt reads the C++
        QTextStreamPrivate::PaddingResult, which stays Python's own.
      """
      #  QTextStreamPrivate::PaddingResult::PaddingResult(const
      #      QTextStreamPrivate::PaddingResult &other)
      self._noteCreation(
          QTextStreamPrivate.PaddingResult, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN18QTextStreamPrivate13PaddingResultC1ERKS0_',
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

  class Params(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTextStreamPrivate::Params: a plain Python object
    standing in front of one C++ QTextStreamPrivate::Params.

    C++ hands a QTextStreamPrivate::Params around as a copy, so every C++
    QTextStreamPrivate::Params behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QTextStreamPrivate::Params that has a ritual and
    that Python can call so far, 1 name in all: 'reset'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QTextStreamPrivate::Params that Python can read are attributes, 7 in all:
    'realNumberPrecision', 'integerBase', 'fieldWidth', 'padChar',
    'fieldAlignment', 'realNumberNotation', 'numberFlags'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTextStreamPrivate::Params::~Params()': the destructor: Python
      removes its C++ QTextStreamPrivate::Params by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QTextStreamPrivate::Params is created at the first use, not by
      'QTextStreamPrivate::Params(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTextStreamPrivate::Params back gives a copy the
      ritual made for Python, in a new cute QTextStreamPrivate::Params.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextStreamPrivate::Params'

    #  Qt's '~QTextStreamPrivate::Params()'. Naming it makes this a value
    #  class: Python owns every C++ QTextStreamPrivate::Params behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QTextStreamPrivate6ParamsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTextStreamPrivate::Params, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    realNumberPrecision = Field()
    integerBase = Field()
    fieldWidth = Field()
    padChar = Field()
    fieldAlignment = Field()
    realNumberNotation = Field()
    numberFlags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @realNumberPrecision.GET
    def _getRealNumberPrecision(self) -> int:
      """
      Reads Qt's data member 'int
      QTextStreamPrivate::Params::realNumberPrecision'.
      """
      #  reads the data member int
      #      QTextStreamPrivate::Params::realNumberPrecision
      return self.uglySide.call(
          'ritual_get_18QTextStreamPrivate6Params19realNumberPrecision',
      )

    @integerBase.GET
    def _getIntegerBase(self) -> int:
      """
      Reads Qt's data member 'int QTextStreamPrivate::Params::integerBase'.
      """
      #  reads the data member int QTextStreamPrivate::Params::integerBase
      return self.uglySide.call(
          'ritual_get_18QTextStreamPrivate6Params11integerBase',
      )

    @fieldWidth.GET
    def _getFieldWidth(self) -> int:
      """
      Reads Qt's data member 'int QTextStreamPrivate::Params::fieldWidth'.
      """
      #  reads the data member int QTextStreamPrivate::Params::fieldWidth
      return self.uglySide.call(
          'ritual_get_18QTextStreamPrivate6Params10fieldWidth',
      )

    @padChar.GET
    def _getPadChar(self) -> QChar:
      """
      Reads Qt's data member 'QChar QTextStreamPrivate::Params::padChar' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QTextStreamPrivate::Params. It keeps this
      object alive while it is held.
      """
      #  reads the data member QChar QTextStreamPrivate::Params::padChar
      address = self.uglySide.call(
          'ritual_get_18QTextStreamPrivate6Params7padChar',
      )
      from . import QChar
      return QChar._cuteInside(address, self)

    @fieldAlignment.GET
    def _getFieldAlignment(self) -> QTextStream.FieldAlignment:
      """
      Reads Qt's data member 'QTextStream::FieldAlignment
      QTextStreamPrivate::Params::fieldAlignment'.
      """
      #  reads the data member QTextStream::FieldAlignment
      #      QTextStreamPrivate::Params::fieldAlignment
      return QTextStream.FieldAlignment(self.uglySide.call(
          'ritual_get_18QTextStreamPrivate6Params14fieldAlignment',
      ))

    @realNumberNotation.GET
    def _getRealNumberNotation(self) -> QTextStream.RealNumberNotation:
      """
      Reads Qt's data member 'QTextStream::RealNumberNotation
      QTextStreamPrivate::Params::realNumberNotation'.
      """
      #  reads the data member QTextStream::RealNumberNotation
      #      QTextStreamPrivate::Params::realNumberNotation
      return QTextStream.RealNumberNotation(self.uglySide.call(
          'ritual_get_18QTextStreamPrivate6Params18realNumberNotation',
      ))

    @numberFlags.GET
    def _getNumberFlags(self) -> QTextStream.NumberFlags:
      """
      Reads Qt's data member 'QTextStream::NumberFlags
      QTextStreamPrivate::Params::numberFlags'.
      """
      #  reads the data member QTextStream::NumberFlags
      #      QTextStreamPrivate::Params::numberFlags
      return QTextStream.NumberFlags(self.uglySide.call(
          'ritual_get_18QTextStreamPrivate6Params11numberFlags',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @realNumberPrecision.SET
    def _setRealNumberPrecision(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QTextStreamPrivate::Params::realNumberPrecision'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('realNumberPrecision', value, int)
      #  writes the data member int
      #      QTextStreamPrivate::Params::realNumberPrecision
      self.uglySide.call(
          'ritual_set_18QTextStreamPrivate6Params19realNumberPrecision',
          value,
      )

    @integerBase.SET
    def _setIntegerBase(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTextStreamPrivate::Params::integerBase'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('integerBase', value, int)
      #  writes the data member int QTextStreamPrivate::Params::integerBase
      self.uglySide.call(
          'ritual_set_18QTextStreamPrivate6Params11integerBase', value,
      )

    @fieldWidth.SET
    def _setFieldWidth(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTextStreamPrivate::Params::fieldWidth'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fieldWidth', value, int)
      #  writes the data member int QTextStreamPrivate::Params::fieldWidth
      self.uglySide.call(
          'ritual_set_18QTextStreamPrivate6Params10fieldWidth', value,
      )

    @padChar.SET
    def _setPadChar(self, value: QChar) -> None:
      """
      Writes Qt's data member 'QChar QTextStreamPrivate::Params::padChar'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QChar
      if not isinstance(value, QChar):
        raise TypeException('padChar', value, QChar)
      #  writes the data member QChar QTextStreamPrivate::Params::padChar
      self.uglySide.call(
          'ritual_set_18QTextStreamPrivate6Params7padChar',
          self._valueOf(value),
      )

    @fieldAlignment.SET
    def _setFieldAlignment(self, value: QTextStream.FieldAlignment) -> None:
      """
      Writes Qt's data member 'QTextStream::FieldAlignment
      QTextStreamPrivate::Params::fieldAlignment'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QTextStream.FieldAlignment):
        raise TypeException(
            'fieldAlignment', value, QTextStream.FieldAlignment)
      #  writes the data member QTextStream::FieldAlignment
      #      QTextStreamPrivate::Params::fieldAlignment
      self.uglySide.call(
          'ritual_set_18QTextStreamPrivate6Params14fieldAlignment',
          value.value,
      )

    @realNumberNotation.SET
    def _setRealNumberNotation(
        self,
        value: QTextStream.RealNumberNotation,
    ) -> None:
      """
      Writes Qt's data member 'QTextStream::RealNumberNotation
      QTextStreamPrivate::Params::realNumberNotation'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QTextStream.RealNumberNotation):
        raise TypeException(
            'realNumberNotation', value, QTextStream.RealNumberNotation)
      #  writes the data member QTextStream::RealNumberNotation
      #      QTextStreamPrivate::Params::realNumberNotation
      self.uglySide.call(
          'ritual_set_18QTextStreamPrivate6Params18realNumberNotation',
          value.value,
      )

    @numberFlags.SET
    def _setNumberFlags(self, value: QTextStream.NumberFlags) -> None:
      """
      Writes Qt's data member 'QTextStream::NumberFlags
      QTextStreamPrivate::Params::numberFlags'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QTextStream.NumberFlags):
        raise TypeException('numberFlags', value, QTextStream.NumberFlags)
      #  writes the data member QTextStream::NumberFlags
      #      QTextStreamPrivate::Params::numberFlags
      self.uglySide.call(
          'ritual_set_18QTextStreamPrivate6Params11numberFlags', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Params:
      """
      Gives a new QTextStreamPrivate::Params made by Qt's copy constructor: a
      C++ QTextStreamPrivate::Params of its own, which Python owns, holding
      what this one holds.
      """
      return QTextStreamPrivate.Params(self)

    def __deepcopy__(self, memo: dict) -> Params:
      """As '__copy__': C++ copies a QTextStreamPrivate::Params whole."""
      return QTextStreamPrivate.Params(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QTextStreamPrivate::Params::Params()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextstreamprivate-params.html#Params
      """
      #  QTextStreamPrivate::Params::Params()
      self._noteCreation(QTextStreamPrivate.Params, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN18QTextStreamPrivate6ParamsC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QTextStreamPrivate.Params) -> None:
      """
      Notes what was given, for Qt's
      'QTextStreamPrivate::Params::Params(const QTextStreamPrivate::Params
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextstreamprivate-params.html#Params

      Parameters
      ----------

      other : QTextStreamPrivate.Params
        Passed on as a value: Qt reads the C++ QTextStreamPrivate::Params,
        which stays Python's own.
      """
      #  QTextStreamPrivate::Params::Params(const QTextStreamPrivate::Params
      #      &other)
      self._noteCreation(QTextStreamPrivate.Params, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN18QTextStreamPrivate6ParamsC1ERKS0_',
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

    def reset(self) -> None:
      """
      Calls Qt's 'void QTextStreamPrivate::Params::reset()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtextstreamprivate-params.html#reset
      """
      #  void QTextStreamPrivate::Params::reset()
      self.uglySide.call('ritual_ZN18QTextStreamPrivate6Params5resetEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextStreamPrivate'

  #  What C++ makes a QTextStreamPrivate of, unasked, where a
  #  QTextStreamPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QTextStreamPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QTextStream',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextStreamPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  device = Field()
  aboutToCloseConnection = Field()
  string = Field()
  stringOffset = Field()
  stringOpenMode = Field()
  encoding = Field()
  writeBuffer = Field()
  readBuffer = Field()
  readBufferOffset = Field()
  readConverterSavedStateOffset = Field()
  readBufferStartDevicePos = Field()
  params = Field()
  status = Field()
  locale = Field()
  q_ptr = Field()
  lastTokenSize = Field()
  deleteDevice = Field()
  autoDetectUnicode = Field()
  hasWrittenData = Field()
  generateBOM = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @device.GET
  def _getDevice(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice * QTextStreamPrivate::device'.
    """
    #  reads the data member QIODevice * QTextStreamPrivate::device
    address = self.uglySide.call('ritual_get_18QTextStreamPrivate6device')
    from . import QIODevice
    return QIODevice._cuteAt(address)

  @aboutToCloseConnection.GET
  def _getAboutToCloseConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QTextStreamPrivate::aboutToCloseConnection' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QTextStreamPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QTextStreamPrivate::aboutToCloseConnection
    address = self.uglySide.call(
        'ritual_get_18QTextStreamPrivate22aboutToCloseConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @string.GET
  def _getString(self) -> Optional[QString]:
    """
    Reads Qt's data member 'QString * QTextStreamPrivate::string'.
    """
    #  reads the data member QString * QTextStreamPrivate::string
    address = self.uglySide.call('ritual_get_18QTextStreamPrivate6string')
    from . import QString
    return QString._cuteAt(address)

  @stringOffset.GET
  def _getStringOffset(self) -> int:
    """
    Reads Qt's data member 'qsizetype QTextStreamPrivate::stringOffset'.
    """
    #  reads the data member qsizetype QTextStreamPrivate::stringOffset
    return self.uglySide.call(
        'ritual_get_18QTextStreamPrivate12stringOffset',
    )

  @stringOpenMode.GET
  def _getStringOpenMode(self) -> QIODeviceBase.OpenMode:
    """
    Reads Qt's data member 'QIODevice::OpenMode
    QTextStreamPrivate::stringOpenMode'.
    """
    #  reads the data member QIODevice::OpenMode
    #      QTextStreamPrivate::stringOpenMode
    return QIODeviceBase.OpenMode(self.uglySide.call(
        'ritual_get_18QTextStreamPrivate14stringOpenMode',
    ))

  @encoding.GET
  def _getEncoding(self) -> QStringConverter.Encoding:
    """
    Reads Qt's data member 'QStringConverter::Encoding
    QTextStreamPrivate::encoding'.
    """
    #  reads the data member QStringConverter::Encoding
    #      QTextStreamPrivate::encoding
    return QStringConverter.Encoding(self.uglySide.call(
        'ritual_get_18QTextStreamPrivate8encoding',
    ))

  @writeBuffer.GET
  def _getWriteBuffer(self) -> str:
    """
    Reads Qt's data member 'QString QTextStreamPrivate::writeBuffer'.
    """
    #  reads the data member QString QTextStreamPrivate::writeBuffer
    return self.uglySide.call('ritual_get_18QTextStreamPrivate11writeBuffer')

  @readBuffer.GET
  def _getReadBuffer(self) -> str:
    """
    Reads Qt's data member 'QString QTextStreamPrivate::readBuffer'.
    """
    #  reads the data member QString QTextStreamPrivate::readBuffer
    return self.uglySide.call('ritual_get_18QTextStreamPrivate10readBuffer')

  @readBufferOffset.GET
  def _getReadBufferOffset(self) -> int:
    """
    Reads Qt's data member 'qsizetype QTextStreamPrivate::readBufferOffset'.
    """
    #  reads the data member qsizetype QTextStreamPrivate::readBufferOffset
    return self.uglySide.call(
        'ritual_get_18QTextStreamPrivate16readBufferOffset',
    )

  @readConverterSavedStateOffset.GET
  def _getReadConverterSavedStateOffset(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QTextStreamPrivate::readConverterSavedStateOffset'.
    """
    #  reads the data member qsizetype
    #      QTextStreamPrivate::readConverterSavedStateOffset
    return self.uglySide.call(
        'ritual_get_18QTextStreamPrivate29readConverterSavedStateOffset',
    )

  @readBufferStartDevicePos.GET
  def _getReadBufferStartDevicePos(self) -> int:
    """
    Reads Qt's data member 'qint64
    QTextStreamPrivate::readBufferStartDevicePos'.
    """
    #  reads the data member qint64
    #      QTextStreamPrivate::readBufferStartDevicePos
    return self.uglySide.call(
        'ritual_get_18QTextStreamPrivate24readBufferStartDevicePos',
    )

  @params.GET
  def _getParams(self) -> Params:
    """
    Reads Qt's data member 'QTextStreamPrivate::Params
    QTextStreamPrivate::params' in place: what it gives stands for the member
    itself, and a change made through it changes this QTextStreamPrivate. It
    keeps this object alive while it is held.
    """
    #  reads the data member Params QTextStreamPrivate::params
    address = self.uglySide.call('ritual_get_18QTextStreamPrivate6params')
    return QTextStreamPrivate.Params._cuteInside(address, self)

  @status.GET
  def _getStatus(self) -> QTextStream.Status:
    """
    Reads Qt's data member 'QTextStream::Status QTextStreamPrivate::status'.
    """
    #  reads the data member QTextStream::Status QTextStreamPrivate::status
    return QTextStream.Status(self.uglySide.call(
        'ritual_get_18QTextStreamPrivate6status',
    ))

  @locale.GET
  def _getLocale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QTextStreamPrivate::locale' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QTextStreamPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QLocale QTextStreamPrivate::locale
    address = self.uglySide.call('ritual_get_18QTextStreamPrivate6locale')
    from . import QLocale
    return QLocale._cuteInside(address, self)

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QTextStream]:
    """
    Reads Qt's data member 'QTextStream * QTextStreamPrivate::q_ptr'.
    """
    #  reads the data member QTextStream * QTextStreamPrivate::q_ptr
    address = self.uglySide.call('ritual_get_18QTextStreamPrivate5q_ptr')
    return QTextStream._cuteAt(address)

  @lastTokenSize.GET
  def _getLastTokenSize(self) -> int:
    """
    Reads Qt's data member 'qsizetype QTextStreamPrivate::lastTokenSize'.
    """
    #  reads the data member qsizetype QTextStreamPrivate::lastTokenSize
    return self.uglySide.call(
        'ritual_get_18QTextStreamPrivate13lastTokenSize',
    )

  @deleteDevice.GET
  def _getDeleteDevice(self) -> bool:
    """
    Reads Qt's data member 'bool QTextStreamPrivate::deleteDevice'.
    """
    #  reads the data member bool QTextStreamPrivate::deleteDevice
    return self.uglySide.call(
        'ritual_get_18QTextStreamPrivate12deleteDevice',
    )

  @autoDetectUnicode.GET
  def _getAutoDetectUnicode(self) -> bool:
    """
    Reads Qt's data member 'bool QTextStreamPrivate::autoDetectUnicode'.
    """
    #  reads the data member bool QTextStreamPrivate::autoDetectUnicode
    return self.uglySide.call(
        'ritual_get_18QTextStreamPrivate17autoDetectUnicode',
    )

  @hasWrittenData.GET
  def _getHasWrittenData(self) -> bool:
    """
    Reads Qt's data member 'bool QTextStreamPrivate::hasWrittenData'.
    """
    #  reads the data member bool QTextStreamPrivate::hasWrittenData
    return self.uglySide.call(
        'ritual_get_18QTextStreamPrivate14hasWrittenData',
    )

  @generateBOM.GET
  def _getGenerateBOM(self) -> bool:
    """
    Reads Qt's data member 'bool QTextStreamPrivate::generateBOM'.
    """
    #  reads the data member bool QTextStreamPrivate::generateBOM
    return self.uglySide.call('ritual_get_18QTextStreamPrivate11generateBOM')

  def readPtr(self) -> Optional[QChar]:
    """
    Calls Qt's 'const QChar *QTextStreamPrivate::readPtr() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstreamprivate.html#readPtr

    Returns
    -------

    Optional[QChar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QChar *QTextStreamPrivate::readPtr() const
    address = self.uglySide.call('ritual_ZNK18QTextStreamPrivate7readPtrEv')
    from . import QChar
    return QChar._cuteAt(address)

  @overload(int)
  def padding(self, len: int) -> PaddingResult:
    """
    Calls Qt's 'PaddingResult QTextStreamPrivate::padding(qsizetype len)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstreamprivate.html#padding

    Parameters
    ----------

    len : int
      Passed on as it is.

    Returns
    -------

    PaddingResult
      A new cute QTextStreamPrivate::PaddingResult around the copy Qt gave
      back. Python owns it.
    """
    #  PaddingResult QTextStreamPrivate::padding(qsizetype len) const
    address = self.uglySide.call(
        'ritual_ZNK18QTextStreamPrivate7paddingEx', len,
    )
    return QTextStreamPrivate.PaddingResult._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @device.SET
  def _setDevice(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice * QTextStreamPrivate::device'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('device', value, QIODevice, NoneType)
    #  writes the data member QIODevice * QTextStreamPrivate::device
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate6device', self._addressOf(value),
    )

  @aboutToCloseConnection.SET
  def _setAboutToCloseConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QTextStreamPrivate::aboutToCloseConnection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'aboutToCloseConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QTextStreamPrivate::aboutToCloseConnection
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate22aboutToCloseConnection',
        self._valueOf(value),
    )

  @string.SET
  def _setString(self, value: QString) -> None:
    """
    Writes Qt's data member 'QString * QTextStreamPrivate::string'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QString
    if not isinstance(value, (QString, NoneType)):
      raise TypeException('string', value, QString, NoneType)
    #  writes the data member QString * QTextStreamPrivate::string
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate6string', self._addressOf(value),
    )

  @stringOffset.SET
  def _setStringOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QTextStreamPrivate::stringOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stringOffset', value, int)
    #  writes the data member qsizetype QTextStreamPrivate::stringOffset
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate12stringOffset', value,
    )

  @stringOpenMode.SET
  def _setStringOpenMode(self, value: QIODeviceBase.OpenMode) -> None:
    """
    Writes Qt's data member 'QIODevice::OpenMode
    QTextStreamPrivate::stringOpenMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QIODeviceBase.OpenMode):
      raise TypeException('stringOpenMode', value, QIODeviceBase.OpenMode)
    #  writes the data member QIODevice::OpenMode
    #      QTextStreamPrivate::stringOpenMode
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate14stringOpenMode', value.value,
    )

  @encoding.SET
  def _setEncoding(self, value: QStringConverter.Encoding) -> None:
    """
    Writes Qt's data member 'QStringConverter::Encoding
    QTextStreamPrivate::encoding'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStringConverter.Encoding):
      raise TypeException('encoding', value, QStringConverter.Encoding)
    #  writes the data member QStringConverter::Encoding
    #      QTextStreamPrivate::encoding
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate8encoding', value.value,
    )

  @writeBuffer.SET
  def _setWriteBuffer(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTextStreamPrivate::writeBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('writeBuffer', value, str)
    #  writes the data member QString QTextStreamPrivate::writeBuffer
    self.uglySide.call('ritual_set_18QTextStreamPrivate11writeBuffer', value)

  @readBuffer.SET
  def _setReadBuffer(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTextStreamPrivate::readBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('readBuffer', value, str)
    #  writes the data member QString QTextStreamPrivate::readBuffer
    self.uglySide.call('ritual_set_18QTextStreamPrivate10readBuffer', value)

  @readBufferOffset.SET
  def _setReadBufferOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QTextStreamPrivate::readBufferOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readBufferOffset', value, int)
    #  writes the data member qsizetype QTextStreamPrivate::readBufferOffset
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate16readBufferOffset', value,
    )

  @readConverterSavedStateOffset.SET
  def _setReadConverterSavedStateOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QTextStreamPrivate::readConverterSavedStateOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readConverterSavedStateOffset', value, int)
    #  writes the data member qsizetype
    #      QTextStreamPrivate::readConverterSavedStateOffset
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate29readConverterSavedStateOffset',
        value,
    )

  @readBufferStartDevicePos.SET
  def _setReadBufferStartDevicePos(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QTextStreamPrivate::readBufferStartDevicePos'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readBufferStartDevicePos', value, int)
    #  writes the data member qint64
    #      QTextStreamPrivate::readBufferStartDevicePos
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate24readBufferStartDevicePos', value,
    )

  @params.SET
  def _setParams(self, value: Params) -> None:
    """
    Writes Qt's data member 'QTextStreamPrivate::Params
    QTextStreamPrivate::params'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTextStreamPrivate.Params):
      raise TypeException('params', value, QTextStreamPrivate.Params)
    #  writes the data member Params QTextStreamPrivate::params
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate6params', self._valueOf(value),
    )

  @status.SET
  def _setStatus(self, value: QTextStream.Status) -> None:
    """
    Writes Qt's data member 'QTextStream::Status QTextStreamPrivate::status'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTextStream.Status):
      raise TypeException('status', value, QTextStream.Status)
    #  writes the data member QTextStream::Status QTextStreamPrivate::status
    self.uglySide.call('ritual_set_18QTextStreamPrivate6status', value.value)

  @locale.SET
  def _setLocale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale QTextStreamPrivate::locale'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QLocale
    if not isinstance(value, QLocale):
      raise TypeException('locale', value, QLocale)
    #  writes the data member QLocale QTextStreamPrivate::locale
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate6locale', self._valueOf(value),
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QTextStream) -> None:
    """
    Writes Qt's data member 'QTextStream * QTextStreamPrivate::q_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QTextStream, NoneType)):
      raise TypeException('q_ptr', value, QTextStream, NoneType)
    #  writes the data member QTextStream * QTextStreamPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate5q_ptr', self._addressOf(value),
    )

  @lastTokenSize.SET
  def _setLastTokenSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QTextStreamPrivate::lastTokenSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastTokenSize', value, int)
    #  writes the data member qsizetype QTextStreamPrivate::lastTokenSize
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate13lastTokenSize', value,
    )

  @deleteDevice.SET
  def _setDeleteDevice(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextStreamPrivate::deleteDevice'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('deleteDevice', value, bool)
    #  writes the data member bool QTextStreamPrivate::deleteDevice
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate12deleteDevice', value,
    )

  @autoDetectUnicode.SET
  def _setAutoDetectUnicode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextStreamPrivate::autoDetectUnicode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoDetectUnicode', value, bool)
    #  writes the data member bool QTextStreamPrivate::autoDetectUnicode
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate17autoDetectUnicode', value,
    )

  @hasWrittenData.SET
  def _setHasWrittenData(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextStreamPrivate::hasWrittenData'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasWrittenData', value, bool)
    #  writes the data member bool QTextStreamPrivate::hasWrittenData
    self.uglySide.call(
        'ritual_set_18QTextStreamPrivate14hasWrittenData', value,
    )

  @generateBOM.SET
  def _setGenerateBOM(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextStreamPrivate::generateBOM'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('generateBOM', value, bool)
    #  writes the data member bool QTextStreamPrivate::generateBOM
    self.uglySide.call('ritual_set_18QTextStreamPrivate11generateBOM', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTextStream)
  @overload(NoneType)
  def __init__(self, q_ptr: Optional[QTextStream]) -> None:
    """
    Notes what was given, for Qt's
    'QTextStreamPrivate::QTextStreamPrivate(QTextStream *q_ptr)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstreamprivate.html#QTextStreamPrivate

    Parameters
    ----------

    q_ptr : Optional[QTextStream]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QTextStreamPrivate::QTextStreamPrivate(QTextStream *q_ptr)
    self._noteCreation(QTextStreamPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QTextStreamPrivateC1EP11QTextStream',
        self._addressOf(q_ptr),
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

  def q_func(self) -> Optional[QTextStream]:
    """
    Calls Qt's 'QTextStream *QTextStreamPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstreamprivate.html#q_func

    Returns
    -------

    Optional[QTextStream]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextStream *QTextStreamPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QTextStreamPrivate6q_funcEv')
    return QTextStream._cuteAt(address)

  def reset(self) -> None:
    """
    Calls Qt's 'void QTextStreamPrivate::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstreamprivate.html#reset
    """
    #  void QTextStreamPrivate::reset()
    self.uglySide.call('ritual_ZN18QTextStreamPrivate5resetEv')

  @overload(QIODevice)
  @overload(NoneType)
  def setupDevice(self, device: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void QTextStreamPrivate::setupDevice(QIODevice *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstreamprivate.html#setupDevice

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextStreamPrivate::setupDevice(QIODevice *device)
    self.uglySide.call(
        'ritual_ZN18QTextStreamPrivate11setupDeviceEP9QIODevice',
        self._addressOf(device),
    )

  def disconnectFromDevice(self) -> None:
    """
    Calls Qt's 'void QTextStreamPrivate::disconnectFromDevice()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstreamprivate.html#disconnectFromDevice
    """
    #  void QTextStreamPrivate::disconnectFromDevice()
    self.uglySide.call(
        'ritual_ZN18QTextStreamPrivate20disconnectFromDeviceEv',
    )

  @overload(int)
  def read(self, maxlen: int) -> str:
    """
    Calls Qt's 'QString QTextStreamPrivate::read(qsizetype maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstreamprivate.html#read

    Parameters
    ----------

    maxlen : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextStreamPrivate::read(qsizetype maxlen)
    return self.uglySide.call('ritual_ZN18QTextStreamPrivate4readEx', maxlen)

  @overload(object, int, TokenDelimiter)
  def scan(
      self,
      ptr: object,
      maxlen: int,
      delimiter: TokenDelimiter,
  ) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QTextStreamPrivate::scan(const QChar **ptr, qsizetype
    *tokenLength, qsizetype maxlen, TokenDelimiter delimiter)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstreamprivate.html#scan

    Parameters
    ----------

    ptr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxlen : int
      Passed on as it is.

    delimiter : TokenDelimiter
      Passed on as its number.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'tokenLength'.
    """
    #  bool QTextStreamPrivate::scan(const QChar **ptr, qsizetype
    #      *tokenLength, qsizetype maxlen, TokenDelimiter delimiter)
    ptr = self._memoryOf(ptr, ctypes.c_void_p, True)
    tokenLength = ctypes.c_longlong()
    given = self.uglySide.call(
        'ritual_ZN18QTextStreamPrivate4scanEPPK5QCharPxxNS_14TokenDelimiter'
        'E',
        ptr[0], ctypes.addressof(tokenLength), maxlen, delimiter.value,
    )
    return given, tokenLength.value

  def consumeLastToken(self) -> None:
    """
    Calls Qt's 'void QTextStreamPrivate::consumeLastToken()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstreamprivate.html#consumeLastToken
    """
    #  void QTextStreamPrivate::consumeLastToken()
    self.uglySide.call('ritual_ZN18QTextStreamPrivate16consumeLastTokenEv')

  @overload(int)
  def consume(self, nchars: int) -> None:
    """
    Calls Qt's 'void QTextStreamPrivate::consume(qsizetype nchars)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstreamprivate.html#consume

    Parameters
    ----------

    nchars : int
      Passed on as it is.
    """
    #  void QTextStreamPrivate::consume(qsizetype nchars)
    self.uglySide.call('ritual_ZN18QTextStreamPrivate7consumeEx', nchars)

  @overload(int)
  def saveConverterState(self, newPos: int) -> None:
    """
    Calls Qt's 'void QTextStreamPrivate::saveConverterState(qint64 newPos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstreamprivate.html#saveConverterState

    Parameters
    ----------

    newPos : int
      Passed on as it is.
    """
    #  void QTextStreamPrivate::saveConverterState(qint64 newPos)
    self.uglySide.call(
        'ritual_ZN18QTextStreamPrivate18saveConverterStateEx', newPos,
    )

  def restoreToSavedConverterState(self) -> None:
    """
    Calls Qt's 'void QTextStreamPrivate::restoreToSavedConverterState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstreamprivate.html
    """
    #  void QTextStreamPrivate::restoreToSavedConverterState()
    self.uglySide.call(
        'ritual_ZN18QTextStreamPrivate28restoreToSavedConverterStateEv',
    )

  @overload(QChar)
  @overload(NoneType)
  def getChar(self, ch: Optional[QChar]) -> bool:
    """
    Calls Qt's 'bool QTextStreamPrivate::getChar(QChar *ch)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstreamprivate.html#getChar

    Parameters
    ----------

    ch : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QTextStreamPrivate::getChar(QChar *ch)
    return self.uglySide.call(
        'ritual_ZN18QTextStreamPrivate7getCharEP5QChar', self._addressOf(ch),
    )

  @overload(QChar)
  def ungetChar(self, ch: QChar) -> None:
    """
    Calls Qt's 'void QTextStreamPrivate::ungetChar(QChar ch)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstreamprivate.html#ungetChar

    Parameters
    ----------

    ch : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  void QTextStreamPrivate::ungetChar(QChar ch)
    self.uglySide.call(
        'ritual_ZN18QTextStreamPrivate9ungetCharE5QChar', self._valueOf(ch),
    )

  def getReal(self) -> Tuple[bool, float]:
    """
    Calls Qt's 'bool QTextStreamPrivate::getReal(double *f)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextstreamprivate.html#getReal

    Returns
    -------

    Tuple[bool, float]
      What Qt gave back. Then what Qt left in 'f'.
    """
    #  bool QTextStreamPrivate::getReal(double *f)
    f = ctypes.c_double()
    given = self.uglySide.call(
        'ritual_ZN18QTextStreamPrivate7getRealEPd', ctypes.addressof(f),
    )
    return given, f.value

  @overload(int)
  def writePadding(self, len: int) -> None:
    """
    Calls Qt's 'void QTextStreamPrivate::writePadding(qsizetype len)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstreamprivate.html#writePadding

    Parameters
    ----------

    len : int
      Passed on as it is.
    """
    #  void QTextStreamPrivate::writePadding(qsizetype len)
    self.uglySide.call('ritual_ZN18QTextStreamPrivate12writePaddingEx', len)

  @overload()
  @overload(int)
  def fillReadBuffer(self, maxBytes: int = -1) -> bool:
    """
    Calls Qt's 'bool QTextStreamPrivate::fillReadBuffer(qint64 maxBytes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstreamprivate.html#fillReadBuffer

    Parameters
    ----------

    maxBytes : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  bool QTextStreamPrivate::fillReadBuffer(qint64 maxBytes)
    return self.uglySide.call(
        'ritual_ZN18QTextStreamPrivate14fillReadBufferEx', maxBytes,
    )

  def resetReadBuffer(self) -> None:
    """
    Calls Qt's 'void QTextStreamPrivate::resetReadBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstreamprivate.html#resetReadBuffer
    """
    #  void QTextStreamPrivate::resetReadBuffer()
    self.uglySide.call('ritual_ZN18QTextStreamPrivate15resetReadBufferEv')

  def flushWriteBuffer(self) -> None:
    """
    Calls Qt's 'void QTextStreamPrivate::flushWriteBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextstreamprivate.html#flushWriteBuffer
    """
    #  void QTextStreamPrivate::flushWriteBuffer()
    self.uglySide.call('ritual_ZN18QTextStreamPrivate16flushWriteBufferEv')

  @staticmethod
  def getNumber(*__, **_) -> Never:
    """
    Qt's 'NumberParsingStatus QTextStreamPrivate::getNumber(qulonglong *l)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier 'isOctalDigit';
    did you mean 'QtMiscUtils::isOctalDigit'?.
    """
    raise NotImplementedError(
        "'QTextStreamPrivate.getNumber' has no cute function yet. Qt's "
        "'NumberParsingStatus QTextStreamPrivate::getNumber(qulonglong "
        "*l)': Qt's library has no name for it, and its code in Qt's source "
        "does not compile apart from its file: use of undeclared identifier "
        "'isOctalDigit'; did you mean 'QtMiscUtils::isOctalDigit'?.")

  @staticmethod
  def putChar(*__, **_) -> Never:
    """
    Qt's 'void QTextStreamPrivate::putChar(QChar ch)': leans on 'void
    QTextStreamPrivate::putStringImpl<QStringView>(QStringView,
    QTextStreamPrivate::PutStringMode)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QTextStreamPrivate.putChar' has no cute function yet. Qt's 'void "
        "QTextStreamPrivate::putChar(QChar ch)': leans on 'void "
        "QTextStreamPrivate::putStringImpl<QStringView>(QStringView, "
        "QTextStreamPrivate::PutStringMode)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def putNumber(*__, **_) -> Never:
    """
    Qt's 'void QTextStreamPrivate::putNumber(qulonglong number, bool
    negative)': leans on 'void
    QTextStreamPrivate::putStringImpl<QStringView>(QStringView,
    QTextStreamPrivate::PutStringMode)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QTextStreamPrivate.putNumber' has no cute function yet. Qt's "
        "'void QTextStreamPrivate::putNumber(qulonglong number, bool "
        "negative)': leans on 'void "
        "QTextStreamPrivate::putStringImpl<QStringView>(QStringView, "
        "QTextStreamPrivate::PutStringMode)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def putString(*__, **_) -> Never:
    """
    - Qt's 'void QTextStreamPrivate::putString(QStringView string,
      PutStringMode a1)': leans on 'void
      QTextStreamPrivate::putStringImpl<QStringView>(QStringView,
      QTextStreamPrivate::PutStringMode)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    - Qt's 'void QTextStreamPrivate::putString(QLatin1StringView data,
      PutStringMode a1)': leans on 'void
      QTextStreamPrivate::putStringImpl<QLatin1String>(QLatin1String,
      QTextStreamPrivate::PutStringMode)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    - Qt's 'void QTextStreamPrivate::putString(QUtf8StringView data,
      PutStringMode a1)': leans on 'void
      QTextStreamPrivate::putStringImpl<QStringView>(QStringView,
      QTextStreamPrivate::PutStringMode)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QTextStreamPrivate.putString' has no cute function yet. Qt's "
        "'void QTextStreamPrivate::putString(QStringView string, "
        "PutStringMode a1)': leans on 'void "
        "QTextStreamPrivate::putStringImpl<QStringView>(QStringView, "
        "QTextStreamPrivate::PutStringMode)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'void QTextStreamPrivate::putString(QLatin1StringView "
        "data, PutStringMode a1)': leans on 'void "
        "QTextStreamPrivate::putStringImpl<QLatin1String>(QLatin1String, "
        "QTextStreamPrivate::PutStringMode)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken. Qt's 'void QTextStreamPrivate::putString(QUtf8StringView "
        "data, PutStringMode a1)': leans on 'void "
        "QTextStreamPrivate::putStringImpl<QStringView>(QStringView, "
        "QTextStreamPrivate::PutStringMode)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def putStringImpl(*__, **_) -> Never:
    """
    Qt's 'QTextStreamPrivate::putStringImpl': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QTextStreamPrivate.putStringImpl' has no cute function yet. Qt's "
        "'QTextStreamPrivate::putStringImpl': a template: a pattern and no "
        "single function.")

  @staticmethod
  def write(*__, **_) -> Never:
    """
    - Qt's 'void QTextStreamPrivate::write(QStringView data)': leans on 'void
      QTextStreamPrivate::writeImpl<QStringView>(QStringView)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    - Qt's 'void QTextStreamPrivate::write(QChar ch)': leans on 'void
      QTextStreamPrivate::writeImpl<QChar>(QChar)', which Qt's source does
      not mark for use from outside Qt and has no code for that could be
      taken.
    - Qt's 'void QTextStreamPrivate::write(QLatin1StringView data)': leans on
      'void QTextStreamPrivate::writeImpl<QLatin1String>(QLatin1String)',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    """
    raise NotImplementedError(
        "'QTextStreamPrivate.write' has no cute function yet. Qt's 'void "
        "QTextStreamPrivate::write(QStringView data)': leans on 'void "
        "QTextStreamPrivate::writeImpl<QStringView>(QStringView)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken. Qt's 'void "
        "QTextStreamPrivate::write(QChar ch)': leans on 'void "
        "QTextStreamPrivate::writeImpl<QChar>(QChar)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken. Qt's 'void "
        "QTextStreamPrivate::write(QLatin1StringView data)': leans on 'void "
        "QTextStreamPrivate::writeImpl<QLatin1String>(QLatin1String)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def writeImpl(*__, **_) -> Never:
    """
    Qt's 'QTextStreamPrivate::writeImpl': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QTextStreamPrivate.writeImpl' has no cute function yet. Qt's "
        "'QTextStreamPrivate::writeImpl': a template: a pattern and no "
        "single function.")
