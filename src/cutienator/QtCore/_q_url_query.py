"""
QUrlQuery binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qurlquery.h, Qt 6.12.0. Changes made here are lost, save
#  'queryItems', 'setQueryItems', written by hand on 2026-12-06, and
#  'data_ptr', its docstring and message, written by hand on 2026-12-12,
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QStringList, QUrl

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterable, List, Never, Sequence, Tuple

  from . import QChar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']


class QUrlQuery(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QUrlQuery: a plain Python object standing in front of
  one C++ QUrlQuery.

  C++ hands a QUrlQuery around as a copy, so every C++ QUrlQuery behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QUrlQuery that has a ritual and that Python can call
  so far, 22 names in all: 'swap', 'isEmpty', 'isDetached', 'clear', 'query',
  'setQuery', 'toString', 'setQueryDelimiters', 'queryValueDelimiter',
  'queryPairDelimiter', 'setQueryItems', 'queryItems', 'hasQueryItem',
  'addQueryItem', 'removeQueryItem', 'queryItemValue', 'allQueryItemValues',
  'removeAllQueryItems', 'defaultQueryValueDelimiter',
  'defaultQueryPairDelimiter', '__eq__', '__ne__'. It can be made from
  Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUrlQuery::QUrlQuery(std::initializer_list<std::pair<QString,
    QString>> list)': takes a type Python has no way to hand over yet.
  - Qt's 'QUrlQuery::QUrlQuery(QUrlQuery &&other)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QUrlQuery &QUrlQuery::operator=(const QUrlQuery &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QUrlQuery &QUrlQuery::operator=(QUrlQuery &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QUrlQuery::~QUrlQuery()': the destructor: Python removes its C++
    QUrlQuery by it, and has no other use for it.
  - Qt's 'DataPtr &QUrlQuery::data_ptr()': gives Qt's own d pointer,
    'QSharedDataPointer<QUrlQueryPrivate>', the inside of the QUrlQuery:
    QUrlQueryPrivate is Qt's private class, defined in qurlquery.cpp
    alone, so no ritual on Qt's public API can read anything through it.

  What to expect
  --------------

  - The C++ QUrlQuery is created at the first use, not by 'QUrlQuery(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUrlQuery back gives a copy the ritual made for
    Python, in a new cute QUrlQuery.
  - Qt's functions over a list of std::pair, 'queryItems' and
    'setQueryItems', are written by hand, on rituals written by hand that
    hand the pairs over as one QStringList: each pair is a tuple of two
    str, as 'q.setQueryItems([("a", "1"), ("b", "2")])', given in a list
    of Python and taken from any iterable.
  - Each name of Qt's QUrlQuery that has no cute function, 'data_ptr',
    holds a function that raises 'NotImplementedError', and its docstring
    says why and what would cover it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def defaultQueryValueDelimiter() -> int:
    """
    Calls Qt's 'char16_t QUrlQuery::defaultQueryValueDelimiter()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qurlquery.html#defaultQueryValueDelimiter
    """
    #  char16_t QUrlQuery::defaultQueryValueDelimiter()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QUrlQuery26defaultQueryValueDelimiterEv',
    )

  @staticmethod
  def defaultQueryPairDelimiter() -> int:
    """
    Calls Qt's 'char16_t QUrlQuery::defaultQueryPairDelimiter()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qurlquery.html#defaultQueryPairDelimiter
    """
    #  char16_t QUrlQuery::defaultQueryPairDelimiter()
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QUrlQuery25defaultQueryPairDelimiterEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUrlQuery'

  #  Qt's '~QUrlQuery()'. Naming it makes this a value class: Python owns
  #  every C++ QUrlQuery behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QUrlQueryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QUrlQuery::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#isEmpty
    """
    #  bool QUrlQuery::isEmpty() const
    return self.uglySide.call('ritual_ZNK9QUrlQuery7isEmptyEv')

  def isDetached(self) -> bool:
    """
    Calls Qt's 'bool QUrlQuery::isDetached() const'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#isDetached
    """
    #  bool QUrlQuery::isDetached() const
    return self.uglySide.call('ritual_ZNK9QUrlQuery10isDetachedEv')

  @overload()
  @overload(QUrl.ComponentFormattingOptions)
  def query(
      self,
      encoding: QUrl.ComponentFormattingOptions = (
          QUrl.ComponentFormattingOptions.PrettyDecoded),
  ) -> str:
    """
    Calls Qt's 'QString QUrlQuery::query(QUrl::ComponentFormattingOptions
    encoding) const'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#query

    Parameters
    ----------

    encoding : QUrl.ComponentFormattingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      QUrl.ComponentFormattingOptions.PrettyDecoded.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrlQuery::query(QUrl::ComponentFormattingOptions encoding)
    #      const
    return self.uglySide.call(
        'ritual_ZNK9QUrlQuery5queryE6QFlagsIN4QUrl25ComponentFormattingOpti'
        'onEE',
        encoding.value,
    )

  @overload()
  @overload(QUrl.ComponentFormattingOptions)
  def toString(
      self,
      encoding: QUrl.ComponentFormattingOptions = (
          QUrl.ComponentFormattingOptions.PrettyDecoded),
  ) -> str:
    """
    Calls Qt's 'QString QUrlQuery::toString(QUrl::ComponentFormattingOptions
    encoding) const'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#toString

    Parameters
    ----------

    encoding : QUrl.ComponentFormattingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      QUrl.ComponentFormattingOptions.PrettyDecoded.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrlQuery::toString(QUrl::ComponentFormattingOptions encoding)
    #      const
    return self.uglySide.call(
        'ritual_ZNK9QUrlQuery8toStringE6QFlagsIN4QUrl25ComponentFormattingO'
        'ptionEE',
        encoding.value,
    )

  def queryValueDelimiter(self) -> QChar:
    """
    Calls Qt's 'QChar QUrlQuery::queryValueDelimiter() const'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#queryValueDelimiter

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QUrlQuery::queryValueDelimiter() const
    address = self.uglySide.call(
        'ritual_ZNK9QUrlQuery19queryValueDelimiterEv',
    )
    from . import QChar
    return QChar._cuteOwning(address)

  def queryPairDelimiter(self) -> QChar:
    """
    Calls Qt's 'QChar QUrlQuery::queryPairDelimiter() const'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#queryPairDelimiter

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QUrlQuery::queryPairDelimiter() const
    address = self.uglySide.call(
        'ritual_ZNK9QUrlQuery18queryPairDelimiterEv',
    )
    from . import QChar
    return QChar._cuteOwning(address)

  @overload(str)
  def hasQueryItem(self, key: str) -> bool:
    """
    Calls Qt's 'bool QUrlQuery::hasQueryItem(const QString &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#hasQueryItem

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QUrlQuery::hasQueryItem(const QString &key) const
    return self.uglySide.call(
        'ritual_ZNK9QUrlQuery12hasQueryItemERK7QString', key,
    )

  @overload(str)
  @overload(str, QUrl.ComponentFormattingOptions)
  def queryItemValue(
      self,
      key: str,
      encoding: QUrl.ComponentFormattingOptions = (
          QUrl.ComponentFormattingOptions.PrettyDecoded),
  ) -> str:
    """
    Calls Qt's 'QString QUrlQuery::queryItemValue(const QString &key,
    QUrl::ComponentFormattingOptions encoding) const'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#queryItemValue

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    encoding : QUrl.ComponentFormattingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      QUrl.ComponentFormattingOptions.PrettyDecoded.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUrlQuery::queryItemValue(const QString &key,
    #      QUrl::ComponentFormattingOptions encoding) const
    return self.uglySide.call(
        'ritual_ZNK9QUrlQuery14queryItemValueERK7QString6QFlagsIN4QUrl25Com'
        'ponentFormattingOptionEE',
        key, encoding.value,
    )

  @overload(str)
  @overload(str, QUrl.ComponentFormattingOptions)
  def allQueryItemValues(
      self,
      key: str,
      encoding: QUrl.ComponentFormattingOptions = (
          QUrl.ComponentFormattingOptions.PrettyDecoded),
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QUrlQuery::allQueryItemValues(const QString &key,
    QUrl::ComponentFormattingOptions encoding) const'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#allQueryItemValues

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    encoding : QUrl.ComponentFormattingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      QUrl.ComponentFormattingOptions.PrettyDecoded.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QUrlQuery::allQueryItemValues(const QString &key,
    #      QUrl::ComponentFormattingOptions encoding) const
    address = self.uglySide.call(
        'ritual_ZNK9QUrlQuery18allQueryItemValuesERK7QString6QFlagsIN4QUrl2'
        '5ComponentFormattingOptionEE',
        key, encoding.value,
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setQuery(self, queryString: str) -> None:
    """
    Calls Qt's 'void QUrlQuery::setQuery(const QString &queryString)'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#setQuery

    Parameters
    ----------

    queryString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QUrlQuery::setQuery(const QString &queryString)
    self.uglySide.call(
        'ritual_ZN9QUrlQuery8setQueryERK7QString', queryString,
    )

  @overload(QChar, QChar)
  def setQueryDelimiters(
      self,
      valueDelimiter: QChar,
      pairDelimiter: QChar,
  ) -> None:
    """
    Calls Qt's 'void QUrlQuery::setQueryDelimiters(QChar valueDelimiter,
    QChar pairDelimiter)'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#setQueryDelimiters

    Parameters
    ----------

    valueDelimiter : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    pairDelimiter : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  void QUrlQuery::setQueryDelimiters(QChar valueDelimiter, QChar
    #      pairDelimiter)
    self.uglySide.call(
        'ritual_ZN9QUrlQuery18setQueryDelimitersE5QCharS0_',
        self._valueOf(valueDelimiter), self._valueOf(pairDelimiter),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QUrlQuery:
    """
    Gives a new QUrlQuery made by Qt's copy constructor: a C++ QUrlQuery of
    its own, which Python owns, holding what this one holds.
    """
    return QUrlQuery(self)

  def __deepcopy__(self, memo: dict) -> QUrlQuery:
    """As '__copy__': C++ copies a QUrlQuery whole."""
    return QUrlQuery(self)

  @overload(THIS)
  def __eq__(self, rhs: QUrlQuery) -> bool:
    """
    Calls Qt's 'bool operator==(const QUrlQuery &lhs, const QUrlQuery &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#operator==

    Parameters
    ----------

    rhs : QUrlQuery
      Passed on as a value: Qt reads the C++ QUrlQuery, which stays Python's
      own.
    """
    #  bool operator==(const QUrlQuery &lhs, const QUrlQuery &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK9QUrlQueryS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QUrlQuery) -> bool:
    """
    Calls Qt's 'bool operator!=(const QUrlQuery &lhs, const QUrlQuery &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#operator!=

    Parameters
    ----------

    rhs : QUrlQuery
      Passed on as a value: Qt reads the C++ QUrlQuery, which stays Python's
      own.
    """
    #  bool operator!=(const QUrlQuery &lhs, const QUrlQuery &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK9QUrlQueryS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QUrlQuery::QUrlQuery()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#QUrlQuery
    """
    #  QUrlQuery::QUrlQuery()
    self._noteCreation(QUrlQuery, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QUrlQueryC1Ev',
    ))

  @overload(QUrl)
  def __init__(self, url: QUrl) -> None:
    """
    Calls Qt's 'QUrlQuery::QUrlQuery(const QUrl &url)' at once, as C++ does:
    Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#QUrlQuery

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  QUrlQuery::QUrlQuery(const QUrl &url)
    self._noteCreation(QUrlQuery, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QUrlQueryC1ERK4QUrl', self._valueOf(url),
    ))
    self._getUglySide()

  @overload(str)
  def __init__(self, queryString: str) -> None:
    """
    Notes what was given, for Qt's 'QUrlQuery::QUrlQuery(const QString
    &queryString)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#QUrlQuery

    Parameters
    ----------

    queryString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QUrlQuery::QUrlQuery(const QString &queryString)
    self._noteCreation(QUrlQuery, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QUrlQueryC1ERK7QString', queryString,
    ))

  @overload(THIS)
  def __init__(self, other: QUrlQuery) -> None:
    """
    Calls Qt's 'QUrlQuery::QUrlQuery(const QUrlQuery &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#QUrlQuery

    Parameters
    ----------

    other : QUrlQuery
      Passed on as a value: Qt reads the C++ QUrlQuery, which stays Python's
      own.
    """
    #  QUrlQuery::QUrlQuery(const QUrlQuery &other)
    self._noteCreation(QUrlQuery, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QUrlQueryC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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

  @overload(THIS)
  def swap(self, other: QUrlQuery) -> None:
    """
    Calls Qt's 'void QUrlQuery::swap(QUrlQuery &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#swap

    Parameters
    ----------

    other : QUrlQuery
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QUrlQuery::swap(QUrlQuery &other)
    self.uglySide.call(
        'ritual_ZN9QUrlQuery4swapERS_', self._addressOf(other),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QUrlQuery::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#clear
    """
    #  void QUrlQuery::clear()
    self.uglySide.call('ritual_ZN9QUrlQuery5clearEv')

  @overload(str, str)
  def addQueryItem(self, key: str, value: str) -> None:
    """
    Calls Qt's 'void QUrlQuery::addQueryItem(const QString &key, const
    QString &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#addQueryItem

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    value : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QUrlQuery::addQueryItem(const QString &key, const QString &value)
    self.uglySide.call(
        'ritual_ZN9QUrlQuery12addQueryItemERK7QStringS2_', key, value,
    )

  @overload(str)
  def removeQueryItem(self, key: str) -> None:
    """
    Calls Qt's 'void QUrlQuery::removeQueryItem(const QString &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#removeQueryItem

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QUrlQuery::removeQueryItem(const QString &key)
    self.uglySide.call(
        'ritual_ZN9QUrlQuery15removeQueryItemERK7QString', key,
    )

  @overload(str)
  def removeAllQueryItems(self, key: str) -> None:
    """
    Calls Qt's 'void QUrlQuery::removeAllQueryItems(const QString &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#removeAllQueryItems

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QUrlQuery::removeAllQueryItems(const QString &key)
    self.uglySide.call(
        'ritual_ZN9QUrlQuery19removeAllQueryItemsERK7QString', key,
    )

  @staticmethod
  def data_ptr(*__, **_) -> Never:
    """
    Qt's 'DataPtr &QUrlQuery::data_ptr()': gives
    'QSharedDataPointer<QUrlQueryPrivate>', which has no cute class.

    Edited by hand on 2026-12-12: why, and that nothing on Qt's public API
    covers it. It gives a reference to Qt's own d pointer, the inside of
    the QUrlQuery. QUrlQueryPrivate is Qt's private class: qurlquery.h
    only declares 'class QUrlQueryPrivate;', and qurlquery.cpp alone says
    what it holds, so no ritual on Qt's public API can read or change
    anything through the pointer, and a cute class of it would have no
    function. Everything the d pointer holds, Python reads and writes
    through the QUrlQuery's own functions ('query', 'queryItems',
    'setQueryItems', 'addQueryItem', ...). No header file of Qt, private
    or not, says what QUrlQueryPrivate holds, so no ritual can read
    through the pointer; this stays a stub, with no road.
    """
    raise NotImplementedError(
        "'QUrlQuery.data_ptr' has no cute function. Qt's 'DataPtr "
        "&QUrlQuery::data_ptr()' gives Qt's own d pointer, "
        "'QSharedDataPointer<QUrlQueryPrivate>', the inside of the "
        "QUrlQuery: QUrlQueryPrivate is Qt's private class, defined in "
        "qurlquery.cpp alone, so nothing on Qt's public API reads through "
        "it. Read and write what it holds through the QUrlQuery's own "
        "functions, as 'queryItems' and 'setQueryItems'.")

  @overload()
  @overload(QUrl.ComponentFormattingOptions)
  def queryItems(
      self,
      encoding: QUrl.ComponentFormattingOptions = (
          QUrl.ComponentFormattingOptions.PrettyDecoded),
  ) -> List[Tuple[str, str]]:
    """
    Gives the pairs of the query, each key with its value, in their
    order, as Qt's 'QList<std::pair<QString, QString>>
    QUrlQuery::queryItems(QUrl::ComponentFormattingOptions encoding)
    const' gives them: 'QUrlQuery("a=1&b=2").queryItems()' is '[("a",
    "1"), ("b", "2")]'. Written by hand: a list of std::pair has no cute
    class, so a ritual written by hand gives the pairs as one QStringList,
    each key followed by its value, which Python pairs up again.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#queryItems

    Parameters
    ----------

    encoding : QUrl.ComponentFormattingOptions
      Passed on as its number. May be left out, as in Qt: it is then
      QUrl.ComponentFormattingOptions.PrettyDecoded.

    Returns
    -------

    List[Tuple[str, str]]
      A list of Python, of one tuple for each pair: the key and the
      value, each a str. Python's own: nothing of it stands for Qt's.
    """
    #  QList<std::pair<QString, QString>>
    #      QUrlQuery::queryItems(QUrl::ComponentFormattingOptions encoding)
    #      const
    address = self.uglySide.call(
        'ritual_cute_url_query_items', encoding.value,
    )
    flat = list(QStringList._cuteOwning(address))
    return list(zip(flat[0::2], flat[1::2]))

  @overload(object)
  def setQueryItems(self, query: Iterable[Sequence[str]]) -> None:
    """
    Sets the query to the pairs given, each key with its value, in their
    order, as Qt's 'void QUrlQuery::setQueryItems(const
    QList<std::pair<QString, QString>> &query)' does:
    'q.setQueryItems([("a", "1"), ("b", "2")])'. Written by hand: a list
    of std::pair has no cute class, so the pairs go to a ritual written
    by hand as one QStringList, each key followed by its value, of which
    it makes Qt's list of pairs.

    Qt's own words: https://doc.qt.io/qt-6/qurlquery.html#setQueryItems

    Parameters
    ----------

    query : Iterable[Sequence[str]]
      The pairs: any iterable, of which each element is any sequence of
      two str, a key and its value, as a tuple or a list.

    Raises
    ------

    TypeError
      'query' is no iterable; or an element is no sequence of two (a str
      or bytes included, which C++ takes for no pair); or a key or a value
      is no str. Nothing reaches C++ then, and the query stays as it was.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from collections.abc import Sequence as SequenceType
    try:
      pairs = iter(query)
    except TypeError as typeError:
      infoSpec = """Qt's 'QUrlQuery::setQueryItems' takes a list of
      pairs of texts, and a '%s' is none."""
      info = infoSpec % type(query).__name__
      raise TypeError(' '.join(info.split())) from typeError
    flat = []
    for index, pair in enumerate(pairs):
      if isinstance(pair, (str, bytes, bytearray)) or not isinstance(
          pair, SequenceType) or len(pair) != 2:
        infoSpec = """Qt's 'QUrlQuery::setQueryItems' takes pairs, each
        a sequence of a key and its value: %r, at place %d, is none."""
        raise TypeError(' '.join((infoSpec % (pair, index)).split()))
      for text in pair:
        if not isinstance(text, str):
          infoSpec = """Qt's 'QUrlQuery::setQueryItems' takes a key and a
          value as text, a str, not a '%s', at place %d."""
          info = infoSpec % (type(text).__name__, index)
          raise TypeError(' '.join(info.split()))
        flat.append(text)
    #  Held by a name until the ritual has run: a list made in the call
    #  would go, and take its C++ list with it, before Qt reads it.
    texts = QStringList(flat)
    #  void QUrlQuery::setQueryItems(const QList<std::pair<QString,
    #      QString>> &query)
    self.uglySide.call(
        'ritual_cute_url_query_set_items', self._valueOf(texts),
    )
