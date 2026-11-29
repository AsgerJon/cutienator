"""
QHstsHeaderParser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhsts_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QHstsHeaderParser to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QByteArray, QDateTime
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QHstsHeaderParser(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHstsHeaderParser: a plain Python object standing in
  front of one C++ QHstsHeaderParser.

  C++ hands a QHstsHeaderParser around as a copy, so every C++
  QHstsHeaderParser behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QHstsHeaderParser that has a ritual and that Python
  can call so far, 3 names in all: 'expirationDate', 'includeSubDomains',
  'processDirective'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QHstsHeaderParser that Python can read are
  attributes, 7 in all: 'header', 'token', 'expiry', 'tokenPos',
  'maxAgeFound', 'maxAge', 'subDomainsFound'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHstsHeaderParser::~QHstsHeaderParser()': the destructor: Python
    removes its C++ QHstsHeaderParser by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 leans on
  'QHstsHeaderParser.

  What to expect
  --------------

  - The C++ QHstsHeaderParser is created at the first use, not by
    'QHstsHeaderParser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHstsHeaderParser back gives a copy the ritual made
    for Python, in a new cute QHstsHeaderParser.
  - Each name of Qt's QHstsHeaderParser that has no cute function yet,
    'nextToken', 'parse', 'parseDirective', 'parseSTSHeader', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHstsHeaderParser'

  #  Qt's '~QHstsHeaderParser()'. Naming it makes this a value class: Python
  #  owns every C++ QHstsHeaderParser behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QHstsHeaderParserD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHstsHeaderParser, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  header = Field()
  token = Field()
  expiry = Field()
  tokenPos = Field()
  maxAgeFound = Field()
  maxAge = Field()
  subDomainsFound = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @header.GET
  def _getHeader(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QHstsHeaderParser::header' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QHstsHeaderParser. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QHstsHeaderParser::header
    address = self.uglySide.call('ritual_get_17QHstsHeaderParser6header')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @token.GET
  def _getToken(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QHstsHeaderParser::token' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QHstsHeaderParser. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QHstsHeaderParser::token
    address = self.uglySide.call('ritual_get_17QHstsHeaderParser5token')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @expiry.GET
  def _getExpiry(self) -> QDateTime:
    """
    Reads Qt's data member 'QDateTime QHstsHeaderParser::expiry' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QHstsHeaderParser. It keeps this object alive while it is
    held.
    """
    #  reads the data member QDateTime QHstsHeaderParser::expiry
    address = self.uglySide.call('ritual_get_17QHstsHeaderParser6expiry')
    from ..QtCore import QDateTime
    return QDateTime._cuteInside(address, self)

  @tokenPos.GET
  def _getTokenPos(self) -> int:
    """
    Reads Qt's data member 'int QHstsHeaderParser::tokenPos'.
    """
    #  reads the data member int QHstsHeaderParser::tokenPos
    return self.uglySide.call('ritual_get_17QHstsHeaderParser8tokenPos')

  @maxAgeFound.GET
  def _getMaxAgeFound(self) -> bool:
    """
    Reads Qt's data member 'bool QHstsHeaderParser::maxAgeFound'.
    """
    #  reads the data member bool QHstsHeaderParser::maxAgeFound
    return self.uglySide.call('ritual_get_17QHstsHeaderParser11maxAgeFound')

  @maxAge.GET
  def _getMaxAge(self) -> int:
    """
    Reads Qt's data member 'qint64 QHstsHeaderParser::maxAge'.
    """
    #  reads the data member qint64 QHstsHeaderParser::maxAge
    return self.uglySide.call('ritual_get_17QHstsHeaderParser6maxAge')

  @subDomainsFound.GET
  def _getSubDomainsFound(self) -> bool:
    """
    Reads Qt's data member 'bool QHstsHeaderParser::subDomainsFound'.
    """
    #  reads the data member bool QHstsHeaderParser::subDomainsFound
    return self.uglySide.call(
        'ritual_get_17QHstsHeaderParser15subDomainsFound',
    )

  def expirationDate(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime QHstsHeaderParser::expirationDate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhstsheaderparser.html#expirationDate

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QHstsHeaderParser::expirationDate() const
    address = self.uglySide.call(
        'ritual_ZNK17QHstsHeaderParser14expirationDateEv',
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteOwning(address)

  def includeSubDomains(self) -> bool:
    """
    Calls Qt's 'bool QHstsHeaderParser::includeSubDomains() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhstsheaderparser.html#includeSubDomains
    """
    #  bool QHstsHeaderParser::includeSubDomains() const
    return self.uglySide.call(
        'ritual_ZNK17QHstsHeaderParser17includeSubDomainsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @header.SET
  def _setHeader(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QHstsHeaderParser::header'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('header', value, QByteArray)
    #  writes the data member QByteArray QHstsHeaderParser::header
    self.uglySide.call(
        'ritual_set_17QHstsHeaderParser6header', self._valueOf(value),
    )

  @token.SET
  def _setToken(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QHstsHeaderParser::token'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('token', value, QByteArray)
    #  writes the data member QByteArray QHstsHeaderParser::token
    self.uglySide.call(
        'ritual_set_17QHstsHeaderParser5token', self._valueOf(value),
    )

  @expiry.SET
  def _setExpiry(self, value: QDateTime) -> None:
    """
    Writes Qt's data member 'QDateTime QHstsHeaderParser::expiry'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QDateTime
    if not isinstance(value, QDateTime):
      raise TypeException('expiry', value, QDateTime)
    #  writes the data member QDateTime QHstsHeaderParser::expiry
    self.uglySide.call(
        'ritual_set_17QHstsHeaderParser6expiry', self._valueOf(value),
    )

  @tokenPos.SET
  def _setTokenPos(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHstsHeaderParser::tokenPos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tokenPos', value, int)
    #  writes the data member int QHstsHeaderParser::tokenPos
    self.uglySide.call('ritual_set_17QHstsHeaderParser8tokenPos', value)

  @maxAgeFound.SET
  def _setMaxAgeFound(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHstsHeaderParser::maxAgeFound'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('maxAgeFound', value, bool)
    #  writes the data member bool QHstsHeaderParser::maxAgeFound
    self.uglySide.call('ritual_set_17QHstsHeaderParser11maxAgeFound', value)

  @maxAge.SET
  def _setMaxAge(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QHstsHeaderParser::maxAge'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxAge', value, int)
    #  writes the data member qint64 QHstsHeaderParser::maxAge
    self.uglySide.call('ritual_set_17QHstsHeaderParser6maxAge', value)

  @subDomainsFound.SET
  def _setSubDomainsFound(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHstsHeaderParser::subDomainsFound'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('subDomainsFound', value, bool)
    #  writes the data member bool QHstsHeaderParser::subDomainsFound
    self.uglySide.call(
        'ritual_set_17QHstsHeaderParser15subDomainsFound', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHstsHeaderParser:
    """
    Gives a new QHstsHeaderParser made by Qt's copy constructor: a C++
    QHstsHeaderParser of its own, which Python owns, holding what this one
    holds.
    """
    return QHstsHeaderParser(self)

  def __deepcopy__(self, memo: dict) -> QHstsHeaderParser:
    """As '__copy__': C++ copies a QHstsHeaderParser whole."""
    return QHstsHeaderParser(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QHstsHeaderParser::QHstsHeaderParser()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhstsheaderparser.html#QHstsHeaderParser
    """
    #  QHstsHeaderParser::QHstsHeaderParser()
    self._noteCreation(QHstsHeaderParser, lambda: Rituals.call(
        'ritual_ZN17QHstsHeaderParserC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHstsHeaderParser) -> None:
    """
    Notes what was given, for Qt's
    'QHstsHeaderParser::QHstsHeaderParser(const QHstsHeaderParser &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhstsheaderparser.html#QHstsHeaderParser

    Parameters
    ----------

    other : QHstsHeaderParser
      Passed on as a value: Qt reads the C++ QHstsHeaderParser, which stays
      Python's own.
    """
    #  QHstsHeaderParser::QHstsHeaderParser(const QHstsHeaderParser &other)
    self._noteCreation(QHstsHeaderParser, lambda: Rituals.call(
        'ritual_ZN17QHstsHeaderParserC1ERKS_', self._valueOf(other),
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

  @overload(QByteArray, QByteArray)
  def processDirective(self, name: QByteArray, value: QByteArray) -> bool:
    """
    Calls Qt's 'bool QHstsHeaderParser::processDirective(const QByteArray
    &name, const QByteArray &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhstsheaderparser.html#processDirective

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    value : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  bool QHstsHeaderParser::processDirective(const QByteArray &name, const
    #      QByteArray &value)
    return self.uglySide.call(
        'ritual_ZN17QHstsHeaderParser16processDirectiveERK10QByteArrayS2_',
        self._valueOf(name), self._valueOf(value),
    )

  @staticmethod
  def nextToken(*__, **_) -> Never:
    """
    Qt's 'bool QHstsHeaderParser::nextToken()': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'isTOKEN'.
    """
    raise NotImplementedError(
        "'QHstsHeaderParser.nextToken' has no cute function yet. Qt's 'bool "
        "QHstsHeaderParser::nextToken()': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'isTOKEN'.")

  @staticmethod
  def parse(*__, **_) -> Never:
    """
    Qt's 'bool QHstsHeaderParser::parse(const QHttpHeaders &headers)': leans
    on 'QHstsHeaderParser::parseDirective()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHstsHeaderParser.parse' has no cute function yet. Qt's 'bool "
        "QHstsHeaderParser::parse(const QHttpHeaders &headers)': leans on "
        "'QHstsHeaderParser::parseDirective()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def parseDirective(*__, **_) -> Never:
    """
    Qt's 'bool QHstsHeaderParser::parseDirective()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'isTOKEN'.
    """
    raise NotImplementedError(
        "'QHstsHeaderParser.parseDirective' has no cute function yet. Qt's "
        "'bool QHstsHeaderParser::parseDirective()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'isTOKEN'.")

  @staticmethod
  def parseSTSHeader(*__, **_) -> Never:
    """
    Qt's 'bool QHstsHeaderParser::parseSTSHeader()': leans on
    'QHstsHeaderParser::parseDirective()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHstsHeaderParser.parseSTSHeader' has no cute function yet. Qt's "
        "'bool QHstsHeaderParser::parseSTSHeader()': leans on "
        "'QHstsHeaderParser::parseDirective()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")
