"""
QAbstractOAuth binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetworkAuth/qabstractoauth.h, Qt 6.12.0. Changes made here are lost,
#  save '_createModifyParametersCall', '_modifyParametersState',
#  'modifyParametersFunction', 'setModifyParametersFunction', written by hand
#  on 2026-12-06, and 'requestFailed', written by hand on 2026-12-12, and
#  'head', 'get', 'post', 'put', 'deleteResource', 'prepareRequest', written
#  by hand on 2026-12-17, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import AbstractCute, CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QMap, QMultiMap, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Optional, Tuple

  from ..QtCore import QByteArray, QMetaObject, QUrl, QVariant
  from ..QtNetwork import QNetworkAccessManager, QNetworkReply
  from ..QtNetwork import QNetworkRequest
  from . import QAbstractOAuthReplyHandler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractOAuthReplyHandler = WAIT['QAbstractOAuthReplyHandler']
  QByteArray = WAIT['QByteArray']
  QNetworkAccessManager = WAIT['QNetworkAccessManager']
  QNetworkReply = WAIT['QNetworkReply']
  QNetworkRequest = WAIT['QNetworkRequest']
  QUrl = WAIT['QUrl']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractOAuth(QObject):
  """
  The cute side of Qt's QAbstractOAuth: a plain Python object standing in
  front of one C++ QAbstractOAuth.

  It is built on the cute 'QObject', as Qt's QAbstractOAuth is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractOAuth that has a ritual and that Python can
  call so far, 40 names in all: 'metaObject', 'tr', 'clientIdentifier',
  'setClientIdentifier', 'token', 'setToken', 'networkAccessManager',
  'setNetworkAccessManager', 'status', 'authorizationUrl',
  'setAuthorizationUrl', 'extraTokens', 'replyHandler', 'setReplyHandler',
  'head', 'get', 'post', 'put', 'deleteResource', 'prepareRequest',
  'modifyParametersFunction', 'setModifyParametersFunction', 'contentType',
  'setContentType', 'grant', 'clientIdentifierChanged', 'tokenChanged',
  'statusChanged', 'authorizationUrlChanged', 'extraTokensChanged',
  'contentTypeChanged', 'authorizeWithBrowser', 'granted', 'finished',
  'replyDataReceived', 'setStatus', 'callback', 'resourceOwnerAuthorization',
  'generateRandomString', 'requestFailed'. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractOAuth::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QAbstractOAuth::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstractOAuth::~QAbstractOAuth()': the destructor: Python never
    removes a C++ QAbstractOAuth.

  What has no ritual
  ------------------

  4 of the 50 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QAbstractOAuth is created at the first use, not by
    'QAbstractOAuth(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractOAuth.
  - Qt tells when it has removed the C++ QAbstractOAuth. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Qt's functions of its ModifyParametersFunction, a std::function,
    'modifyParametersFunction', 'setModifyParametersFunction', are written
    by hand, on rituals written by hand: any callable of Python taking the
    stage and the map of the parameters is set, as
    'oauth.setModifyParametersFunction(modify)', and given back itself;
    Python holds it as long as Qt keeps it, and what it raises is raised
    where Python was.
  - 'requestFailed', the function emitting the signal, is written by hand: it
    hands Qt the number of the member by its address, as the ritual
    RitualGenerator writes takes it.
  """

  #  The enums Qt writes inside QAbstractOAuth, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ContentType(CuteNum, scoped=True):
    """
    The enum 'QAbstractOAuth::ContentType' of Qt, with the 2 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    WwwFormUrlEncoded = Kee[int](0)
    Json = Kee[int](1)

  class Error(CuteNum, scoped=True):
    """
    The enum 'QAbstractOAuth::Error' of Qt, with the 8 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    NoError = Kee[int](0)
    NetworkError = Kee[int](1)
    ServerError = Kee[int](2)
    OAuthTokenNotFoundError = Kee[int](3)
    OAuthTokenSecretNotFoundError = Kee[int](4)
    OAuthCallbackNotVerified = Kee[int](5)
    ClientError = Kee[int](6)
    ExpiredError = Kee[int](7)

  class Stage(CuteNum, scoped=True):
    """
    The enum 'QAbstractOAuth::Stage' of Qt, with the 4 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    RequestingTemporaryCredentials = Kee[int](0)
    RequestingAuthorization = Kee[int](1)
    RequestingAccessToken = Kee[int](2)
    RefreshingAccessToken = Kee[int](3)

  class Status(CuteNum, scoped=True):
    """
    The enum 'QAbstractOAuth::Status' of Qt, with the 4 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    NotAuthenticated = Kee[int](0)
    TemporaryCredentialsReceived = Kee[int](1)
    Granted = Kee[int](2)
    RefreshingToken = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QAbstractOAuth::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtNetworkAuth', 'ritual_ZN14QAbstractOAuth2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(int)
  def generateRandomString(length: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QAbstractOAuth::generateRandomString(quint8
    length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#generateRandomString

    Parameters
    ----------

    length : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QAbstractOAuth::generateRandomString(quint8 length)
    address = Rituals.callFrom(
        'QtNetworkAuth', 'ritual_ZN14QAbstractOAuth20generateRandomStringEh',
        length,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractOAuth'
  #  The signals Qt declares in QAbstractOAuth, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'clientIdentifierChanged', 'tokenChanged', 'statusChanged',
      'authorizationUrlChanged', 'extraTokensChanged', 'contentTypeChanged',
      'requestFailed', 'authorizeWithBrowser', 'granted', 'finished',
      'replyDataReceived',
  )

  #  A C++ QAbstractOAuth Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractOAuth'

  #  The functions Qt calls itself that QAbstractOAuth is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'head': (
          ('_ZN14QAbstractOAuth4headERK4QUrlRK4QMapI7QString8QVariantE',
           ('address', 'address', 'QtNetwork:QNetworkReply'),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'map', 'QMap|text|QtCore:QVariant'),
           )),
      ),
      'get': (
          ('_ZN14QAbstractOAuth3getERK4QUrlRK4QMapI7QString8QVariantE',
           ('address', 'address', 'QtNetwork:QNetworkReply'),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'map', 'QMap|text|QtCore:QVariant'),
           )),
      ),
      'post': (
          ('_ZN14QAbstractOAuth4postERK4QUrlRK4QMapI7QString8QVariantE',
           ('address', 'address', 'QtNetwork:QNetworkReply'),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'map', 'QMap|text|QtCore:QVariant'),
           )),
      ),
      'put': (
          ('_ZN14QAbstractOAuth3putERK4QUrlRK4QMapI7QString8QVariantE',
           ('address', 'address', 'QtNetwork:QNetworkReply'),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'map', 'QMap|text|QtCore:QVariant'),
           )),
      ),
      'deleteResource': (
          ('_ZN14QAbstractOAuth14deleteResourceERK4QUrlRK4QMapI7QString8QVa'
           'riantE',
           ('address', 'address', 'QtNetwork:QNetworkReply'),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'map', 'QMap|text|QtCore:QVariant'),
           )),
      ),
      'prepareRequest': (
          ('_ZN14QAbstractOAuth14prepareRequestEP15QNetworkRequestRK10QByte'
           'ArrayS4_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtNetwork:QNetworkRequest'),
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'grant': (
          ('_ZN14QAbstractOAuth5grantEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'resourceOwnerAuthorization': (
          ('_ZN14QAbstractOAuth26resourceOwnerAuthorizationERK4QUrlRK9QMult'
           'iMapI7QString8QVariantE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'map', 'QMultiMap|text|QtCore:QVariant'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractOAuth::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractOAuth::metaObject() const
    address = self.uglySide.call('ritual_ZNK14QAbstractOAuth10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def clientIdentifier(self) -> str:
    """
    Calls Qt's 'QString QAbstractOAuth::clientIdentifier() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#clientIdentifier

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth::clientIdentifier() const
    return self.uglySide.call(
        'ritual_ZNK14QAbstractOAuth16clientIdentifierEv',
    )

  def token(self) -> str:
    """
    Calls Qt's 'QString QAbstractOAuth::token() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#token

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth::token() const
    return self.uglySide.call('ritual_ZNK14QAbstractOAuth5tokenEv')

  def networkAccessManager(self) -> Optional[QNetworkAccessManager]:
    """
    Calls Qt's 'QNetworkAccessManager *QAbstractOAuth::networkAccessManager()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#networkAccessManager

    Returns
    -------

    Optional[QNetworkAccessManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkAccessManager *QAbstractOAuth::networkAccessManager() const
    address = self.uglySide.call(
        'ritual_ZNK14QAbstractOAuth20networkAccessManagerEv',
    )
    from ..QtNetwork import QNetworkAccessManager
    return QNetworkAccessManager._cuteAt(address)

  def status(self) -> Status:
    """
    Calls Qt's 'Status QAbstractOAuth::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#status

    Returns
    -------

    Status
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Status(number)' gives.
    """
    #  Status QAbstractOAuth::status() const
    return QAbstractOAuth.Status(self.uglySide.call(
        'ritual_ZNK14QAbstractOAuth6statusEv',
    ))

  def authorizationUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QAbstractOAuth::authorizationUrl() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#authorizationUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QAbstractOAuth::authorizationUrl() const
    address = self.uglySide.call(
        'ritual_ZNK14QAbstractOAuth16authorizationUrlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def extraTokens(self) -> QMap[str, QVariant]:
    """
    Calls Qt's 'QVariantMap QAbstractOAuth::extraTokens() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#extraTokens

    Returns
    -------

    QMap[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QVariantMap QAbstractOAuth::extraTokens() const
    address = self.uglySide.call('ritual_ZNK14QAbstractOAuth11extraTokensEv')
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteOwning(address)

  def replyHandler(self) -> Optional[QAbstractOAuthReplyHandler]:
    """
    Calls Qt's 'QAbstractOAuthReplyHandler *QAbstractOAuth::replyHandler()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#replyHandler

    Returns
    -------

    Optional[QAbstractOAuthReplyHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractOAuthReplyHandler *QAbstractOAuth::replyHandler() const
    address = self.uglySide.call(
        'ritual_ZNK14QAbstractOAuth12replyHandlerEv',
    )
    from . import QAbstractOAuthReplyHandler
    return QAbstractOAuthReplyHandler._cuteAt(address)

  def contentType(self) -> ContentType:
    """
    Calls Qt's 'ContentType QAbstractOAuth::contentType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#contentType

    Returns
    -------

    ContentType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ContentType(number)'
      gives.
    """
    #  ContentType QAbstractOAuth::contentType() const
    return QAbstractOAuth.ContentType(self.uglySide.call(
        'ritual_ZNK14QAbstractOAuth11contentTypeEv',
    ))

  def callback(self) -> str:
    """
    Calls Qt's 'QString QAbstractOAuth::callback() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#callback

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth::callback() const
    return self.uglySide.call('ritual_ZNK14QAbstractOAuth8callbackEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setClientIdentifier(self, clientIdentifier: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::setClientIdentifier(const QString
    &clientIdentifier)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#setClientIdentifier

    Parameters
    ----------

    clientIdentifier : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth::setClientIdentifier(const QString
    #      &clientIdentifier)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth19setClientIdentifierERK7QString',
        clientIdentifier,
    )

  @overload(str)
  def setToken(self, token: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::setToken(const QString &token)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#setToken

    Parameters
    ----------

    token : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth::setToken(const QString &token)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth8setTokenERK7QString', token,
    )

  @overload(QNetworkAccessManager)
  @overload(NoneType)
  def setNetworkAccessManager(
      self,
      networkAccessManager: Optional[QNetworkAccessManager],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractOAuth::setNetworkAccessManager(QNetworkAccessManager
    *networkAccessManager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#setNetworkAccessManager

    Parameters
    ----------

    networkAccessManager : Optional[QNetworkAccessManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractOAuth::setNetworkAccessManager(QNetworkAccessManager
    #      *networkAccessManager)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth23setNetworkAccessManagerEP21QNetworkAcce'
        'ssManager',
        self._addressOf(networkAccessManager),
    )

  @overload(QUrl)
  def setAuthorizationUrl(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::setAuthorizationUrl(const QUrl &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#setAuthorizationUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QAbstractOAuth::setAuthorizationUrl(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth19setAuthorizationUrlERK4QUrl',
        self._valueOf(url),
    )

  @overload(QAbstractOAuthReplyHandler)
  @overload(NoneType)
  def setReplyHandler(
      self,
      handler: Optional[QAbstractOAuthReplyHandler],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractOAuth::setReplyHandler(QAbstractOAuthReplyHandler *handler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#setReplyHandler

    Parameters
    ----------

    handler : Optional[QAbstractOAuthReplyHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractOAuth::setReplyHandler(QAbstractOAuthReplyHandler
    #      *handler)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth15setReplyHandlerEP26QAbstractOAuthReplyH'
        'andler',
        self._addressOf(handler),
    )

  @overload(ContentType)
  def setContentType(self, contentType: ContentType) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::setContentType(ContentType
    contentType)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#setContentType

    Parameters
    ----------

    contentType : ContentType
      Passed on as its number.
    """
    #  void QAbstractOAuth::setContentType(ContentType contentType)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth14setContentTypeENS_11ContentTypeE',
        contentType.value,
    )

  @overload(Status)
  def setStatus(self, status: Status) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::setStatus(Status status)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#setStatus

    Parameters
    ----------

    status : Status
      Passed on as its number.
    """
    #  void QAbstractOAuth::setStatus(Status status)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth9setStatusENS_6StatusE', status.value,
    )

  @staticmethod
  def _modifyParametersState() -> Tuple[Dict[int, Callable], Any, Any, Any]:
    """
    Gives what Python holds for the parameter-modification functions it
    sets, made once and kept by the module, as C++ holds only addresses:
    each function of Python by its key; the two functions of C every
    CuteModifyParametersFunction of the hand ritual
    'ritual_cute_set_modify_parameters' calls, 'call' with the key, the
    number of the stage and the address of Qt's map, and 'drop' with the
    key when Qt lets go of it; and the keys still to give, counting up
    from 1. Written by hand, for 'setModifyParametersFunction' and
    'modifyParametersFunction'.
    """
    state = globals().get('__modify_parameters_functions__', None)
    if state is not None:
      return state
    import ctypes
    import itertools
    held = dict()

    def call(key: int, stage: int, parameters: Optional[int]) -> None:
      """Calls the function of Python held under 'key' for Qt, with the
      stage and Qt's own map of the parameters, in place."""
      try:
        if Rituals.hasKeptException():
          return
        function = held[key]
        function(
            QAbstractOAuth.Stage(stage),
            CuteMixin._cuteOfHanded(
                'map', 'QMultiMap|text|QtCore:QVariant', parameters),
        )
      except BaseException as exception:
        Rituals.keepException(exception)

    def drop(key: int) -> None:
      """Lets go of the function of Python that Qt lets go of."""
      held.pop(key, None)

    callShape = ctypes.CFUNCTYPE(
        None, ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p)
    dropShape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
    state = (held, callShape(call), dropShape(drop), itertools.count(1))
    #  Of two threads asking at once, the second takes what the first
    #  made.
    return globals().setdefault('__modify_parameters_functions__', state)

  @staticmethod
  def _createModifyParametersCall(address: int) -> Callable:
    """
    Gives a function of Python calling the ModifyParametersFunction at
    'address', a copy a ritual made of one C++ set, with the stage and
    the map of the parameters, as Qt calls it: 'function(stage,
    parameters)', the stage a QAbstractOAuth.Stage and the map a
    QMultiMap[str, QVariant], which the function of C++ may change, or
    None for no map. It calls it by the hand ritual
    'ritual_cute_modify_parameters_call'. The function given owns the copy,
    and the copy is removed when the function goes. Written by hand, for
    'modifyParametersFunction'.

    The function given refuses a stage that is no QAbstractOAuth.Stage
    and a map that is no QMultiMap[str, QVariant], with 'TypeException':
    C++ takes nothing else, and a dict would lose what the function of
    C++ changes.
    """
    import weakref
    from worktoy.waitaminute import TypeException
    from ..QtCore import QVariant
    dropRitual = (
        'ritual_drop_QAbstractOAuth__QAbstractOAuth_ModifyParametersFunctio'
        'n')
    wanted = QMultiMap[str, QVariant]

    def modifyParameters(
        stage: QAbstractOAuth.Stage,
        parameters: Optional[QMultiMap[str, QVariant]],
    ) -> None:
      """Calls the ModifyParametersFunction of C++ with the stage and the
      map of the parameters, which it may change."""
      if not isinstance(stage, QAbstractOAuth.Stage):
        raise TypeException('stage', stage, QAbstractOAuth.Stage)
      if parameters is not None and not isinstance(parameters, wanted):
        raise TypeException('parameters', parameters, wanted)
      Rituals.callFrom(
          'QtNetworkAuth', 'ritual_cute_modify_parameters_call', address,
          stage.value, CuteMixin._addressOf(parameters))

    weakref.finalize(
        modifyParameters, Rituals.callFrom, 'QtNetworkAuth', dropRitual,
        address)
    return modifyParameters

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload(QUrl, QMap[str, QVariant])
  @AbstractCute
  def head(
      self,
      url: QUrl,
      parameters: QMap[str, QVariant],
  ) -> Optional[QNetworkReply]:
    """
    Qt's 'QNetworkReply *QAbstractOAuth::head(const QUrl &url, const
    QVariantMap &parameters)', an abstract method: a class built on
    QAbstractOAuth writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#head

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QAbstractOAuth, as
      'super().head(url, parameters)': Qt has no 'head' of its own to run.
    """
    #  QNetworkReply *QAbstractOAuth::head(const QUrl &url, const QVariantMap
    #      &parameters)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractOAuth has no 'head' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN14QAbstractOAuth4headERK4QUrlRK4QMapI7QString8QVariantE',
        self._valueOf(url), self._valueOf(parameters),
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QUrl)
  def head(
      self,
      url: QUrl,
      parameters: Optional[QMap[str, QVariant]] = None,
  ) -> Optional[QNetworkReply]:
    """
    Calls 'head' with 'parameters' left out, as Qt's header lets a program
    do. In a class of a program it calls what the class wrote: a class writes
    the longest form alone.

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: there are then none.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes 'head': Qt's
      QAbstractOAuth has none of its own to run.
    """
    if parameters is None:
      parameters = QMap[str, QVariant]()
    return self._callFilled(QAbstractOAuth, 'head', url, parameters)

  @overload(QUrl, QMap[str, QVariant])
  @AbstractCute
  def get(
      self,
      url: QUrl,
      parameters: QMap[str, QVariant],
  ) -> Optional[QNetworkReply]:
    """
    Qt's 'QNetworkReply *QAbstractOAuth::get(const QUrl &url, const
    QVariantMap &parameters)', an abstract method: a class built on
    QAbstractOAuth writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#get

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QAbstractOAuth, as
      'super().get(url, parameters)': Qt has no 'get' of its own to run.
    """
    #  QNetworkReply *QAbstractOAuth::get(const QUrl &url, const QVariantMap
    #      &parameters)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractOAuth has no 'get' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN14QAbstractOAuth3getERK4QUrlRK4QMapI7QString8QVariantE',
        self._valueOf(url), self._valueOf(parameters),
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QUrl)
  def get(
      self,
      url: QUrl,
      parameters: Optional[QMap[str, QVariant]] = None,
  ) -> Optional[QNetworkReply]:
    """
    Calls 'get' with 'parameters' left out, as Qt's header lets a program do.
    In a class of a program it calls what the class wrote: a class writes the
    longest form alone.

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: there are then none.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes 'get': Qt's
      QAbstractOAuth has none of its own to run.
    """
    if parameters is None:
      parameters = QMap[str, QVariant]()
    return self._callFilled(QAbstractOAuth, 'get', url, parameters)

  @overload(QUrl, QMap[str, QVariant])
  @AbstractCute
  def post(
      self,
      url: QUrl,
      parameters: QMap[str, QVariant],
  ) -> Optional[QNetworkReply]:
    """
    Qt's 'QNetworkReply *QAbstractOAuth::post(const QUrl &url, const
    QVariantMap &parameters)', an abstract method: a class built on
    QAbstractOAuth writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#post

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QAbstractOAuth, as
      'super().post(url, parameters)': Qt has no 'post' of its own to run.
    """
    #  QNetworkReply *QAbstractOAuth::post(const QUrl &url, const QVariantMap
    #      &parameters)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractOAuth has no 'post' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN14QAbstractOAuth4postERK4QUrlRK4QMapI7QString8QVariantE',
        self._valueOf(url), self._valueOf(parameters),
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QUrl)
  def post(
      self,
      url: QUrl,
      parameters: Optional[QMap[str, QVariant]] = None,
  ) -> Optional[QNetworkReply]:
    """
    Calls 'post' with 'parameters' left out, as Qt's header lets a program
    do. In a class of a program it calls what the class wrote: a class writes
    the longest form alone.

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: there are then none.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes 'post': Qt's
      QAbstractOAuth has none of its own to run.
    """
    if parameters is None:
      parameters = QMap[str, QVariant]()
    return self._callFilled(QAbstractOAuth, 'post', url, parameters)

  @overload(QUrl, QMap[str, QVariant])
  @AbstractCute
  def put(
      self,
      url: QUrl,
      parameters: QMap[str, QVariant],
  ) -> Optional[QNetworkReply]:
    """
    Qt's 'QNetworkReply *QAbstractOAuth::put(const QUrl &url, const
    QVariantMap &parameters)', an abstract method: a class built on
    QAbstractOAuth writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#put

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QAbstractOAuth, as
      'super().put(url, parameters)': Qt has no 'put' of its own to run.
    """
    #  QNetworkReply *QAbstractOAuth::put(const QUrl &url, const QVariantMap
    #      &parameters)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractOAuth has no 'put' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN14QAbstractOAuth3putERK4QUrlRK4QMapI7QString8QVariantE',
        self._valueOf(url), self._valueOf(parameters),
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QUrl)
  def put(
      self,
      url: QUrl,
      parameters: Optional[QMap[str, QVariant]] = None,
  ) -> Optional[QNetworkReply]:
    """
    Calls 'put' with 'parameters' left out, as Qt's header lets a program do.
    In a class of a program it calls what the class wrote: a class writes the
    longest form alone.

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: there are then none.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes 'put': Qt's
      QAbstractOAuth has none of its own to run.
    """
    if parameters is None:
      parameters = QMap[str, QVariant]()
    return self._callFilled(QAbstractOAuth, 'put', url, parameters)

  @overload(QUrl, QMap[str, QVariant])
  @AbstractCute
  def deleteResource(
      self,
      url: QUrl,
      parameters: QMap[str, QVariant],
  ) -> Optional[QNetworkReply]:
    """
    Qt's 'QNetworkReply *QAbstractOAuth::deleteResource(const QUrl &url,
    const QVariantMap &parameters)', an abstract method: a class built on
    QAbstractOAuth writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#deleteResource

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QAbstractOAuth, as
      'super().deleteResource(url, parameters)': Qt has no 'deleteResource'
      of its own to run.
    """
    #  QNetworkReply *QAbstractOAuth::deleteResource(const QUrl &url, const
    #      QVariantMap &parameters)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractOAuth has no 'deleteResource' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN14QAbstractOAuth14deleteResourceERK4QUrlRK4QMapI7QString8'
        'QVariantE',
        self._valueOf(url), self._valueOf(parameters),
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QUrl)
  def deleteResource(
      self,
      url: QUrl,
      parameters: Optional[QMap[str, QVariant]] = None,
  ) -> Optional[QNetworkReply]:
    """
    Calls 'deleteResource' with 'parameters' left out, as Qt's header lets a
    program do. In a class of a program it calls what the class wrote: a
    class writes the longest form alone.

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: there are then none.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes
      'deleteResource': Qt's QAbstractOAuth has none of its own to run.
    """
    if parameters is None:
      parameters = QMap[str, QVariant]()
    return self._callFilled(
        QAbstractOAuth, 'deleteResource', url, parameters)

  @overload(QNetworkRequest, QByteArray, QByteArray)
  @overload(NoneType, QByteArray, QByteArray)
  @AbstractCute
  def prepareRequest(
      self,
      request: Optional[QNetworkRequest],
      verb: QByteArray,
      body: QByteArray,
  ) -> None:
    """
    Qt's 'void QAbstractOAuth::prepareRequest(QNetworkRequest *request, const
    QByteArray &verb, const QByteArray &body)', an abstract method: a class
    built on QAbstractOAuth writes it, and Qt calls what it wrote. No object
    is made of a class that leaves it unwritten; see 'AbstractCute'. Called
    on an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#prepareRequest

    Parameters
    ----------

    request : Optional[QNetworkRequest]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    verb : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    body : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QAbstractOAuth, as
      'super().prepareRequest(request, verb, body)': Qt has no
      'prepareRequest' of its own to run.
    """
    #  void QAbstractOAuth::prepareRequest(QNetworkRequest *request, const
    #      QByteArray &verb, const QByteArray &body)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractOAuth has no 'prepareRequest' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth14prepareRequestEP15QNetworkRequestRK10QB'
        'yteArrayS4_',
        self._addressOf(request), self._valueOf(verb), self._valueOf(body),
    )

  @overload(QNetworkRequest, QByteArray)
  @overload(NoneType, QByteArray)
  def prepareRequest(
      self,
      request: Optional[QNetworkRequest],
      verb: QByteArray,
      body: Optional[QByteArray] = None,
  ) -> None:
    """
    Calls 'prepareRequest' with 'body' left out, as Qt's header lets a
    program do. In a class of a program it calls what the class wrote: a
    class writes the longest form alone.

    Parameters
    ----------

    request : Optional[QNetworkRequest]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    verb : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    body : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.

    Raises
    ------

    NotImplementedError
      Called by 'super()' in a class of a program that writes
      'prepareRequest': Qt's QAbstractOAuth has none of its own to run.
    """
    if body is None:
      from ..QtCore import QByteArray
      body = QByteArray()
    self._callFilled(QAbstractOAuth, 'prepareRequest', request, verb, body)

  @AbstractCute
  def grant(self) -> None:
    """
    Qt's 'void QAbstractOAuth::grant()', an abstract method: a class built on
    QAbstractOAuth writes it, and Qt calls what it wrote. No object is made
    of a class that leaves it unwritten; see 'AbstractCute'. Called on an
    eldritch object, one Qt made of a class of its own that writes the method
    in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#grant

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QAbstractOAuth, as
      'super().grant()': Qt has no 'grant' of its own to run.
    """
    #  void QAbstractOAuth::grant()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractOAuth has no 'grant' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN14QAbstractOAuth5grantEv')

  @overload(str)
  def clientIdentifierChanged(self, clientIdentifier: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::clientIdentifierChanged(const QString
    &clientIdentifier)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#clientIdentifierChanged

    Parameters
    ----------

    clientIdentifier : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth::clientIdentifierChanged(const QString
    #      &clientIdentifier)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth23clientIdentifierChangedERK7QString',
        clientIdentifier,
    )

  @overload(str)
  def tokenChanged(self, token: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::tokenChanged(const QString &token)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#tokenChanged

    Parameters
    ----------

    token : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth::tokenChanged(const QString &token)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth12tokenChangedERK7QString', token,
    )

  @overload(Status)
  def statusChanged(self, status: Status) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::statusChanged(Status status)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#statusChanged

    Parameters
    ----------

    status : Status
      Passed on as its number.
    """
    #  void QAbstractOAuth::statusChanged(Status status)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth13statusChangedENS_6StatusE', status.value,
    )

  @overload(QUrl)
  def authorizationUrlChanged(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::authorizationUrlChanged(const QUrl
    &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#authorizationUrlChanged

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QAbstractOAuth::authorizationUrlChanged(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth23authorizationUrlChangedERK4QUrl',
        self._valueOf(url),
    )

  @overload(QMap[str, QVariant])
  def extraTokensChanged(self, tokens: QMap[str, QVariant]) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::extraTokensChanged(const QVariantMap
    &tokens)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#extraTokensChanged

    Parameters
    ----------

    tokens : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QAbstractOAuth::extraTokensChanged(const QVariantMap &tokens)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth18extraTokensChangedERK4QMapI7QString8QVa'
        'riantE',
        self._valueOf(tokens),
    )

  @overload(ContentType)
  def contentTypeChanged(self, contentType: ContentType) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::contentTypeChanged(ContentType
    contentType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#contentTypeChanged

    Parameters
    ----------

    contentType : ContentType
      Passed on as its number.
    """
    #  void QAbstractOAuth::contentTypeChanged(ContentType contentType)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth18contentTypeChangedENS_11ContentTypeE',
        contentType.value,
    )

  @overload(QUrl)
  def authorizeWithBrowser(self, url: QUrl) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::authorizeWithBrowser(const QUrl &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#authorizeWithBrowser

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QAbstractOAuth::authorizeWithBrowser(const QUrl &url)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth20authorizeWithBrowserERK4QUrl',
        self._valueOf(url),
    )

  def granted(self) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::granted()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#granted
    """
    #  void QAbstractOAuth::granted()
    self.uglySide.call('ritual_ZN14QAbstractOAuth7grantedEv')

  @overload(QNetworkReply)
  @overload(NoneType)
  def finished(self, reply: Optional[QNetworkReply]) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::finished(QNetworkReply *reply)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth.html#finished

    Parameters
    ----------

    reply : Optional[QNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractOAuth::finished(QNetworkReply *reply)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth8finishedEP13QNetworkReply',
        self._addressOf(reply),
    )

  @overload(QByteArray)
  def replyDataReceived(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::replyDataReceived(const QByteArray
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#replyDataReceived

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QAbstractOAuth::replyDataReceived(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth17replyDataReceivedERK10QByteArray',
        self._valueOf(data),
    )

  @overload(QUrl, QMultiMap[str, QVariant])
  def resourceOwnerAuthorization(
      self,
      url: QUrl,
      parameters: QMultiMap[str, QVariant],
  ) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::resourceOwnerAuthorization(const QUrl
    &url, const QMultiMap<QString, QVariant> &parameters)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#resourceOwnerAuthorization

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : QMultiMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QAbstractOAuth::resourceOwnerAuthorization(const QUrl &url, const
    #      QMultiMap<QString, QVariant> &parameters)
    ritual = (
        'ritual_ZN14QAbstractOAuth26resourceOwnerAuthorizationERK4QUrlRK9QM'
        'ultiMapI7QString8QVariantE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QAbstractOAuth26resourceOwnerAuthorizationERK4QUr'
          'lRK9QMultiMapI7QString8QVariantE')
    self.uglySide.call(ritual, self._valueOf(url), self._valueOf(parameters))

  def modifyParametersFunction(self) -> Optional[Callable]:
    """
    Gives the function that changes the parameters of each request, as
    Qt's 'ModifyParametersFunction
    QAbstractOAuth::modifyParametersFunction() const' gives it: Qt's
    ModifyParametersFunction is a 'std::function<void(Stage,
    QMultiMap<QString, QVariant> *)>'. Written by hand: the ritual of Qt's
    function gives a copy of the std::function, which has no cute class,
    and a ritual written by hand tells what it holds.

    A function of Python set by 'setModifyParametersFunction' is given
    back itself, the very object: 'oauth.modifyParametersFunction() is
    modify'. None is given where no function is set, which is Qt's empty
    std::function. A function C++ set, which neither Qt nor cutienator
    does, is given as a function of Python calling it; see
    '_createModifyParametersCall'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#modifyParametersFunction

    Returns
    -------

    Optional[Callable]
      The function, or None for none.

    Raises
    ------

    RuntimeError
      Qt holds a function Python set and Python holds it no more, which
      happens only where this module was loaded anew.
    """
    #  ModifyParametersFunction QAbstractOAuth::modifyParametersFunction()
    #      const
    copy = self.uglySide.call(
        'ritual_ZNK14QAbstractOAuth24modifyParametersFunctionEv',
    )
    dropRitual = (
        'ritual_drop_QAbstractOAuth__QAbstractOAuth_ModifyParametersFunctio'
        'n')
    try:
      key = Rituals.callFrom(
          'QtNetworkAuth', 'ritual_cute_modify_parameters_key', copy)
    except BaseException:
      Rituals.callFrom('QtNetworkAuth', dropRitual, copy)
      raise
    if key < 0:
      #  A function C++ made: the copy stays, for the function calling it.
      return QAbstractOAuth._createModifyParametersCall(copy)
    Rituals.callFrom('QtNetworkAuth', dropRitual, copy)
    if not key:
      return None
    held = QAbstractOAuth._modifyParametersState()[0]
    function = held.get(key, None)
    if function is None:
      infoSpec = """Qt holds a parameter-modification function Python set
      under the key %d, and Python holds none under it."""
      raise RuntimeError(' '.join((infoSpec % key).split()))
    return function

  @overload(Error)
  def requestFailed(self, error: Error) -> None:
    """
    Calls Qt's 'void QAbstractOAuth::requestFailed(const Error error)', the
    signal. Written by hand on 2026-12-12: Qt takes the member by value;
    the 'const' before it made RitualGenerator write a ritual that takes it
    by its address, 'const QAbstractOAuth::Error *'. That ritual is called
    here with the address of a C 'int' holding the number of the member:
    Error is an 'enum class' Qt gives no type of its own, so C++ keeps it
    as an 'int', on every system.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#requestFailed

    Parameters
    ----------

    error : Error
      A member of QAbstractOAuth.Error, passed on as its number.
    """
    import ctypes
    #  The member as C++ keeps it, held here until the ritual has run.
    number = ctypes.c_int(error.value)
    #  void QAbstractOAuth::requestFailed(const Error error)
    self.uglySide.call(
        'ritual_ZN14QAbstractOAuth13requestFailedENS_5ErrorE',
        ctypes.addressof(number),
    )

  @overload(NoneType)
  @overload(object)
  def setModifyParametersFunction(
      self,
      modifyParametersFunction: Optional[Callable],
  ) -> None:
    """
    Sets the function that changes the parameters of each request before
    Qt signs and sends it, as Qt's 'void
    QAbstractOAuth::setModifyParametersFunction(const
    ModifyParametersFunction &modifyParametersFunction)' does: Qt's
    ModifyParametersFunction is a 'std::function<void(Stage,
    QMultiMap<QString, QVariant> *)>'. Written by hand: a ritual written by
    hand sets a std::function of C++ that calls the function of Python.

    Qt calls the function with the QAbstractOAuth.Stage of the request and
    its own map of the parameters, a QMultiMap[str, QVariant]:

      def modify(stage: QAbstractOAuth.Stage,
                 parameters: QMultiMap[str, QVariant]) -> None:
        if stage == QAbstractOAuth.Stage.RequestingAuthorization:
          parameters.insert('prompt', QVariant('consent'))

      oauth.setModifyParametersFunction(modify)

    The map is Qt's own, in place: Qt goes on with it as the function
    leaves it. It is good until the function returns. What the function
    gives back is not read. None sets no function, as C++ passes
    'nullptr'.

    Python holds the function exactly as long as Qt keeps it: until
    another function, or None, is set, or until Qt removes the
    QAbstractOAuth. What it raises is raised where Python was, by
    'Rituals.keepException'; while an exception is kept, it is not
    called. 'modifyParametersFunction' gives it back.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth.html#setModifyParametersFunction

    Parameters
    ----------

    modifyParametersFunction : Optional[Callable]
      Any callable of Python taking the stage and the map, or None.

    Raises
    ------

    TypeException
      'modifyParametersFunction' cannot be called.

    TypeError
      What the C++ compiler refuses: a function that cannot be called
      with the stage and the map. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    import inspect
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    from ..cute import Signal
    function = modifyParametersFunction
    #  void QAbstractOAuth::setModifyParametersFunction(const
    #      ModifyParametersFunction &modifyParametersFunction)
    if function is None:
      self.uglySide.call(
          'ritual_cute_set_modify_parameters', None, None, None)
      return
    if not callable(function):
      raise TypeException('modifyParametersFunction', function, Callable)
    try:
      signature = inspect.signature(function)
    except (TypeError, ValueError):
      #  A callable Python cannot read the parameters of is taken as it is.
      signature = None
    if signature is not None and Signal._findDispatcher(function) is None:
      try:
        signature.bind('stage', 'parameters')
      except TypeError as typeError:
        infoSpec = """Qt calls the parameter-modification function with
        the stage and the map of the parameters, and %r cannot be called
        so: %s."""
        info = infoSpec % (function, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    #  Asked first: a QAbstractOAuth Qt has removed raises here, before a
    #  function is held that Qt would never let go of.
    self.uglySide.getAddress()
    held, call, drop, keys = QAbstractOAuth._modifyParametersState()
    key = next(keys)
    held[key] = function
    try:
      self.uglySide.call(
          'ritual_cute_set_modify_parameters',
          ctypes.cast(call, ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, key)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      held.pop(key, None)
      raise
