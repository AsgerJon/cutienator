"""
QJsonPrivate::Parser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qjsonparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QJsonPrivate::Parser to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QJsonParseError

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QCborValue


class Parser(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJsonPrivate::Parser: a plain Python object standing
  in front of one C++ QJsonPrivate::Parser.

  What exists
  -----------

  Every function of Qt's QJsonPrivate::Parser that has a ritual and that
  Python can call so far, 4 names in all: 'eatBOM', 'eatSpace', 'nextToken',
  'parseNumber'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QJsonPrivate::Parser that Python can read are
  attributes, 5 in all: 'head', 'json', 'end', 'nestingLevel', 'lastError';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QJsonPrivate::Parser::Parser(QUtf8StringView json)': takes a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  8 of the 14 functions Qt declares: 7 leans on
  'QExplicitlySharedDataPointer<QCborContainerPrivate>; 1 Qt's library has no
  name for it, and its code in Qt's source does not compile apart from its
  file.

  What to expect
  --------------

  - The C++ QJsonPrivate::Parser is created at the first use, not by
    'QJsonPrivate::Parser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QJsonPrivate::Parser.
  - Each name of Qt's QJsonPrivate::Parser that has no cute function yet,
    'parse', 'parseArray', 'parseMember', 'parseObject', 'parseString',
    'parseValue', 'parseValueIntoContainer', holds a function that raises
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
  __qt_class__ = 'QJsonPrivate::Parser'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QJsonPrivate::Parser, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  head = Field()
  json = Field()
  end = Field()
  nestingLevel = Field()
  lastError = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @head.GET
  def _getHead(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QJsonPrivate::Parser::head'.
    """
    #  reads the data member const char * QJsonPrivate::Parser::head
    chars = self.uglySide.call('ritual_get_12QJsonPrivate6Parser4head')
    return None if not chars else ctypes.string_at(chars).decode()

  @json.GET
  def _getJson(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QJsonPrivate::Parser::json'.
    """
    #  reads the data member const char * QJsonPrivate::Parser::json
    chars = self.uglySide.call('ritual_get_12QJsonPrivate6Parser4json')
    return None if not chars else ctypes.string_at(chars).decode()

  @end.GET
  def _getEnd(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QJsonPrivate::Parser::end'.
    """
    #  reads the data member const char * QJsonPrivate::Parser::end
    chars = self.uglySide.call('ritual_get_12QJsonPrivate6Parser3end')
    return None if not chars else ctypes.string_at(chars).decode()

  @nestingLevel.GET
  def _getNestingLevel(self) -> int:
    """
    Reads Qt's data member 'int QJsonPrivate::Parser::nestingLevel'.
    """
    #  reads the data member int QJsonPrivate::Parser::nestingLevel
    return self.uglySide.call(
        'ritual_get_12QJsonPrivate6Parser12nestingLevel',
    )

  @lastError.GET
  def _getLastError(self) -> QJsonParseError.ParseError:
    """
    Reads Qt's data member 'QJsonParseError::ParseError
    QJsonPrivate::Parser::lastError'.
    """
    #  reads the data member QJsonParseError::ParseError
    #      QJsonPrivate::Parser::lastError
    return QJsonParseError.ParseError(self.uglySide.call(
        'ritual_get_12QJsonPrivate6Parser9lastError',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @head.SET
  def _setHead(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QJsonPrivate::Parser::head'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('head', value, str)
    #  writes the data member const char * QJsonPrivate::Parser::head
    self.uglySide.call(
        'ritual_set_12QJsonPrivate6Parser4head', self._bytesOf(value),
    )

  @json.SET
  def _setJson(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QJsonPrivate::Parser::json'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('json', value, str)
    #  writes the data member const char * QJsonPrivate::Parser::json
    self.uglySide.call(
        'ritual_set_12QJsonPrivate6Parser4json', self._bytesOf(value),
    )

  @end.SET
  def _setEnd(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QJsonPrivate::Parser::end'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('end', value, str)
    #  writes the data member const char * QJsonPrivate::Parser::end
    self.uglySide.call(
        'ritual_set_12QJsonPrivate6Parser3end', self._bytesOf(value),
    )

  @nestingLevel.SET
  def _setNestingLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QJsonPrivate::Parser::nestingLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nestingLevel', value, int)
    #  writes the data member int QJsonPrivate::Parser::nestingLevel
    self.uglySide.call(
        'ritual_set_12QJsonPrivate6Parser12nestingLevel', value,
    )

  @lastError.SET
  def _setLastError(self, value: QJsonParseError.ParseError) -> None:
    """
    Writes Qt's data member 'QJsonParseError::ParseError
    QJsonPrivate::Parser::lastError'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QJsonParseError.ParseError):
      raise TypeException('lastError', value, QJsonParseError.ParseError)
    #  writes the data member QJsonParseError::ParseError
    #      QJsonPrivate::Parser::lastError
    self.uglySide.call(
        'ritual_set_12QJsonPrivate6Parser9lastError', value.value,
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

  @overload(THIS)
  def __init__(self, other: Parser) -> None:
    """
    Notes what was given, for Qt's 'QJsonPrivate::Parser::Parser(const
    QJsonPrivate::Parser &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qjsonprivate-parser.html#Parser

    Parameters
    ----------

    other : Parser
      Passed on as a value: Qt reads the C++ QJsonPrivate::Parser, which
      stays Python's own.
    """
    #  QJsonPrivate::Parser::Parser(const QJsonPrivate::Parser &other)
    self._noteCreation(Parser, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN12QJsonPrivate6ParserC1ERKS0_',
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

  def eatBOM(self) -> None:
    """
    Calls Qt's 'void QJsonPrivate::Parser::eatBOM()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonprivate-parser.html#eatBOM
    """
    #  void QJsonPrivate::Parser::eatBOM()
    self.uglySide.call('ritual_ZN12QJsonPrivate6Parser6eatBOMEv')

  def eatSpace(self) -> bool:
    """
    Calls Qt's 'bool QJsonPrivate::Parser::eatSpace()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonprivate-parser.html#eatSpace
    """
    #  bool QJsonPrivate::Parser::eatSpace()
    return self.uglySide.call('ritual_ZN12QJsonPrivate6Parser8eatSpaceEv')

  def nextToken(self) -> str:
    """
    Calls Qt's 'char QJsonPrivate::Parser::nextToken()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsonprivate-parser.html#nextToken

    Returns
    -------

    str
      The letter Qt gave back, of the one byte C has for it.
    """
    #  char QJsonPrivate::Parser::nextToken()
    letter = self.uglySide.call('ritual_ZN12QJsonPrivate6Parser9nextTokenEv')
    return letter.decode('latin-1')

  def parseNumber(self) -> QCborValue:
    """
    Calls Qt's 'QCborValue QJsonPrivate::Parser::parseNumber()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsonprivate-parser.html#parseNumber

    Returns
    -------

    QCborValue
      A new cute QCborValue around the copy Qt gave back. Python owns it.
    """
    #  QCborValue QJsonPrivate::Parser::parseNumber()
    address = self.uglySide.call(
        'ritual_ZN12QJsonPrivate6Parser11parseNumberEv',
    )
    from . import QCborValue
    return QCborValue._cuteOwning(address)

  @staticmethod
  def parse(*__, **_) -> Never:
    """
    Qt's 'QCborValue QJsonPrivate::Parser::parse(QJsonParseError *error)':
    leans on 'QExplicitlySharedDataPointer<QCborContainerPrivate>::
    ~QExplicitlySharedDataPointer()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QJsonPrivate.Parser.parse' has no cute function yet. Qt's "
        "'QCborValue QJsonPrivate::Parser::parse(QJsonParseError *error)': "
        "leans on "
        "'QExplicitlySharedDataPointer<QCborContainerPrivate>::~QExplicitlyS"
        "haredDataPointer()', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def parseArray(*__, **_) -> Never:
    """
    Qt's 'bool QJsonPrivate::Parser::parseArray()': leans on
    'QExplicitlySharedDataPointer<QCborContainerPrivate>::
    ~QExplicitlySharedDataPointer()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QJsonPrivate.Parser.parseArray' has no cute function yet. Qt's "
        "'bool QJsonPrivate::Parser::parseArray()': leans on "
        "'QExplicitlySharedDataPointer<QCborContainerPrivate>::~QExplicitlyS"
        "haredDataPointer()', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def parseMember(*__, **_) -> Never:
    """
    Qt's 'bool QJsonPrivate::Parser::parseMember()': leans on
    'QExplicitlySharedDataPointer<QCborContainerPrivate>::
    ~QExplicitlySharedDataPointer()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QJsonPrivate.Parser.parseMember' has no cute function yet. Qt's "
        "'bool QJsonPrivate::Parser::parseMember()': leans on "
        "'QExplicitlySharedDataPointer<QCborContainerPrivate>::~QExplicitlyS"
        "haredDataPointer()', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def parseObject(*__, **_) -> Never:
    """
    Qt's 'bool QJsonPrivate::Parser::parseObject()': leans on
    'QExplicitlySharedDataPointer<QCborContainerPrivate>::
    ~QExplicitlySharedDataPointer()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QJsonPrivate.Parser.parseObject' has no cute function yet. Qt's "
        "'bool QJsonPrivate::Parser::parseObject()': leans on "
        "'QExplicitlySharedDataPointer<QCborContainerPrivate>::~QExplicitlyS"
        "haredDataPointer()', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def parseString(*__, **_) -> Never:
    """
    Qt's 'bool QJsonPrivate::Parser::parseString()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'scanEscapeSequence'.
    """
    raise NotImplementedError(
        "'QJsonPrivate.Parser.parseString' has no cute function yet. Qt's "
        "'bool QJsonPrivate::Parser::parseString()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'scanEscapeSequence'.")

  @staticmethod
  def parseValue(*__, **_) -> Never:
    """
    Qt's 'QCborValue QJsonPrivate::Parser::parseValue()': leans on
    'QExplicitlySharedDataPointer<QCborContainerPrivate>::
    ~QExplicitlySharedDataPointer()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QJsonPrivate.Parser.parseValue' has no cute function yet. Qt's "
        "'QCborValue QJsonPrivate::Parser::parseValue()': leans on "
        "'QExplicitlySharedDataPointer<QCborContainerPrivate>::~QExplicitlyS"
        "haredDataPointer()', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def parseValueIntoContainer(*__, **_) -> Never:
    """
    Qt's 'bool QJsonPrivate::Parser::parseValueIntoContainer()': leans on
    'QExplicitlySharedDataPointer<QCborContainerPrivate>::
    ~QExplicitlySharedDataPointer()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QJsonPrivate.Parser.parseValueIntoContainer' has no cute function "
        "yet. Qt's 'bool QJsonPrivate::Parser::parseValueIntoContainer()': "
        "leans on "
        "'QExplicitlySharedDataPointer<QCborContainerPrivate>::~QExplicitlyS"
        "haredDataPointer()', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")
