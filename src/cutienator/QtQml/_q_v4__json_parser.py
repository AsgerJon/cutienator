"""
QV4::JsonParser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4jsonobject_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::JsonParser to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QJsonParseError
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QChar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class JsonParser(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::JsonParser: a plain Python object standing in
  front of one C++ QV4::JsonParser.

  C++ hands a QV4::JsonParser around as a copy, so every C++ QV4::JsonParser
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::JsonParser that has a ritual and that Python
  can call so far, 1 name in all: 'nextToken'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QV4::JsonParser that
  Python can read are attributes, 6 in all: 'engine', 'head', 'json', 'end',
  'nestingLevel', 'lastError'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::JsonParser::~JsonParser()': the destructor: Python removes its
    C++ QV4::JsonParser by it, and has no other use for it.

  What has no ritual
  ------------------

  8 of the 12 functions Qt declares: 8 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QV4::JsonParser is created at the first use, not by
    'QV4::JsonParser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::JsonParser back gives a copy the ritual made for
    Python, in a new cute QV4::JsonParser.
  - Each name of Qt's QV4::JsonParser that has no cute function yet,
    'eatSpace', 'parse', 'parseArray', 'parseMember', 'parseNumber',
    'parseObject', 'parseString', 'parseValue', holds a function that raises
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
  __qt_class__ = 'QV4::JsonParser'

  #  Qt's '~QV4::JsonParser()'. Naming it makes this a value class: Python
  #  owns every C++ QV4::JsonParser behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN3QV410JsonParserD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::JsonParser, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  engine = Field()
  head = Field()
  json = Field()
  end = Field()
  nestingLevel = Field()
  lastError = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.GET
  def _getEngine(self) -> Optional[QV4.ExecutionEngine]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine * QV4::JsonParser::engine'.
    """
    #  reads the data member ExecutionEngine * QV4::JsonParser::engine
    address = self.uglySide.call('ritual_get_3QV410JsonParser6engine')
    return QV4.ExecutionEngine._cuteAt(address)

  @head.GET
  def _getHead(self) -> Optional[QChar]:
    """
    Reads Qt's data member 'const QChar * QV4::JsonParser::head'.
    """
    #  reads the data member const QChar * QV4::JsonParser::head
    address = self.uglySide.call('ritual_get_3QV410JsonParser4head')
    from ..QtCore import QChar
    return QChar._cuteAt(address)

  @json.GET
  def _getJson(self) -> Optional[QChar]:
    """
    Reads Qt's data member 'const QChar * QV4::JsonParser::json'.
    """
    #  reads the data member const QChar * QV4::JsonParser::json
    address = self.uglySide.call('ritual_get_3QV410JsonParser4json')
    from ..QtCore import QChar
    return QChar._cuteAt(address)

  @end.GET
  def _getEnd(self) -> Optional[QChar]:
    """
    Reads Qt's data member 'const QChar * QV4::JsonParser::end'.
    """
    #  reads the data member const QChar * QV4::JsonParser::end
    address = self.uglySide.call('ritual_get_3QV410JsonParser3end')
    from ..QtCore import QChar
    return QChar._cuteAt(address)

  @nestingLevel.GET
  def _getNestingLevel(self) -> int:
    """
    Reads Qt's data member 'int QV4::JsonParser::nestingLevel'.
    """
    #  reads the data member int QV4::JsonParser::nestingLevel
    return self.uglySide.call('ritual_get_3QV410JsonParser12nestingLevel')

  @lastError.GET
  def _getLastError(self) -> QJsonParseError.ParseError:
    """
    Reads Qt's data member 'QJsonParseError::ParseError
    QV4::JsonParser::lastError'.
    """
    #  reads the data member QJsonParseError::ParseError
    #      QV4::JsonParser::lastError
    return QJsonParseError.ParseError(self.uglySide.call(
        'ritual_get_3QV410JsonParser9lastError',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.SET
  def _setEngine(self, value: QV4.ExecutionEngine) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine * QV4::JsonParser::engine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine, NoneType)):
      raise TypeException('engine', value, QV4.ExecutionEngine, NoneType)
    #  writes the data member ExecutionEngine * QV4::JsonParser::engine
    self.uglySide.call(
        'ritual_set_3QV410JsonParser6engine', self._addressOf(value),
    )

  @head.SET
  def _setHead(self, value: QChar) -> None:
    """
    Writes Qt's data member 'const QChar * QV4::JsonParser::head'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QChar
    if not isinstance(value, (QChar, NoneType)):
      raise TypeException('head', value, QChar, NoneType)
    #  writes the data member const QChar * QV4::JsonParser::head
    self.uglySide.call(
        'ritual_set_3QV410JsonParser4head', self._addressOf(value),
    )

  @json.SET
  def _setJson(self, value: QChar) -> None:
    """
    Writes Qt's data member 'const QChar * QV4::JsonParser::json'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QChar
    if not isinstance(value, (QChar, NoneType)):
      raise TypeException('json', value, QChar, NoneType)
    #  writes the data member const QChar * QV4::JsonParser::json
    self.uglySide.call(
        'ritual_set_3QV410JsonParser4json', self._addressOf(value),
    )

  @end.SET
  def _setEnd(self, value: QChar) -> None:
    """
    Writes Qt's data member 'const QChar * QV4::JsonParser::end'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QChar
    if not isinstance(value, (QChar, NoneType)):
      raise TypeException('end', value, QChar, NoneType)
    #  writes the data member const QChar * QV4::JsonParser::end
    self.uglySide.call(
        'ritual_set_3QV410JsonParser3end', self._addressOf(value),
    )

  @nestingLevel.SET
  def _setNestingLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::JsonParser::nestingLevel'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nestingLevel', value, int)
    #  writes the data member int QV4::JsonParser::nestingLevel
    self.uglySide.call('ritual_set_3QV410JsonParser12nestingLevel', value)

  @lastError.SET
  def _setLastError(self, value: QJsonParseError.ParseError) -> None:
    """
    Writes Qt's data member 'QJsonParseError::ParseError
    QV4::JsonParser::lastError'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QJsonParseError.ParseError):
      raise TypeException('lastError', value, QJsonParseError.ParseError)
    #  writes the data member QJsonParseError::ParseError
    #      QV4::JsonParser::lastError
    self.uglySide.call('ritual_set_3QV410JsonParser9lastError', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> JsonParser:
    """
    Gives a new QV4::JsonParser made by Qt's copy constructor: a C++
    QV4::JsonParser of its own, which Python owns, holding what this one
    holds.
    """
    return JsonParser(self)

  def __deepcopy__(self, memo: dict) -> JsonParser:
    """As '__copy__': C++ copies a QV4::JsonParser whole."""
    return JsonParser(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QV4.ExecutionEngine'], QChar, int)
  @overload(WAIT['QV4.ExecutionEngine'], NoneType, int)
  @overload(NoneType, QChar, int)
  @overload(NoneType, NoneType, int)
  def __init__(
      self,
      engine: Optional[QV4.ExecutionEngine],
      json: Optional[QChar],
      length: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QV4::JsonParser::JsonParser(ExecutionEngine *engine, const QChar *json,
    int length)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-jsonparser.html#JsonParser

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    json : Optional[QChar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    length : int
      Passed on as it is.
    """
    #  QV4::JsonParser::JsonParser(ExecutionEngine *engine, const QChar
    #      *json, int length)
    self._noteCreation(JsonParser, lambda: Rituals.call(
        'ritual_ZN3QV410JsonParserC1EPNS_15ExecutionEngineEPK5QChari',
        self._addressOf(engine), self._addressOf(json), length,
    ))

  @overload(THIS)
  def __init__(self, other: JsonParser) -> None:
    """
    Notes what was given, for Qt's 'QV4::JsonParser::JsonParser(const
    QV4::JsonParser &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-jsonparser.html#JsonParser

    Parameters
    ----------

    other : JsonParser
      Passed on as a value: Qt reads the C++ QV4::JsonParser, which stays
      Python's own.
    """
    #  QV4::JsonParser::JsonParser(const QV4::JsonParser &other)
    self._noteCreation(JsonParser, lambda: Rituals.call(
        'ritual_ZN3QV410JsonParserC1ERKS0_', self._valueOf(other),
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

  def nextToken(self) -> QChar:
    """
    Calls Qt's 'QChar QV4::JsonParser::nextToken()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-jsonparser.html#nextToken

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QV4::JsonParser::nextToken()
    address = self.uglySide.call('ritual_ZN3QV410JsonParser9nextTokenEv')
    from ..QtCore import QChar
    return QChar._cuteOwning(address)

  @staticmethod
  def eatSpace(*__, **_) -> Never:
    """
    Qt's 'bool QV4::JsonParser::eatSpace()': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'Space'.
    """
    raise NotImplementedError(
        "'QV4.JsonParser.eatSpace' has no cute function yet. Qt's 'bool "
        "QV4::JsonParser::eatSpace()': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'Space'.")

  @staticmethod
  def parse(*__, **_) -> Never:
    """
    Qt's 'ReturnedValue QV4::JsonParser::parse(QJsonParseError *error)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'END'.
    """
    raise NotImplementedError(
        "'QV4.JsonParser.parse' has no cute function yet. Qt's "
        "'ReturnedValue QV4::JsonParser::parse(QJsonParseError *error)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'END'.")

  @staticmethod
  def parseArray(*__, **_) -> Never:
    """
    Qt's 'ReturnedValue QV4::JsonParser::parseArray()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'BEGIN'.
    """
    raise NotImplementedError(
        "'QV4.JsonParser.parseArray' has no cute function yet. Qt's "
        "'ReturnedValue QV4::JsonParser::parseArray()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'BEGIN'.")

  @staticmethod
  def parseMember(*__, **_) -> Never:
    """
    Qt's 'bool QV4::JsonParser::parseMember(Object *o)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'BEGIN'.
    """
    raise NotImplementedError(
        "'QV4.JsonParser.parseMember' has no cute function yet. Qt's 'bool "
        "QV4::JsonParser::parseMember(Object *o)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'BEGIN'.")

  @staticmethod
  def parseNumber(*__, **_) -> Never:
    """
    Qt's 'bool QV4::JsonParser::parseNumber(Value *val)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'BEGIN'.
    """
    raise NotImplementedError(
        "'QV4.JsonParser.parseNumber' has no cute function yet. Qt's 'bool "
        "QV4::JsonParser::parseNumber(Value *val)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'BEGIN'.")

  @staticmethod
  def parseObject(*__, **_) -> Never:
    """
    Qt's 'ReturnedValue QV4::JsonParser::parseObject()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'Quote'.
    """
    raise NotImplementedError(
        "'QV4.JsonParser.parseObject' has no cute function yet. Qt's "
        "'ReturnedValue QV4::JsonParser::parseObject()': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'Quote'.")

  @staticmethod
  def parseString(*__, **_) -> Never:
    """
    Qt's 'bool QV4::JsonParser::parseString(QString *string)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'BEGIN'.
    """
    raise NotImplementedError(
        "'QV4.JsonParser.parseString' has no cute function yet. Qt's 'bool "
        "QV4::JsonParser::parseString(QString *string)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'BEGIN'.")

  @staticmethod
  def parseValue(*__, **_) -> Never:
    """
    Qt's 'bool QV4::JsonParser::parseValue(Value *val)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'BEGIN'.
    """
    raise NotImplementedError(
        "'QV4.JsonParser.parseValue' has no cute function yet. Qt's 'bool "
        "QV4::JsonParser::parseValue(Value *val)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'BEGIN'.")
