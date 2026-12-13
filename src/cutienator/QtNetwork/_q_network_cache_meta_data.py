"""
QNetworkCacheMetaData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/qabstractnetworkcache.h, Qt 6.12.0. Changes made here are
#  lost, save 'rawHeaders', 'setRawHeaders', written by hand on 2026-12-07
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash
from . import QNetworkRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterable, List, Never, Sequence, Tuple

  from ..QtCore import QByteArray, QDateTime, QUrl, QVariant
  from . import QHttpHeaders
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDateTime = WAIT['QDateTime']
  QHttpHeaders = WAIT['QHttpHeaders']
  QUrl = WAIT['QUrl']
  QVariant = WAIT['QVariant']


class QNetworkCacheMetaData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNetworkCacheMetaData: a plain Python object standing
  in front of one C++ QNetworkCacheMetaData.

  C++ hands a QNetworkCacheMetaData around as a copy, so every C++
  QNetworkCacheMetaData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QNetworkCacheMetaData that has a ritual and that
  Python can call so far, 18 names in all: 'swap', '__eq__', '__ne__',
  'isValid', 'url', 'setUrl', 'headers', 'setHeaders', 'lastModified',
  'setLastModified', 'expirationDate', 'setExpirationDate', 'saveToDisk',
  'setSaveToDisk', 'attributes', 'setAttributes', 'rawHeaders',
  'setRawHeaders'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNetworkCacheMetaData::~QNetworkCacheMetaData()': the destructor:
    Python removes its C++ QNetworkCacheMetaData by it, and has no other use
    for it.
  - Qt's 'QNetworkCacheMetaData
    &QNetworkCacheMetaData::operator=(QNetworkCacheMetaData &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QNetworkCacheMetaData &QNetworkCacheMetaData::operator=(const
    QNetworkCacheMetaData &other)': assignment: Python binds a name and has
    no operator for it.

  What to expect
  --------------

  - The C++ QNetworkCacheMetaData is created at the first use, not by
    'QNetworkCacheMetaData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNetworkCacheMetaData back gives a copy the ritual
    made for Python, in a new cute QNetworkCacheMetaData.
  - Qt's functions over its 'RawHeaderList', a list of std::pair,
    'rawHeaders' and 'setRawHeaders', are written by hand, on rituals
    written by hand that hand the pairs over as one QByteArrayList: each
    pair is a tuple of two QByteArray objects, as
    'metaData.setRawHeaders([(b"Content-Type", b"text/plain")])', given in
    a list of Python and taken from any iterable, where bytes stand for a
    QByteArray as well, as QHttpHeaders' 'toListOfPairs' and
    'fromListOfPairs' do.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkCacheMetaData'

  #  Qt's '~QNetworkCacheMetaData()'. Naming it makes this a value class:
  #  Python owns every C++ QNetworkCacheMetaData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QNetworkCacheMetaDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QNetworkCacheMetaData::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnetworkcachemetadata.html#isValid
    """
    #  bool QNetworkCacheMetaData::isValid() const
    return self.uglySide.call('ritual_ZNK21QNetworkCacheMetaData7isValidEv')

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl QNetworkCacheMetaData::url() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnetworkcachemetadata.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QNetworkCacheMetaData::url() const
    address = self.uglySide.call('ritual_ZNK21QNetworkCacheMetaData3urlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def headers(self) -> QHttpHeaders:
    """
    Calls Qt's 'QHttpHeaders QNetworkCacheMetaData::headers() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnetworkcachemetadata.html#headers

    Returns
    -------

    QHttpHeaders
      A new cute QHttpHeaders around the copy Qt gave back. Python owns it.
    """
    #  QHttpHeaders QNetworkCacheMetaData::headers() const
    address = self.uglySide.call(
        'ritual_ZNK21QNetworkCacheMetaData7headersEv',
    )
    from . import QHttpHeaders
    return QHttpHeaders._cuteOwning(address)

  def lastModified(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime QNetworkCacheMetaData::lastModified() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#lastModified

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QNetworkCacheMetaData::lastModified() const
    address = self.uglySide.call(
        'ritual_ZNK21QNetworkCacheMetaData12lastModifiedEv',
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteOwning(address)

  def expirationDate(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime QNetworkCacheMetaData::expirationDate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#expirationDate

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QNetworkCacheMetaData::expirationDate() const
    address = self.uglySide.call(
        'ritual_ZNK21QNetworkCacheMetaData14expirationDateEv',
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteOwning(address)

  def saveToDisk(self) -> bool:
    """
    Calls Qt's 'bool QNetworkCacheMetaData::saveToDisk() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#saveToDisk
    """
    #  bool QNetworkCacheMetaData::saveToDisk() const
    return self.uglySide.call(
        'ritual_ZNK21QNetworkCacheMetaData10saveToDiskEv',
    )

  def attributes(self) -> QHash[QNetworkRequest.Attribute, QVariant]:
    """
    Calls Qt's 'AttributesMap QNetworkCacheMetaData::attributes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#attributes

    Returns
    -------

    QHash[QNetworkRequest.Attribute, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  AttributesMap QNetworkCacheMetaData::attributes() const
    address = self.uglySide.call(
        'ritual_ZNK21QNetworkCacheMetaData10attributesEv',
    )
    from ..QtCore import QVariant
    return QHash[QNetworkRequest.Attribute, QVariant]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QUrl)
  def setUrl(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QNetworkCacheMetaData::setUrl(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qnetworkcachemetadata.html#setUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QNetworkCacheMetaData::setUrl(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN21QNetworkCacheMetaData6setUrlERK4QUrl',
        self._valueOf(url),
    )

  @overload(QHttpHeaders)
  def setHeaders(self, headers: QHttpHeaders) -> None:
    """
    Calls Qt's 'void QNetworkCacheMetaData::setHeaders(const QHttpHeaders
    &headers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#setHeaders

    Parameters
    ----------

    headers : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.
    """
    #  void QNetworkCacheMetaData::setHeaders(const QHttpHeaders &headers)
    self.uglySide.call(
        'ritual_ZN21QNetworkCacheMetaData10setHeadersERK12QHttpHeaders',
        self._valueOf(headers),
    )

  @overload(QDateTime)
  def setLastModified(self, dateTime: QDateTime) -> None:
    """
    Calls Qt's 'void QNetworkCacheMetaData::setLastModified(const QDateTime
    &dateTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#setLastModified

    Parameters
    ----------

    dateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  void QNetworkCacheMetaData::setLastModified(const QDateTime &dateTime)
    self.uglySide.call(
        'ritual_ZN21QNetworkCacheMetaData15setLastModifiedERK9QDateTime',
        self._valueOf(dateTime),
    )

  @overload(QDateTime)
  def setExpirationDate(self, dateTime: QDateTime) -> None:
    """
    Calls Qt's 'void QNetworkCacheMetaData::setExpirationDate(const QDateTime
    &dateTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#setExpirationDate

    Parameters
    ----------

    dateTime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  void QNetworkCacheMetaData::setExpirationDate(const QDateTime
    #      &dateTime)
    self.uglySide.call(
        'ritual_ZN21QNetworkCacheMetaData17setExpirationDateERK9QDateTime',
        self._valueOf(dateTime),
    )

  @overload(bool)
  def setSaveToDisk(self, allow: bool) -> None:
    """
    Calls Qt's 'void QNetworkCacheMetaData::setSaveToDisk(bool allow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#setSaveToDisk

    Parameters
    ----------

    allow : bool
      Passed on as it is.
    """
    #  void QNetworkCacheMetaData::setSaveToDisk(bool allow)
    self.uglySide.call(
        'ritual_ZN21QNetworkCacheMetaData13setSaveToDiskEb', allow,
    )

  @overload(QHash[QNetworkRequest.Attribute, QVariant])
  def setAttributes(
      self,
      attributes: QHash[QNetworkRequest.Attribute, QVariant],
  ) -> None:
    """
    Calls Qt's 'void QNetworkCacheMetaData::setAttributes(const AttributesMap
    &attributes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#setAttributes

    Parameters
    ----------

    attributes : QHash[QNetworkRequest.Attribute, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QNetworkCacheMetaData::setAttributes(const AttributesMap
    #      &attributes)
    self.uglySide.call(
        'ritual_ZN21QNetworkCacheMetaData13setAttributesERK5QHashIN15QNetwo'
        'rkRequest9AttributeE8QVariantE',
        self._valueOf(attributes),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNetworkCacheMetaData:
    """
    Gives a new QNetworkCacheMetaData made by Qt's copy constructor: a C++
    QNetworkCacheMetaData of its own, which Python owns, holding what this
    one holds.
    """
    return QNetworkCacheMetaData(self)

  def __deepcopy__(self, memo: dict) -> QNetworkCacheMetaData:
    """As '__copy__': C++ copies a QNetworkCacheMetaData whole."""
    return QNetworkCacheMetaData(self)

  @overload(THIS)
  def __eq__(self, other: QNetworkCacheMetaData) -> bool:
    """
    Calls Qt's 'bool QNetworkCacheMetaData::operator==(const
    QNetworkCacheMetaData &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#operator==

    Parameters
    ----------

    other : QNetworkCacheMetaData
      Passed on as a value: Qt reads the C++ QNetworkCacheMetaData, which
      stays Python's own.
    """
    #  bool QNetworkCacheMetaData::operator==(const QNetworkCacheMetaData
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK21QNetworkCacheMetaDataeqERKS_', self._valueOf(other),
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
  def __ne__(self, other: QNetworkCacheMetaData) -> bool:
    """
    Calls Qt's 'bool QNetworkCacheMetaData::operator!=(const
    QNetworkCacheMetaData &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#operator!=

    Parameters
    ----------

    other : QNetworkCacheMetaData
      Passed on as a value: Qt reads the C++ QNetworkCacheMetaData, which
      stays Python's own.
    """
    #  bool QNetworkCacheMetaData::operator!=(const QNetworkCacheMetaData
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK21QNetworkCacheMetaDataneERKS_', self._valueOf(other),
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
    Notes what was given, for Qt's
    'QNetworkCacheMetaData::QNetworkCacheMetaData()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#QNetworkCacheMetaData
    """
    #  QNetworkCacheMetaData::QNetworkCacheMetaData()
    self._noteCreation(QNetworkCacheMetaData, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN21QNetworkCacheMetaDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QNetworkCacheMetaData) -> None:
    """
    Calls Qt's 'QNetworkCacheMetaData::QNetworkCacheMetaData(const
    QNetworkCacheMetaData &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#QNetworkCacheMetaData

    Parameters
    ----------

    other : QNetworkCacheMetaData
      Passed on as a value: Qt reads the C++ QNetworkCacheMetaData, which
      stays Python's own.
    """
    #  QNetworkCacheMetaData::QNetworkCacheMetaData(const
    #      QNetworkCacheMetaData &other)
    self._noteCreation(QNetworkCacheMetaData, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN21QNetworkCacheMetaDataC1ERKS_',
        self._valueOf(other),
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
  def swap(self, other: QNetworkCacheMetaData) -> None:
    """
    Calls Qt's 'void QNetworkCacheMetaData::swap(QNetworkCacheMetaData
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qnetworkcachemetadata.html#swap

    Parameters
    ----------

    other : QNetworkCacheMetaData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QNetworkCacheMetaData::swap(QNetworkCacheMetaData &other)
    self.uglySide.call(
        'ritual_ZN21QNetworkCacheMetaData4swapERS_', self._addressOf(other),
    )

  def rawHeaders(self) -> List[Tuple[QByteArray, QByteArray]]:
    """
    Gives the headers as pairs, each name with its value, in their order,
    as Qt's 'RawHeaderList QNetworkCacheMetaData::rawHeaders() const'
    gives them, 'RawHeaderList' being 'QList<std::pair<QByteArray,
    QByteArray>>': the names in lower case, and the values of a name given
    more than once joined into one, with ', ' between them, as Qt keeps
    them. Written by hand: a list of std::pair has no cute class, so a
    ritual written by hand gives the pairs as one QByteArrayList, each name
    followed by its value, which Python pairs up again, as
    'QHttpHeaders.toListOfPairs' does.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#rawHeaders

    Returns
    -------

    List[Tuple[QByteArray, QByteArray]]
      A list of Python, of one tuple for each pair: the name and the
      value, each a new cute QByteArray Python owns.
    """
    #  RawHeaderList QNetworkCacheMetaData::rawHeaders() const
    from ..QtCore import QByteArrayList
    address = self.uglySide.call('ritual_cute_cache_meta_data_raw_headers')
    flat = list(QByteArrayList._cuteOwning(address))
    return list(zip(flat[0::2], flat[1::2]))

  @overload(object)
  def setRawHeaders(self, headers: Iterable[Sequence[QByteArray]]) -> None:
    """
    Sets the headers to the pairs given, each name with its value, in
    their order, as Qt's 'void QNetworkCacheMetaData::setRawHeaders(const
    RawHeaderList &headers)' does, 'RawHeaderList' being
    'QList<std::pair<QByteArray, QByteArray>>':
    'metaData.setRawHeaders([(b"Content-Type", b"text/plain")])'. Written
    by hand: a list of std::pair has no cute class, so the pairs go to a
    ritual written by hand as one QByteArrayList, each name followed by
    its value, of which it makes Qt's list of pairs, as
    'QHttpHeaders.fromListOfPairs' does.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkcachemetadata.html#setRawHeaders

    Parameters
    ----------

    headers : Iterable[Sequence[QByteArray]]
      The pairs: any iterable, of which each element is any sequence of
      two, a name and its value, as a tuple or a list. Each is a
      QByteArray, or bytes or a bytearray, of which a QByteArray is made
      as C++ makes one of the text it is given. What Qt makes of a pair it
      refuses, as one whose name holds a space, is as in C++: Qt leaves it
      out, saying so in its log.

    Raises
    ------

    TypeError
      'headers' is no iterable; or an element is no sequence of two (a
      str or bytes included, which C++ takes for no pair); or a name or a
      value is neither a QByteArray nor bytes nor a bytearray. Nothing
      reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from collections.abc import Sequence as SequenceType
    from ..QtCore import QByteArray, QByteArrayList
    try:
      pairs = iter(headers)
    except TypeError as typeError:
      infoSpec = """Qt's 'QNetworkCacheMetaData::setRawHeaders' takes a
      list of pairs of byte arrays, and a '%s' is none."""
      info = infoSpec % type(headers).__name__
      raise TypeError(' '.join(info.split())) from typeError
    flat = []
    for index, pair in enumerate(pairs):
      if isinstance(pair, (str, bytes, bytearray)) or not isinstance(
          pair, SequenceType) or len(pair) != 2:
        infoSpec = """Qt's 'QNetworkCacheMetaData::setRawHeaders' takes
        pairs, each a sequence of a name and its value: %r, at place %d,
        is none."""
        raise TypeError(' '.join((infoSpec % (pair, index)).split()))
      for one in pair:
        if isinstance(one, (bytes, bytearray)):
          one = QByteArray(bytes(one))
        if not isinstance(one, QByteArray):
          infoSpec = """Qt's 'QNetworkCacheMetaData::setRawHeaders' takes
          a name and a value as a QByteArray, bytes or a bytearray, not a
          '%s', at place %d."""
          info = infoSpec % (type(one).__name__, index)
          raise TypeError(' '.join(info.split()))
        flat.append(one)
    #  Held by a name until the ritual has run: a list made in the call
    #  would go, and take its C++ list with it, before Qt reads it.
    arrays = QByteArrayList(flat)
    #  void QNetworkCacheMetaData::setRawHeaders(const RawHeaderList
    #      &headers)
    self.uglySide.call(
        'ritual_cute_cache_meta_data_set_raw_headers',
        self._valueOf(arrays),
    )
