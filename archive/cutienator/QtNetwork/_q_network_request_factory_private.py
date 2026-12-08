"""
QNetworkRequestFactoryPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkrequestfactory_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QNetworkRequestFactoryPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QHash, QSharedData
from . import QNetworkRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']


class QNetworkRequestFactoryPrivate(QSharedData):
  """
  The cute side of Qt's QNetworkRequestFactoryPrivate: a plain Python object
  standing in front of one C++ QNetworkRequestFactoryPrivate.

  It is built on the cute 'QSharedData', as Qt's
  QNetworkRequestFactoryPrivate is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a QNetworkRequestFactoryPrivate around as a copy, so every C++
  QNetworkRequestFactoryPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QNetworkRequestFactoryPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'newRequest'. It can be made
  from Python, in 3 ways; see '__init__'. The data members of Qt's
  QNetworkRequestFactoryPrivate that Python can read are attributes, 10 in
  all: 'sslConfig', 'baseUrl', 'headers', 'bearerToken', 'userName',
  'password', 'queryParameters', 'priority', 'transferTimeout', 'attributes';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNetworkRequestFactoryPrivate::~QNetworkRequestFactoryPrivate()':
    the destructor: Python removes its C++ QNetworkRequestFactoryPrivate by
    it, and has no other use for it.
  - Qt's 'writes the data member std::chrono::milliseconds
    QNetworkRequestFactoryPrivate::transferTimeout': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 6 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QNetworkRequestFactoryPrivate is created at the first use, not by
    'QNetworkRequestFactoryPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNetworkRequestFactoryPrivate back gives a copy the
    ritual made for Python, in a new cute QNetworkRequestFactoryPrivate.
  - Each name of Qt's QNetworkRequestFactoryPrivate that has no cute function
    yet, 'requestUrl', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkRequestFactoryPrivate'

  #  Qt's '~QNetworkRequestFactoryPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QNetworkRequestFactoryPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QNetworkRequestFactoryPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNetworkRequestFactoryPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  sslConfig = Field()
  baseUrl = Field()
  headers = Field()
  bearerToken = Field()
  userName = Field()
  password = Field()
  queryParameters = Field()
  priority = Field()
  transferTimeout = Field()
  attributes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sslConfig.GET
  def _getSslConfig(self) -> QSslConfiguration:
    """
    Reads Qt's data member 'QSslConfiguration
    QNetworkRequestFactoryPrivate::sslConfig' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QNetworkRequestFactoryPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSslConfiguration
    #      QNetworkRequestFactoryPrivate::sslConfig
    address = self.uglySide.call(
        'ritual_get_29QNetworkRequestFactoryPrivate9sslConfig',
    )
    from . import QSslConfiguration
    return QSslConfiguration._cuteInside(address, self)

  @baseUrl.GET
  def _getBaseUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QNetworkRequestFactoryPrivate::baseUrl' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QNetworkRequestFactoryPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QUrl QNetworkRequestFactoryPrivate::baseUrl
    address = self.uglySide.call(
        'ritual_get_29QNetworkRequestFactoryPrivate7baseUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @headers.GET
  def _getHeaders(self) -> QHttpHeaders:
    """
    Reads Qt's data member 'QHttpHeaders
    QNetworkRequestFactoryPrivate::headers' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QNetworkRequestFactoryPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHttpHeaders
    #      QNetworkRequestFactoryPrivate::headers
    address = self.uglySide.call(
        'ritual_get_29QNetworkRequestFactoryPrivate7headers',
    )
    from . import QHttpHeaders
    return QHttpHeaders._cuteInside(address, self)

  @bearerToken.GET
  def _getBearerToken(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QNetworkRequestFactoryPrivate::bearerToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QNetworkRequestFactoryPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QNetworkRequestFactoryPrivate::bearerToken
    address = self.uglySide.call(
        'ritual_get_29QNetworkRequestFactoryPrivate11bearerToken',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @userName.GET
  def _getUserName(self) -> str:
    """
    Reads Qt's data member 'QString QNetworkRequestFactoryPrivate::userName'.
    """
    #  reads the data member QString QNetworkRequestFactoryPrivate::userName
    return self.uglySide.call(
        'ritual_get_29QNetworkRequestFactoryPrivate8userName',
    )

  @password.GET
  def _getPassword(self) -> str:
    """
    Reads Qt's data member 'QString QNetworkRequestFactoryPrivate::password'.
    """
    #  reads the data member QString QNetworkRequestFactoryPrivate::password
    return self.uglySide.call(
        'ritual_get_29QNetworkRequestFactoryPrivate8password',
    )

  @queryParameters.GET
  def _getQueryParameters(self) -> QUrlQuery:
    """
    Reads Qt's data member 'QUrlQuery
    QNetworkRequestFactoryPrivate::queryParameters' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QNetworkRequestFactoryPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QUrlQuery
    #      QNetworkRequestFactoryPrivate::queryParameters
    address = self.uglySide.call(
        'ritual_get_29QNetworkRequestFactoryPrivate15queryParameters',
    )
    from ..QtCore import QUrlQuery
    return QUrlQuery._cuteInside(address, self)

  @priority.GET
  def _getPriority(self) -> QNetworkRequest.Priority:
    """
    Reads Qt's data member 'QNetworkRequest::Priority
    QNetworkRequestFactoryPrivate::priority'.
    """
    #  reads the data member QNetworkRequest::Priority
    #      QNetworkRequestFactoryPrivate::priority
    return QNetworkRequest.Priority(self.uglySide.call(
        'ritual_get_29QNetworkRequestFactoryPrivate8priority',
    ))

  @transferTimeout.GET
  def _getTransferTimeout(self) -> int:
    """
    Reads Qt's data member 'std::chrono::milliseconds
    QNetworkRequestFactoryPrivate::transferTimeout'.
    """
    #  reads the data member std::chrono::milliseconds
    #      QNetworkRequestFactoryPrivate::transferTimeout
    return self.uglySide.call(
        'ritual_get_29QNetworkRequestFactoryPrivate15transferTimeout',
    )

  @attributes.GET
  def _getAttributes(self) -> QHash[QNetworkRequest.Attribute, QVariant]:
    """
    Reads Qt's data member 'QHash<QNetworkRequest::Attribute, QVariant>
    QNetworkRequestFactoryPrivate::attributes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QNetworkRequestFactoryPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHash<QNetworkRequest::Attribute, QVariant>
    #      QNetworkRequestFactoryPrivate::attributes
    address = self.uglySide.call(
        'ritual_get_29QNetworkRequestFactoryPrivate10attributes',
    )
    from ..QtCore import QVariant
    return QHash[QNetworkRequest.Attribute, QVariant]._cuteInside(address, self)

  @overload(QUrl)
  def newRequest(self, url: QUrl) -> QNetworkRequest:
    """
    Calls Qt's 'QNetworkRequest
    QNetworkRequestFactoryPrivate::newRequest(const QUrl &url) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkrequestfactoryprivate.html#newRequest

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    QNetworkRequest
      A new cute QNetworkRequest around the copy Qt gave back. Python owns
      it.
    """
    #  QNetworkRequest QNetworkRequestFactoryPrivate::newRequest(const QUrl
    #      &url) const
    address = self.uglySide.call(
        'ritual_ZNK29QNetworkRequestFactoryPrivate10newRequestERK4QUrl',
        self._valueOf(url),
    )
    return QNetworkRequest._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sslConfig.SET
  def _setSslConfig(self, value: QSslConfiguration) -> None:
    """
    Writes Qt's data member 'QSslConfiguration
    QNetworkRequestFactoryPrivate::sslConfig'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSslConfiguration
    if not isinstance(value, QSslConfiguration):
      raise TypeException('sslConfig', value, QSslConfiguration)
    #  writes the data member QSslConfiguration
    #      QNetworkRequestFactoryPrivate::sslConfig
    self.uglySide.call(
        'ritual_set_29QNetworkRequestFactoryPrivate9sslConfig',
        self._valueOf(value),
    )

  @baseUrl.SET
  def _setBaseUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QNetworkRequestFactoryPrivate::baseUrl'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('baseUrl', value, QUrl)
    #  writes the data member QUrl QNetworkRequestFactoryPrivate::baseUrl
    self.uglySide.call(
        'ritual_set_29QNetworkRequestFactoryPrivate7baseUrl',
        self._valueOf(value),
    )

  @headers.SET
  def _setHeaders(self, value: QHttpHeaders) -> None:
    """
    Writes Qt's data member 'QHttpHeaders
    QNetworkRequestFactoryPrivate::headers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QHttpHeaders
    if not isinstance(value, QHttpHeaders):
      raise TypeException('headers', value, QHttpHeaders)
    #  writes the data member QHttpHeaders
    #      QNetworkRequestFactoryPrivate::headers
    self.uglySide.call(
        'ritual_set_29QNetworkRequestFactoryPrivate7headers',
        self._valueOf(value),
    )

  @bearerToken.SET
  def _setBearerToken(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QNetworkRequestFactoryPrivate::bearerToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('bearerToken', value, QByteArray)
    #  writes the data member QByteArray
    #      QNetworkRequestFactoryPrivate::bearerToken
    self.uglySide.call(
        'ritual_set_29QNetworkRequestFactoryPrivate11bearerToken',
        self._valueOf(value),
    )

  @userName.SET
  def _setUserName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QNetworkRequestFactoryPrivate::userName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('userName', value, str)
    #  writes the data member QString QNetworkRequestFactoryPrivate::userName
    self.uglySide.call(
        'ritual_set_29QNetworkRequestFactoryPrivate8userName', value,
    )

  @password.SET
  def _setPassword(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QNetworkRequestFactoryPrivate::password'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('password', value, str)
    #  writes the data member QString QNetworkRequestFactoryPrivate::password
    self.uglySide.call(
        'ritual_set_29QNetworkRequestFactoryPrivate8password', value,
    )

  @queryParameters.SET
  def _setQueryParameters(self, value: QUrlQuery) -> None:
    """
    Writes Qt's data member 'QUrlQuery
    QNetworkRequestFactoryPrivate::queryParameters'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrlQuery
    if not isinstance(value, QUrlQuery):
      raise TypeException('queryParameters', value, QUrlQuery)
    #  writes the data member QUrlQuery
    #      QNetworkRequestFactoryPrivate::queryParameters
    self.uglySide.call(
        'ritual_set_29QNetworkRequestFactoryPrivate15queryParameters',
        self._valueOf(value),
    )

  @priority.SET
  def _setPriority(self, value: QNetworkRequest.Priority) -> None:
    """
    Writes Qt's data member 'QNetworkRequest::Priority
    QNetworkRequestFactoryPrivate::priority'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QNetworkRequest.Priority):
      raise TypeException('priority', value, QNetworkRequest.Priority)
    #  writes the data member QNetworkRequest::Priority
    #      QNetworkRequestFactoryPrivate::priority
    self.uglySide.call(
        'ritual_set_29QNetworkRequestFactoryPrivate8priority', value.value,
    )

  @attributes.SET
  def _setAttributes(
      self,
      value: QHash[QNetworkRequest.Attribute, QVariant],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QNetworkRequest::Attribute, QVariant>
    QNetworkRequestFactoryPrivate::attributes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QHash[QNetworkRequest.Attribute, QVariant](value)
    if not isinstance(value, QHash[QNetworkRequest.Attribute, QVariant]):
      raise TypeException(
          'attributes', value, QHash[QNetworkRequest.Attribute, QVariant])
    #  writes the data member QHash<QNetworkRequest::Attribute, QVariant>
    #      QNetworkRequestFactoryPrivate::attributes
    self.uglySide.call(
        'ritual_set_29QNetworkRequestFactoryPrivate10attributes',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNetworkRequestFactoryPrivate:
    """
    Gives a new QNetworkRequestFactoryPrivate made by Qt's copy constructor:
    a C++ QNetworkRequestFactoryPrivate of its own, which Python owns,
    holding what this one holds.
    """
    return QNetworkRequestFactoryPrivate(self)

  def __deepcopy__(self, memo: dict) -> QNetworkRequestFactoryPrivate:
    """As '__copy__': C++ copies a QNetworkRequestFactoryPrivate whole."""
    return QNetworkRequestFactoryPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QNetworkRequestFactoryPrivate::QNetworkRequestFactoryPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkrequestfactoryprivate.html
    """
    #  QNetworkRequestFactoryPrivate::QNetworkRequestFactoryPrivate()
    self._noteCreation(
        QNetworkRequestFactoryPrivate, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN29QNetworkRequestFactoryPrivateC1Ev',
        ))

  @overload(QUrl)
  def __init__(self, baseUrl: QUrl) -> None:
    """
    Notes what was given, for Qt's
    'QNetworkRequestFactoryPrivate::QNetworkRequestFactoryPrivate(const QUrl
    &baseUrl)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkrequestfactoryprivate.html

    Parameters
    ----------

    baseUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  QNetworkRequestFactoryPrivate::QNetworkRequestFactoryPrivate(const
    #      QUrl &baseUrl)
    self._noteCreation(
        QNetworkRequestFactoryPrivate, lambda: Rituals.callFrom(
            'QtNetwork',
            'ritual_ZN29QNetworkRequestFactoryPrivateC1ERK4QUrl',
            self._valueOf(baseUrl),
        ))

  @overload(THIS)
  def __init__(self, other: QNetworkRequestFactoryPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QNetworkRequestFactoryPrivate::QNetworkRequestFactoryPrivate(const
    QNetworkRequestFactoryPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkrequestfactoryprivate.html

    Parameters
    ----------

    other : QNetworkRequestFactoryPrivate
      Passed on as a value: Qt reads the C++ QNetworkRequestFactoryPrivate,
      which stays Python's own.
    """
    #  QNetworkRequestFactoryPrivate::QNetworkRequestFactoryPrivate(const
    #      QNetworkRequestFactoryPrivate &other)
    self._noteCreation(
        QNetworkRequestFactoryPrivate, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN29QNetworkRequestFactoryPrivateC1ERKS_',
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

  @staticmethod
  def requestUrl(*__, **_) -> Never:
    """
    Qt's 'QUrl QNetworkRequestFactoryPrivate::requestUrl(const QString *path,
    const QUrlQuery *query) const': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'lcQrequestfactory'.
    """
    raise NotImplementedError(
        "'QNetworkRequestFactoryPrivate.requestUrl' has no cute function "
        "yet. Qt's 'QUrl QNetworkRequestFactoryPrivate::requestUrl(const "
        "QString *path, const QUrlQuery *query) const': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'lcQrequestfactory'.")
