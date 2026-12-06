"""
QAbstractOAuthPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetworkAuth/6.12.0/QtNetworkAuth/private/qabstractoauth_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAbstractOAuthPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QMap, QMultiMap, QObjectPrivate
from . import QAbstractOAuth

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QUrl, QUrlQuery, QVariant
  from ..QtNetwork import QNetworkAccessManager, QNetworkRequest
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QNetworkAccessManager = WAIT['QNetworkAccessManager']
  QNetworkRequest = WAIT['QNetworkRequest']
  QUrl = WAIT['QUrl']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractOAuthPrivate(QObjectPrivate):
  """
  The cute side of Qt's QAbstractOAuthPrivate: a plain Python object standing
  in front of one C++ QAbstractOAuthPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QAbstractOAuthPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractOAuthPrivate that has a ritual and that
  Python can call so far, 8 names in all: 'q_func', 'networkAccessManager',
  'setStatus', 'generateRandomBase64String', 'setExtraTokens',
  'convertParameters', 'addContentTypeHeaders', 'createQuery'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QAbstractOAuthPrivate that Python can read are attributes, 8 in all:
  'clientIdentifier', 'token', 'authorizationUrl', 'extraTokens', 'status',
  'replyHandler', 'networkAccessManagerPointer', 'contentType'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractOAuth *QAbstractOAuthPrivate::q_func() const': takes
    in Python what 'QAbstractOAuth *QAbstractOAuthPrivate::q_func()' takes.
  - Qt's 'QAbstractOAuthPrivate::~QAbstractOAuthPrivate()': the destructor:
    Python never removes a C++ QAbstractOAuthPrivate.
  - Qt's 'writes the data member QPointer<QAbstractOAuthReplyHandler>
    QAbstractOAuthPrivate::replyHandler': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QPointer<QNetworkAccessManager>
    QAbstractOAuthPrivate::networkAccessManagerPointer': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QAbstractOAuthPrivate is created at the first use, not by
    'QAbstractOAuthPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractOAuthPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def generateRandomBase64String(length: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QAbstractOAuthPrivate::generateRandomBase64String(quint8 length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauthprivate.html

    Parameters
    ----------

    length : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QAbstractOAuthPrivate::generateRandomBase64String(quint8
    #      length)
    address = Rituals.callFrom(
        'QtNetworkAuth',
        'ritual_ZN21QAbstractOAuthPrivate26generateRandomBase64StringEh',
        length,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  @overload(QMultiMap[str, QVariant])
  def createQuery(parameters: QMultiMap[str, QVariant]) -> QUrlQuery:
    """
    Calls Qt's 'QUrlQuery QAbstractOAuthPrivate::createQuery(const
    QMultiMap<QString, QVariant> &parameters)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauthprivate.html#createQuery

    Parameters
    ----------

    parameters : QMultiMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    QUrlQuery
      A new cute QUrlQuery around the copy Qt gave back. Python owns it.
    """
    #  QUrlQuery QAbstractOAuthPrivate::createQuery(const QMultiMap<QString,
    #      QVariant> &parameters)
    address = Rituals.callFrom(
        'QtNetworkAuth',
        'ritual_ZN21QAbstractOAuthPrivate11createQueryERK9QMultiMapI7QStrin'
        'g8QVariantE',
        CuteMixin._valueOf(parameters),
    )
    from ..QtCore import QUrlQuery
    return QUrlQuery._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractOAuthPrivate'

  #  A C++ QAbstractOAuthPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractOAuthPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractOAuthPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  clientIdentifier = Field()
  token = Field()
  authorizationUrl = Field()
  extraTokens = Field()
  status = Field()
  replyHandler = Field()
  networkAccessManagerPointer = Field()
  contentType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clientIdentifier.GET
  def _getClientIdentifier(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractOAuthPrivate::clientIdentifier'.
    """
    #  reads the data member QString QAbstractOAuthPrivate::clientIdentifier
    return self.uglySide.call(
        'ritual_get_21QAbstractOAuthPrivate16clientIdentifier',
    )

  @token.GET
  def _getToken(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractOAuthPrivate::token'.
    """
    #  reads the data member QString QAbstractOAuthPrivate::token
    return self.uglySide.call('ritual_get_21QAbstractOAuthPrivate5token')

  @authorizationUrl.GET
  def _getAuthorizationUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QAbstractOAuthPrivate::authorizationUrl' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractOAuthPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QUrl QAbstractOAuthPrivate::authorizationUrl
    address = self.uglySide.call(
        'ritual_get_21QAbstractOAuthPrivate16authorizationUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @extraTokens.GET
  def _getExtraTokens(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap QAbstractOAuthPrivate::extraTokens'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractOAuthPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariantMap QAbstractOAuthPrivate::extraTokens
    address = self.uglySide.call(
        'ritual_get_21QAbstractOAuthPrivate11extraTokens',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  @status.GET
  def _getStatus(self) -> QAbstractOAuth.Status:
    """
    Reads Qt's data member 'QAbstractOAuth::Status
    QAbstractOAuthPrivate::status'.
    """
    #  reads the data member QAbstractOAuth::Status
    #      QAbstractOAuthPrivate::status
    return QAbstractOAuth.Status(self.uglySide.call(
        'ritual_get_21QAbstractOAuthPrivate6status',
    ))

  @replyHandler.GET
  def _getReplyHandler(self) -> Optional[QAbstractOAuthReplyHandler]:
    """
    Reads Qt's data member 'QPointer<QAbstractOAuthReplyHandler>
    QAbstractOAuthPrivate::replyHandler'.
    """
    #  reads the data member QPointer<QAbstractOAuthReplyHandler>
    #      QAbstractOAuthPrivate::replyHandler
    address = self.uglySide.call(
        'ritual_get_21QAbstractOAuthPrivate12replyHandler',
    )
    from . import QAbstractOAuthReplyHandler
    return QAbstractOAuthReplyHandler._cuteAt(address)

  @networkAccessManagerPointer.GET
  def _getNetworkAccessManagerPointer(
      self,
  ) -> Optional[QNetworkAccessManager]:
    """
    Reads Qt's data member 'QPointer<QNetworkAccessManager>
    QAbstractOAuthPrivate::networkAccessManagerPointer'.
    """
    #  reads the data member QPointer<QNetworkAccessManager>
    #      QAbstractOAuthPrivate::networkAccessManagerPointer
    address = self.uglySide.call(
        'ritual_get_21QAbstractOAuthPrivate27networkAccessManagerPointer',
    )
    from ..QtNetwork import QNetworkAccessManager
    return QNetworkAccessManager._cuteAt(address)

  @contentType.GET
  def _getContentType(self) -> QAbstractOAuth.ContentType:
    """
    Reads Qt's data member 'QAbstractOAuth::ContentType
    QAbstractOAuthPrivate::contentType'.
    """
    #  reads the data member QAbstractOAuth::ContentType
    #      QAbstractOAuthPrivate::contentType
    return QAbstractOAuth.ContentType(self.uglySide.call(
        'ritual_get_21QAbstractOAuthPrivate11contentType',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clientIdentifier.SET
  def _setClientIdentifier(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QAbstractOAuthPrivate::clientIdentifier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('clientIdentifier', value, str)
    #  writes the data member QString QAbstractOAuthPrivate::clientIdentifier
    self.uglySide.call(
        'ritual_set_21QAbstractOAuthPrivate16clientIdentifier', value,
    )

  @token.SET
  def _setToken(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractOAuthPrivate::token'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('token', value, str)
    #  writes the data member QString QAbstractOAuthPrivate::token
    self.uglySide.call('ritual_set_21QAbstractOAuthPrivate5token', value)

  @authorizationUrl.SET
  def _setAuthorizationUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QAbstractOAuthPrivate::authorizationUrl'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('authorizationUrl', value, QUrl)
    #  writes the data member QUrl QAbstractOAuthPrivate::authorizationUrl
    self.uglySide.call(
        'ritual_set_21QAbstractOAuthPrivate16authorizationUrl',
        self._valueOf(value),
    )

  @extraTokens.SET
  def _setExtraTokens(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap QAbstractOAuthPrivate::extraTokens'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('extraTokens', value, QMap[str, QVariant])
    #  writes the data member QVariantMap QAbstractOAuthPrivate::extraTokens
    self.uglySide.call(
        'ritual_set_21QAbstractOAuthPrivate11extraTokens',
        self._valueOf(value),
    )

  @status.SET
  def _setStatus(self, value: QAbstractOAuth.Status) -> None:
    """
    Writes Qt's data member 'QAbstractOAuth::Status
    QAbstractOAuthPrivate::status'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractOAuth.Status):
      raise TypeException('status', value, QAbstractOAuth.Status)
    #  writes the data member QAbstractOAuth::Status
    #      QAbstractOAuthPrivate::status
    self.uglySide.call(
        'ritual_set_21QAbstractOAuthPrivate6status', value.value,
    )

  @contentType.SET
  def _setContentType(self, value: QAbstractOAuth.ContentType) -> None:
    """
    Writes Qt's data member 'QAbstractOAuth::ContentType
    QAbstractOAuthPrivate::contentType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractOAuth.ContentType):
      raise TypeException('contentType', value, QAbstractOAuth.ContentType)
    #  writes the data member QAbstractOAuth::ContentType
    #      QAbstractOAuthPrivate::contentType
    self.uglySide.call(
        'ritual_set_21QAbstractOAuthPrivate11contentType', value.value,
    )

  @overload(QAbstractOAuth.Status)
  def setStatus(self, status: QAbstractOAuth.Status) -> None:
    """
    Calls Qt's 'void QAbstractOAuthPrivate::setStatus(QAbstractOAuth::Status
    status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauthprivate.html#setStatus

    Parameters
    ----------

    status : QAbstractOAuth.Status
      Passed on as its number.
    """
    #  void QAbstractOAuthPrivate::setStatus(QAbstractOAuth::Status status)
    self.uglySide.call(
        'ritual_ZN21QAbstractOAuthPrivate9setStatusEN14QAbstractOAuth6Statu'
        'sE',
        status.value,
    )

  @overload(QMap[str, QVariant])
  def setExtraTokens(self, tokens: QMap[str, QVariant]) -> None:
    """
    Calls Qt's 'void QAbstractOAuthPrivate::setExtraTokens(const QVariantMap
    &tokens)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauthprivate.html#setExtraTokens

    Parameters
    ----------

    tokens : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QAbstractOAuthPrivate::setExtraTokens(const QVariantMap &tokens)
    self.uglySide.call(
        'ritual_ZN21QAbstractOAuthPrivate14setExtraTokensERK4QMapI7QString8'
        'QVariantE',
        self._valueOf(tokens),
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

  @overload(str, QUrl, str, QNetworkAccessManager)
  @overload(str, QUrl, str, NoneType)
  @overload(NoneType, QUrl, str, QNetworkAccessManager)
  @overload(NoneType, QUrl, str, NoneType)
  def __init__(
      self,
      loggingCategory: Optional[str],
      authorizationUrl: QUrl,
      clientIdentifier: str,
      manager: Optional[QNetworkAccessManager],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractOAuthPrivate::QAbstractOAuthPrivate(const char
    *loggingCategory, const QUrl &authorizationUrl, const QString
    &clientIdentifier, QNetworkAccessManager *manager)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauthprivate.html#QAbstractOAuthPrivate

    Parameters
    ----------

    loggingCategory : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    authorizationUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    clientIdentifier : str
      Passed on as it is: a QString is made of it for the call.

    manager : Optional[QNetworkAccessManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QAbstractOAuthPrivate::QAbstractOAuthPrivate(const char
    #      *loggingCategory, const QUrl &authorizationUrl, const QString
    #      &clientIdentifier, QNetworkAccessManager *manager)
    self._noteCreation(QAbstractOAuthPrivate, lambda: Rituals.callFrom(
        'QtNetworkAuth',
        'ritual_ZN21QAbstractOAuthPrivateC1EPKcRK4QUrlRK7QStringP21QNetwork'
        'AccessManager',
        self._bytesOf(loggingCategory), self._valueOf(authorizationUrl),
        clientIdentifier, self._addressOf(manager),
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

  def q_func(self) -> Optional[QAbstractOAuth]:
    """
    Calls Qt's 'QAbstractOAuth *QAbstractOAuthPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauthprivate.html#q_func

    Returns
    -------

    Optional[QAbstractOAuth]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractOAuth *QAbstractOAuthPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QAbstractOAuthPrivate6q_funcEv')
    return QAbstractOAuth._cuteAt(address)

  def networkAccessManager(self) -> Optional[QNetworkAccessManager]:
    """
    Calls Qt's 'QNetworkAccessManager
    *QAbstractOAuthPrivate::networkAccessManager()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauthprivate.html#networkAccessManager

    Returns
    -------

    Optional[QNetworkAccessManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkAccessManager *QAbstractOAuthPrivate::networkAccessManager()
    address = self.uglySide.call(
        'ritual_ZN21QAbstractOAuthPrivate20networkAccessManagerEv',
    )
    from ..QtNetwork import QNetworkAccessManager
    return QNetworkAccessManager._cuteAt(address)

  @overload(QMap[str, QVariant])
  def convertParameters(self, parameters: QMap[str, QVariant]) -> QByteArray:
    """
    Calls Qt's 'QByteArray QAbstractOAuthPrivate::convertParameters(const
    QVariantMap &parameters)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauthprivate.html#convertParameters

    Parameters
    ----------

    parameters : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QAbstractOAuthPrivate::convertParameters(const QVariantMap
    #      &parameters)
    address = self.uglySide.call(
        'ritual_ZN21QAbstractOAuthPrivate17convertParametersERK4QMapI7QStri'
        'ng8QVariantE',
        self._valueOf(parameters),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QNetworkRequest)
  @overload(NoneType)
  def addContentTypeHeaders(
      self,
      request: Optional[QNetworkRequest],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractOAuthPrivate::addContentTypeHeaders(QNetworkRequest *request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauthprivate.html#addContentTypeHeaders

    Parameters
    ----------

    request : Optional[QNetworkRequest]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractOAuthPrivate::addContentTypeHeaders(QNetworkRequest
    #      *request)
    self.uglySide.call(
        'ritual_ZN21QAbstractOAuthPrivate21addContentTypeHeadersEP15QNetwor'
        'kRequest',
        self._addressOf(request),
    )
