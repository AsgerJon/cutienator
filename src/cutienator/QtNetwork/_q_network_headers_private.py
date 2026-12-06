"""
QNetworkHeadersPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkrequest_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QNetworkHeadersPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList
from . import QNetworkRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QByteArrayView, QDateTime, QVariant
  from . import QHttpHeaders, QNetworkCookie
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QDateTime = WAIT['QDateTime']
  QHttpHeaders = WAIT['QHttpHeaders']
  QNetworkCookie = WAIT['QNetworkCookie']
  QVariant = WAIT['QVariant']


class QNetworkHeadersPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNetworkHeadersPrivate: a plain Python object
  standing in front of one C++ QNetworkHeadersPrivate.

  C++ hands a QNetworkHeadersPrivate around as a copy, so every C++
  QNetworkHeadersPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QNetworkHeadersPrivate that has a ritual and that
  Python can call so far, 14 names in all: 'rawHeadersKeys', 'rawHeader',
  'setRawHeader', 'setCookedHeader', 'headers', 'setHeaders', 'clearHeaders',
  'fromHttpDate', 'toHttpDate', 'toInt', 'fromCookieList',
  'invalidateHeaderCache', 'setCookedFromHttp', 'parseAndSetHeader'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QNetworkHeadersPrivate that Python can read are attributes, 3 in all:
  'httpHeaders', 'attributes', 'originatingObject'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const RawHeadersList &QNetworkHeadersPrivate::allRawHeaders()
    const': gives 'QList<std::pair<QByteArray, QByteArray>>', which has no
    cute class yet.
  - Qt's 'void QNetworkHeadersPrivate::setHeaders(QHttpHeaders
    &&newHeaders)': takes a type Python has no way to hand over yet.
  - Qt's 'std::optional<NetworkCookieList>
    QNetworkHeadersPrivate::toSetCookieList(const QList<QByteArray>
    &values)': gives a type Python has no way to take yet.
  - Qt's 'std::optional<NetworkCookieList>
    QNetworkHeadersPrivate::toCookieList(const QList<QByteArray> &values)':
    gives a type Python has no way to take yet.
  - Qt's 'RawHeadersList QNetworkHeadersPrivate::fromHttpToRaw(const
    QHttpHeaders &headers)': gives a type Python has no way to take yet.
  - Qt's 'QHttpHeaders QNetworkHeadersPrivate::fromRawToHttp(const
    RawHeadersList &raw)': names 'QNetworkHeadersPrivate::RawHeadersList',
    which has no cute class yet.
  - Qt's 'QNetworkHeadersPrivate::~QNetworkHeadersPrivate()': the destructor:
    Python removes its C++ QNetworkHeadersPrivate by it, and has no other use
    for it.
  - Qt's 'reads the data member CookedHeadersMap
    QNetworkHeadersPrivate::cookedHeaders': a map of
    'QHash<QNetworkRequest::KnownHeaders, QVariant>', whose class has no
    rituals of that map, so its cute class makes no kind of map of it.
  - Qt's 'writes the data member QPointer<QObject>
    QNetworkHeadersPrivate::originatingObject': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 25 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QNetworkHeadersPrivate is created at the first use, not by
    'QNetworkHeadersPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNetworkHeadersPrivate back gives a copy the ritual
    made for Python, in a new cute QNetworkHeadersPrivate.
  - Each name of Qt's QNetworkHeadersPrivate that has no cute function yet,
    'allRawHeaders', 'fromHttpToRaw', 'fromRawToHttp', 'setHeader',
    'toCookieList', 'toSetCookieList', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QByteArrayView)
  def fromHttpDate(value: QByteArrayView) -> QDateTime:
    """
    Calls Qt's 'QDateTime QNetworkHeadersPrivate::fromHttpDate(QByteArrayView
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#fromHttpDate

    Parameters
    ----------

    value : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QNetworkHeadersPrivate::fromHttpDate(QByteArrayView value)
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN22QNetworkHeadersPrivate12fromHttpDateE14QByteArrayView',
        CuteMixin._valueOf(value),
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteOwning(address)

  @staticmethod
  @overload(QDateTime)
  def toHttpDate(dt: QDateTime) -> QByteArray:
    """
    Calls Qt's 'QByteArray QNetworkHeadersPrivate::toHttpDate(const QDateTime
    &dt)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#toHttpDate

    Parameters
    ----------

    dt : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QNetworkHeadersPrivate::toHttpDate(const QDateTime &dt)
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN22QNetworkHeadersPrivate10toHttpDateERK9QDateTime',
        CuteMixin._valueOf(dt),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(QByteArrayView)
  def toInt(value: QByteArrayView) -> Optional[int]:
    """
    Calls Qt's 'std::optional<qint64>
    QNetworkHeadersPrivate::toInt(QByteArrayView value)'.

    Qt's own words: https://doc.qt.io/qt-6/qnetworkheadersprivate.html#toInt

    Parameters
    ----------

    value : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<qint64> QNetworkHeadersPrivate::toInt(QByteArrayView
    #      value)
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN22QNetworkHeadersPrivate5toIntE14QByteArrayView',
        CuteMixin._valueOf(value),
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  @staticmethod
  @overload(QList[QNetworkCookie])
  def fromCookieList(cookies: QList[QNetworkCookie]) -> QByteArray:
    """
    Calls Qt's 'QByteArray QNetworkHeadersPrivate::fromCookieList(const
    NetworkCookieList &cookies)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#fromCookieList

    Parameters
    ----------

    cookies : QList[QNetworkCookie]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QNetworkHeadersPrivate::fromCookieList(const
    #      NetworkCookieList &cookies)
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN22QNetworkHeadersPrivate14fromCookieListERK5QListI14QNetw'
        'orkCookieE',
        CuteMixin._valueOf(cookies),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkHeadersPrivate'

  #  Qt's '~QNetworkHeadersPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QNetworkHeadersPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QNetworkHeadersPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNetworkHeadersPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  httpHeaders = Field()
  attributes = Field()
  originatingObject = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @httpHeaders.GET
  def _getHttpHeaders(self) -> QHttpHeaders:
    """
    Reads Qt's data member 'QHttpHeaders QNetworkHeadersPrivate::httpHeaders'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QNetworkHeadersPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QHttpHeaders QNetworkHeadersPrivate::httpHeaders
    address = self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_get_22QNetworkHeadersPrivate11httpHeaders',
    )
    from . import QHttpHeaders
    return QHttpHeaders._cuteInside(address, self)

  @attributes.GET
  def _getAttributes(self) -> QHash[QNetworkRequest.Attribute, QVariant]:
    """
    Reads Qt's data member 'QNetworkHeadersPrivate::AttributesMap
    QNetworkHeadersPrivate::attributes' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QNetworkHeadersPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member AttributesMap QNetworkHeadersPrivate::attributes
    address = self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_get_22QNetworkHeadersPrivate10attributes',
    )
    from ..QtCore import QVariant
    return QHash[QNetworkRequest.Attribute, QVariant]._cuteInside(address, self)

  @originatingObject.GET
  def _getOriginatingObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    QNetworkHeadersPrivate::originatingObject'.
    """
    #  reads the data member QPointer<QObject>
    #      QNetworkHeadersPrivate::originatingObject
    address = self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_get_22QNetworkHeadersPrivate17originatingObject',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def rawHeadersKeys(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray> QNetworkHeadersPrivate::rawHeadersKeys()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#rawHeadersKeys

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QNetworkHeadersPrivate::rawHeadersKeys() const
    address = self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_ZNK22QNetworkHeadersPrivate14rawHeadersKeysEv',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @overload(str)
  def rawHeader(self, headerName: str) -> QByteArray:
    """
    Calls Qt's 'QByteArray QNetworkHeadersPrivate::rawHeader(QAnyStringView
    headerName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#rawHeader

    Parameters
    ----------

    headerName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QNetworkHeadersPrivate::rawHeader(QAnyStringView
    #      headerName) const
    address = self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_ZNK22QNetworkHeadersPrivate9rawHeaderE14QAnyStringView',
        headerName,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def headers(self) -> QHttpHeaders:
    """
    Calls Qt's 'QHttpHeaders QNetworkHeadersPrivate::headers() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#headers

    Returns
    -------

    QHttpHeaders
      A new cute QHttpHeaders around the copy Qt gave back. Python owns it.
    """
    #  QHttpHeaders QNetworkHeadersPrivate::headers() const
    address = self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_ZNK22QNetworkHeadersPrivate7headersEv',
    )
    from . import QHttpHeaders
    return QHttpHeaders._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @httpHeaders.SET
  def _setHttpHeaders(self, value: QHttpHeaders) -> None:
    """
    Writes Qt's data member 'QHttpHeaders
    QNetworkHeadersPrivate::httpHeaders'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QHttpHeaders
    if not isinstance(value, QHttpHeaders):
      raise TypeException('httpHeaders', value, QHttpHeaders)
    #  writes the data member QHttpHeaders
    #      QNetworkHeadersPrivate::httpHeaders
    self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_set_22QNetworkHeadersPrivate11httpHeaders',
        self._valueOf(value),
    )

  @attributes.SET
  def _setAttributes(
      self,
      value: QHash[QNetworkRequest.Attribute, QVariant],
  ) -> None:
    """
    Writes Qt's data member 'QNetworkHeadersPrivate::AttributesMap
    QNetworkHeadersPrivate::attributes'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QHash[QNetworkRequest.Attribute, QVariant](value)
    if not isinstance(value, QHash[QNetworkRequest.Attribute, QVariant]):
      raise TypeException(
          'attributes', value, QHash[QNetworkRequest.Attribute, QVariant])
    #  writes the data member AttributesMap
    #      QNetworkHeadersPrivate::attributes
    self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_set_22QNetworkHeadersPrivate10attributes',
        self._valueOf(value),
    )

  @overload(QByteArray, QByteArray)
  def setRawHeader(self, key: QByteArray, value: QByteArray) -> None:
    """
    Calls Qt's 'void QNetworkHeadersPrivate::setRawHeader(const QByteArray
    &key, const QByteArray &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#setRawHeader

    Parameters
    ----------

    key : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    value : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QNetworkHeadersPrivate::setRawHeader(const QByteArray &key, const
    #      QByteArray &value)
    self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_ZN22QNetworkHeadersPrivate12setRawHeaderERK10QByteArrayS2_',
        self._valueOf(key), self._valueOf(value),
    )

  @overload(QNetworkRequest.KnownHeaders, QVariant)
  def setCookedHeader(
      self,
      header: QNetworkRequest.KnownHeaders,
      value: QVariant,
  ) -> None:
    """
    Calls Qt's 'void
    QNetworkHeadersPrivate::setCookedHeader(QNetworkRequest::KnownHeaders
    header, const QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#setCookedHeader

    Parameters
    ----------

    header : QNetworkRequest.KnownHeaders
      Passed on as its number.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QNetworkHeadersPrivate::setCookedHeader(QNetworkRequest::
    #      KnownHeaders header, const QVariant &value)
    self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_ZN22QNetworkHeadersPrivate15setCookedHeaderEN15QNetworkRequ'
        'est12KnownHeadersERK8QVariant',
        header.value, self._valueOf(value),
    )

  @overload(QHttpHeaders)
  def setHeaders(self, newHeaders: QHttpHeaders) -> None:
    """
    Calls Qt's 'void QNetworkHeadersPrivate::setHeaders(const QHttpHeaders
    &newHeaders)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#setHeaders

    Parameters
    ----------

    newHeaders : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.
    """
    #  void QNetworkHeadersPrivate::setHeaders(const QHttpHeaders
    #      &newHeaders)
    self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_ZN22QNetworkHeadersPrivate10setHeadersERK12QHttpHeaders',
        self._valueOf(newHeaders),
    )

  @overload(QHttpHeaders)
  def setCookedFromHttp(self, newHeaders: QHttpHeaders) -> None:
    """
    Calls Qt's 'void QNetworkHeadersPrivate::setCookedFromHttp(const
    QHttpHeaders &newHeaders)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#setCookedFromHttp

    Parameters
    ----------

    newHeaders : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.
    """
    #  void QNetworkHeadersPrivate::setCookedFromHttp(const QHttpHeaders
    #      &newHeaders)
    self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_ZN22QNetworkHeadersPrivate17setCookedFromHttpERK12QHttpHead'
        'ers',
        self._valueOf(newHeaders),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNetworkHeadersPrivate:
    """
    Gives a new QNetworkHeadersPrivate made by Qt's copy constructor: a C++
    QNetworkHeadersPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QNetworkHeadersPrivate(self)

  def __deepcopy__(self, memo: dict) -> QNetworkHeadersPrivate:
    """As '__copy__': C++ copies a QNetworkHeadersPrivate whole."""
    return QNetworkHeadersPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QNetworkHeadersPrivate::QNetworkHeadersPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#QNetworkHeadersPrivate
    """
    #  QNetworkHeadersPrivate::QNetworkHeadersPrivate()
    self._noteCreation(QNetworkHeadersPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN22QNetworkHeadersPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QNetworkHeadersPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QNetworkHeadersPrivate::QNetworkHeadersPrivate(const
    QNetworkHeadersPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#QNetworkHeadersPrivate

    Parameters
    ----------

    other : QNetworkHeadersPrivate
      Passed on as a value: Qt reads the C++ QNetworkHeadersPrivate, which
      stays Python's own.
    """
    #  QNetworkHeadersPrivate::QNetworkHeadersPrivate(const
    #      QNetworkHeadersPrivate &other)
    self._noteCreation(QNetworkHeadersPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN22QNetworkHeadersPrivateC1ERKS_',
        self._valueOf(other, 'QNetworkHeadersPrivate'),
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

  def clearHeaders(self) -> None:
    """
    Calls Qt's 'void QNetworkHeadersPrivate::clearHeaders()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#clearHeaders
    """
    #  void QNetworkHeadersPrivate::clearHeaders()
    self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_ZN22QNetworkHeadersPrivate12clearHeadersEv',
    )

  def invalidateHeaderCache(self) -> None:
    """
    Calls Qt's 'void QNetworkHeadersPrivate::invalidateHeaderCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#invalidateHeaderCache
    """
    #  void QNetworkHeadersPrivate::invalidateHeaderCache()
    self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_ZN22QNetworkHeadersPrivate21invalidateHeaderCacheEv',
    )

  @overload(QByteArrayView, QByteArrayView)
  def parseAndSetHeader(
      self,
      key: QByteArrayView,
      value: QByteArrayView,
  ) -> None:
    """
    Calls Qt's 'void QNetworkHeadersPrivate::parseAndSetHeader(QByteArrayView
    key, QByteArrayView value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#parseAndSetHeader

    Parameters
    ----------

    key : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    value : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  void QNetworkHeadersPrivate::parseAndSetHeader(QByteArrayView key,
    #      QByteArrayView value)
    self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_ZN22QNetworkHeadersPrivate17parseAndSetHeaderE14QByteArrayV'
        'iewS0_',
        self._valueOf(key), self._valueOf(value),
    )

  @overload(QNetworkRequest.KnownHeaders, QByteArrayView)
  def parseAndSetHeader(
      self,
      key: QNetworkRequest.KnownHeaders,
      value: QByteArrayView,
  ) -> None:
    """
    Calls Qt's 'void
    QNetworkHeadersPrivate::parseAndSetHeader(QNetworkRequest::KnownHeaders
    key, QByteArrayView value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkheadersprivate.html#parseAndSetHeader

    Parameters
    ----------

    key : QNetworkRequest.KnownHeaders
      Passed on as its number.

    value : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  void QNetworkHeadersPrivate::parseAndSetHeader(QNetworkRequest::
    #      KnownHeaders key, QByteArrayView value)
    self._callAs(
        'QNetworkHeadersPrivate',
        'ritual_ZN22QNetworkHeadersPrivate17parseAndSetHeaderEN15QNetworkRe'
        'quest12KnownHeadersE14QByteArrayView',
        key.value, self._valueOf(value),
    )

  @staticmethod
  def allRawHeaders(*__, **_) -> Never:
    """
    Qt's 'const RawHeadersList &QNetworkHeadersPrivate::allRawHeaders()
    const': gives 'QList<std::pair<QByteArray, QByteArray>>', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QNetworkHeadersPrivate.allRawHeaders' has no cute function yet. "
        "Qt's 'const RawHeadersList "
        "&QNetworkHeadersPrivate::allRawHeaders() const': gives "
        "'QList<std::pair<QByteArray, QByteArray>>', which has no cute "
        "class yet.")

  @staticmethod
  def fromHttpToRaw(*__, **_) -> Never:
    """
    Qt's 'RawHeadersList QNetworkHeadersPrivate::fromHttpToRaw(const
    QHttpHeaders &headers)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QNetworkHeadersPrivate.fromHttpToRaw' has no cute function yet. "
        "Qt's 'RawHeadersList QNetworkHeadersPrivate::fromHttpToRaw(const "
        "QHttpHeaders &headers)': gives a type Python has no way to take "
        "yet.")

  @staticmethod
  def fromRawToHttp(*__, **_) -> Never:
    """
    Qt's 'QHttpHeaders QNetworkHeadersPrivate::fromRawToHttp(const
    RawHeadersList &raw)': names 'QNetworkHeadersPrivate::RawHeadersList',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QNetworkHeadersPrivate.fromRawToHttp' has no cute function yet. "
        "Qt's 'QHttpHeaders QNetworkHeadersPrivate::fromRawToHttp(const "
        "RawHeadersList &raw)': names "
        "'QNetworkHeadersPrivate::RawHeadersList', which has no cute class "
        "yet.")

  @staticmethod
  def setHeader(*__, **_) -> Never:
    """
    Qt's 'void
    QNetworkHeadersPrivate::setHeader(QHttpHeaders::WellKnownHeader name,
    QByteArrayView value)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: use of undeclared
    identifier 'toKnownHeader'; did you mean 'toWellKnownHeader'?.
    """
    raise NotImplementedError(
        "'QNetworkHeadersPrivate.setHeader' has no cute function yet. Qt's "
        "'void "
        "QNetworkHeadersPrivate::setHeader(QHttpHeaders::WellKnownHeader "
        "name, QByteArrayView value)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'toKnownHeader'; did you mean "
        "'toWellKnownHeader'?.")

  @staticmethod
  def toCookieList(*__, **_) -> Never:
    """
    Qt's 'std::optional<NetworkCookieList>
    QNetworkHeadersPrivate::toCookieList(const QList<QByteArray> &values)':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QNetworkHeadersPrivate.toCookieList' has no cute function yet. "
        "Qt's 'std::optional<NetworkCookieList> "
        "QNetworkHeadersPrivate::toCookieList(const QList<QByteArray> "
        "&values)': gives a type Python has no way to take yet.")

  @staticmethod
  def toSetCookieList(*__, **_) -> Never:
    """
    Qt's 'std::optional<NetworkCookieList>
    QNetworkHeadersPrivate::toSetCookieList(const QList<QByteArray>
    &values)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QNetworkHeadersPrivate.toSetCookieList' has no cute function yet. "
        "Qt's 'std::optional<NetworkCookieList> "
        "QNetworkHeadersPrivate::toSetCookieList(const QList<QByteArray> "
        "&values)': gives a type Python has no way to take yet.")
