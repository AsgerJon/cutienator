"""
QAbstractOAuth2 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetworkAuth/qabstractoauth2.h, Qt 6.12.0. Changes made here are lost,
#  save 'setNetworkRequestModifier', written by hand on 2026-12-06 and kept
#  by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QMap, QObject, QSet, QtPrivate
from . import QAbstractOAuth

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Never, Optional

  from ..QtCore import QByteArray, QDateTime, QMetaObject, QUrl, QVariant
  from ..QtNetwork import QHttpMultiPart, QNetworkAccessManager
  from ..QtNetwork import QNetworkReply, QNetworkRequest, QSslConfiguration
  from . import QAbstractOAuth2Private
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractOAuth2Private = WAIT['QAbstractOAuth2Private']
  QByteArray = WAIT['QByteArray']
  QDateTime = WAIT['QDateTime']
  QHttpMultiPart = WAIT['QHttpMultiPart']
  QNetworkAccessManager = WAIT['QNetworkAccessManager']
  QNetworkRequest = WAIT['QNetworkRequest']
  QSslConfiguration = WAIT['QSslConfiguration']
  QUrl = WAIT['QUrl']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractOAuth2(QAbstractOAuth):
  """
  The cute side of Qt's QAbstractOAuth2: a plain Python object standing in
  front of one C++ QAbstractOAuth2.

  It is built on the cute 'QAbstractOAuth', as Qt's QAbstractOAuth2 is built
  on Qt's QAbstractOAuth, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractOAuth2 that has a ritual and that Python
  can call so far, 63 names in all: 'metaObject', 'tr',
  'createAuthenticatedUrl', 'head', 'get', 'post', 'put', 'deleteResource',
  'scope', 'setScope', 'grantedScopeTokens', 'requestedScopeTokens',
  'setRequestedScopeTokens', 'userAgent', 'setUserAgent', 'responseType',
  'clientIdentifierSharedKey', 'setClientIdentifierSharedKey', 'state',
  'setState', 'expirationAt', 'refreshToken', 'setRefreshToken',
  'refreshLeadTime', 'setRefreshLeadTime', 'autoRefresh', 'setAutoRefresh',
  'nonceMode', 'setNonceMode', 'nonce', 'setNonce', 'idToken', 'tokenUrl',
  'setTokenUrl', 'sslConfiguration', 'setSslConfiguration', 'prepareRequest',
  'clearNetworkRequestModifier', 'refreshTokensImplementation',
  'refreshTokens', 'scopeChanged', 'grantedScopeTokensChanged',
  'requestedScopeTokensChanged', 'userAgentChanged', 'responseTypeChanged',
  'clientIdentifierSharedKeyChanged', 'stateChanged', 'expirationAtChanged',
  'refreshTokenChanged', 'accessTokenAboutToExpire',
  'refreshLeadTimeChanged', 'autoRefreshChanged', 'nonceModeChanged',
  'nonceChanged', 'idTokenChanged', 'tokenUrlChanged',
  'sslConfigurationChanged', 'error', 'serverReportedErrorOccurred',
  'authorizationCallbackReceived', 'setResponseType',
  'setNetworkRequestModifierImpl', 'd_func'. It can be made from Python, in 3
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractOAuth2::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QAbstractOAuth2::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstractOAuth2::~QAbstractOAuth2()': the destructor: Python never
    removes a C++ QAbstractOAuth2.
  - Qt's 'const QAbstractOAuth2Private *QAbstractOAuth2::d_func() const':
    takes in Python what 'QAbstractOAuth2Private *QAbstractOAuth2::d_func()'
    takes.

  What has no ritual
  ------------------

  3 of the 77 functions Qt declares: 2 not a gap; 1 a template.

  What to expect
  --------------

  - The C++ QAbstractOAuth2 is created at the first use, not by
    'QAbstractOAuth2(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractOAuth2.
  - Qt tells when it has removed the C++ QAbstractOAuth2. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Qt's template taking a function, 'setNetworkRequestModifier', is
    written by hand, in Python on 'setNetworkRequestModifierImpl' and on no
    ritual of its own: any callable of Python is taken, as
    'flow.setNetworkRequestModifier(flow, modify)'. Qt calls it with the
    QNetworkRequest it is about to send, in place, and the
    QAbstractOAuth.Stage of the request; one taking the request alone, or
    nothing, is called so. Python holds the function exactly as long as Qt
    keeps it, and holds no context, as C++ holds its address; what the
    function raises is raised where Python was.
  """

  #  The enums Qt writes inside QAbstractOAuth2, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class NonceMode(CuteNum, scoped=True):
    """
    The enum 'QAbstractOAuth2::NonceMode' of Qt, with the 3 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Automatic = Kee[int](0)
    Enabled = Kee[int](1)
    Disabled = Kee[int](2)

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
    Calls Qt's 'QString QAbstractOAuth2::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#tr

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
    #  QString QAbstractOAuth2::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtNetworkAuth', 'ritual_ZN15QAbstractOAuth22trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractOAuth2'
  #  The signals Qt declares in QAbstractOAuth2, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'scopeChanged', 'grantedScopeTokensChanged',
      'requestedScopeTokensChanged', 'userAgentChanged',
      'responseTypeChanged', 'clientIdentifierSharedKeyChanged',
      'stateChanged', 'expirationAtChanged', 'refreshTokenChanged',
      'accessTokenAboutToExpire', 'refreshLeadTimeChanged',
      'autoRefreshChanged', 'nonceModeChanged', 'nonceChanged',
      'idTokenChanged', 'tokenUrlChanged', 'sslConfigurationChanged',
      'error', 'serverReportedErrorOccurred',
      'authorizationCallbackReceived',
  )

  #  A C++ QAbstractOAuth2 Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractOAuth2'

  #  The functions Qt calls itself that QAbstractOAuth2 is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'createAuthenticatedUrl': (
          ('_ZN15QAbstractOAuth222createAuthenticatedUrlERK4QUrlRK4QMapI7QS'
           'tring8QVariantE',
           ('address', 'value', 'QtCore:QUrl'),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'map', 'QMap|text|QtCore:QVariant'),
           )),
      ),
      'post': (
          ('_ZN15QAbstractOAuth24postERK4QUrlRK10QByteArray',
           ('address', 'address', 'QtNetwork:QNetworkReply'),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
          ('_ZN15QAbstractOAuth24postERK4QUrlP14QHttpMultiPart',
           ('address', 'address', 'QtNetwork:QNetworkReply'),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'address', 'QtNetwork:QHttpMultiPart'),
           )),
      ),
      'put': (
          ('_ZN15QAbstractOAuth23putERK4QUrlRK10QByteArray',
           ('address', 'address', 'QtNetwork:QNetworkReply'),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'value', 'QtCore:QByteArray'),
           )),
          ('_ZN15QAbstractOAuth23putERK4QUrlP14QHttpMultiPart',
           ('address', 'address', 'QtNetwork:QNetworkReply'),
           (
               ('address', 'value', 'QtCore:QUrl'),
               ('address', 'address', 'QtNetwork:QHttpMultiPart'),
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
    Calls Qt's 'const QMetaObject *QAbstractOAuth2::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractOAuth2::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QAbstractOAuth210metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def scope(self) -> str:
    """
    Calls Qt's 'QString QAbstractOAuth2::scope() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#scope

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth2::scope() const
    return self.uglySide.call('ritual_ZNK15QAbstractOAuth25scopeEv')

  def grantedScopeTokens(self) -> QSet[QByteArray]:
    """
    Calls Qt's 'QSet<QByteArray> QAbstractOAuth2::grantedScopeTokens()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#grantedScopeTokens

    Returns
    -------

    QSet[QByteArray]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QByteArray> QAbstractOAuth2::grantedScopeTokens() const
    address = self.uglySide.call(
        'ritual_ZNK15QAbstractOAuth218grantedScopeTokensEv',
    )
    from ..QtCore import QByteArray
    return QSet[QByteArray]._cuteOwning(address)

  def requestedScopeTokens(self) -> QSet[QByteArray]:
    """
    Calls Qt's 'QSet<QByteArray> QAbstractOAuth2::requestedScopeTokens()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#requestedScopeTokens

    Returns
    -------

    QSet[QByteArray]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QByteArray> QAbstractOAuth2::requestedScopeTokens() const
    address = self.uglySide.call(
        'ritual_ZNK15QAbstractOAuth220requestedScopeTokensEv',
    )
    from ..QtCore import QByteArray
    return QSet[QByteArray]._cuteOwning(address)

  def userAgent(self) -> str:
    """
    Calls Qt's 'QString QAbstractOAuth2::userAgent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#userAgent

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth2::userAgent() const
    return self.uglySide.call('ritual_ZNK15QAbstractOAuth29userAgentEv')

  def responseType(self) -> str:
    """
    Calls Qt's 'QString QAbstractOAuth2::responseType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#responseType

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth2::responseType() const
    return self.uglySide.call('ritual_ZNK15QAbstractOAuth212responseTypeEv')

  def clientIdentifierSharedKey(self) -> str:
    """
    Calls Qt's 'QString QAbstractOAuth2::clientIdentifierSharedKey() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#clientIdentifierSharedKey

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth2::clientIdentifierSharedKey() const
    return self.uglySide.call(
        'ritual_ZNK15QAbstractOAuth225clientIdentifierSharedKeyEv',
    )

  def state(self) -> str:
    """
    Calls Qt's 'QString QAbstractOAuth2::state() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#state

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth2::state() const
    return self.uglySide.call('ritual_ZNK15QAbstractOAuth25stateEv')

  def expirationAt(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime QAbstractOAuth2::expirationAt() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#expirationAt

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QAbstractOAuth2::expirationAt() const
    address = self.uglySide.call(
        'ritual_ZNK15QAbstractOAuth212expirationAtEv',
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteOwning(address)

  def refreshToken(self) -> str:
    """
    Calls Qt's 'QString QAbstractOAuth2::refreshToken() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#refreshToken

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth2::refreshToken() const
    return self.uglySide.call('ritual_ZNK15QAbstractOAuth212refreshTokenEv')

  def refreshLeadTime(self) -> int:
    """
    Calls Qt's 'std::chrono::seconds QAbstractOAuth2::refreshLeadTime()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#refreshLeadTime

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::seconds' says.
    """
    #  std::chrono::seconds QAbstractOAuth2::refreshLeadTime() const
    return self.uglySide.call(
        'ritual_ZNK15QAbstractOAuth215refreshLeadTimeEv',
    )

  def autoRefresh(self) -> bool:
    """
    Calls Qt's 'bool QAbstractOAuth2::autoRefresh() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#autoRefresh
    """
    #  bool QAbstractOAuth2::autoRefresh() const
    return self.uglySide.call('ritual_ZNK15QAbstractOAuth211autoRefreshEv')

  def nonceMode(self) -> NonceMode:
    """
    Calls Qt's 'NonceMode QAbstractOAuth2::nonceMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#nonceMode

    Returns
    -------

    NonceMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'NonceMode(number)' gives.
    """
    #  NonceMode QAbstractOAuth2::nonceMode() const
    return QAbstractOAuth2.NonceMode(self.uglySide.call(
        'ritual_ZNK15QAbstractOAuth29nonceModeEv',
    ))

  def nonce(self) -> str:
    """
    Calls Qt's 'QString QAbstractOAuth2::nonce() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#nonce

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth2::nonce() const
    return self.uglySide.call('ritual_ZNK15QAbstractOAuth25nonceEv')

  def idToken(self) -> str:
    """
    Calls Qt's 'QString QAbstractOAuth2::idToken() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#idToken

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth2::idToken() const
    return self.uglySide.call('ritual_ZNK15QAbstractOAuth27idTokenEv')

  def tokenUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QAbstractOAuth2::tokenUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#tokenUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QAbstractOAuth2::tokenUrl() const
    address = self.uglySide.call('ritual_ZNK15QAbstractOAuth28tokenUrlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def sslConfiguration(self) -> QSslConfiguration:
    """
    Calls Qt's 'QSslConfiguration QAbstractOAuth2::sslConfiguration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#sslConfiguration

    Returns
    -------

    QSslConfiguration
      A new cute QSslConfiguration around the copy Qt gave back. Python owns
      it.
    """
    #  QSslConfiguration QAbstractOAuth2::sslConfiguration() const
    address = self.uglySide.call(
        'ritual_ZNK15QAbstractOAuth216sslConfigurationEv',
    )
    from ..QtNetwork import QSslConfiguration
    return QSslConfiguration._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setScope(self, scope: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::setScope(const QString &scope)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#setScope

    Parameters
    ----------

    scope : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::setScope(const QString &scope)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth28setScopeERK7QString', scope,
    )

  @overload(QSet[QByteArray])
  def setRequestedScopeTokens(self, tokens: QSet[QByteArray]) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::setRequestedScopeTokens(const
    QSet<QByteArray> &tokens)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#setRequestedScopeTokens

    Parameters
    ----------

    tokens : QSet[QByteArray]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QAbstractOAuth2::setRequestedScopeTokens(const QSet<QByteArray>
    #      &tokens)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth223setRequestedScopeTokensERK4QSetI10QByt'
        'eArrayE',
        self._valueOf(tokens),
    )

  @overload(str)
  def setUserAgent(self, userAgent: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::setUserAgent(const QString
    &userAgent)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#setUserAgent

    Parameters
    ----------

    userAgent : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::setUserAgent(const QString &userAgent)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth212setUserAgentERK7QString', userAgent,
    )

  @overload(str)
  def setClientIdentifierSharedKey(
      self,
      clientIdentifierSharedKey: str,
  ) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::setClientIdentifierSharedKey(const
    QString &clientIdentifierSharedKey)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#setClientIdentifierSharedKey

    Parameters
    ----------

    clientIdentifierSharedKey : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::setClientIdentifierSharedKey(const QString
    #      &clientIdentifierSharedKey)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth228setClientIdentifierSharedKeyERK7QStrin'
        'g',
        clientIdentifierSharedKey,
    )

  @overload(str)
  def setState(self, state: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::setState(const QString &state)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#setState

    Parameters
    ----------

    state : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::setState(const QString &state)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth28setStateERK7QString', state,
    )

  @overload(str)
  def setRefreshToken(self, refreshToken: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::setRefreshToken(const QString
    &refreshToken)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#setRefreshToken

    Parameters
    ----------

    refreshToken : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::setRefreshToken(const QString &refreshToken)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth215setRefreshTokenERK7QString',
        refreshToken,
    )

  @overload(int)
  def setRefreshLeadTime(self, leadTime: int) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::setRefreshLeadTime(std::chrono::seconds
    leadTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#setRefreshLeadTime

    Parameters
    ----------

    leadTime : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::seconds' says. Passed on as it is.
    """
    #  void QAbstractOAuth2::setRefreshLeadTime(std::chrono::seconds
    #      leadTime)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth218setRefreshLeadTimeENSt6chrono8duration'
        'IlSt5ratioILl1ELl1EEEE',
        leadTime,
    )

  @overload(bool)
  def setAutoRefresh(self, enable: bool) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::setAutoRefresh(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#setAutoRefresh

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QAbstractOAuth2::setAutoRefresh(bool enable)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth214setAutoRefreshEb', enable,
    )

  @overload(NonceMode)
  def setNonceMode(self, mode: NonceMode) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::setNonceMode(NonceMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#setNonceMode

    Parameters
    ----------

    mode : NonceMode
      Passed on as its number.
    """
    #  void QAbstractOAuth2::setNonceMode(NonceMode mode)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth212setNonceModeENS_9NonceModeE',
        mode.value,
    )

  @overload(str)
  def setNonce(self, nonce: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::setNonce(const QString &nonce)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#setNonce

    Parameters
    ----------

    nonce : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::setNonce(const QString &nonce)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth28setNonceERK7QString', nonce,
    )

  @overload(QUrl)
  def setTokenUrl(self, tokenUrl: QUrl) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::setTokenUrl(const QUrl &tokenUrl)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#setTokenUrl

    Parameters
    ----------

    tokenUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QAbstractOAuth2::setTokenUrl(const QUrl &tokenUrl)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth211setTokenUrlERK4QUrl',
        self._valueOf(tokenUrl),
    )

  @overload(QSslConfiguration)
  def setSslConfiguration(self, configuration: QSslConfiguration) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::setSslConfiguration(const
    QSslConfiguration &configuration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#setSslConfiguration

    Parameters
    ----------

    configuration : QSslConfiguration
      Passed on as a value: Qt reads the C++ QSslConfiguration, which stays
      Python's own.
    """
    #  void QAbstractOAuth2::setSslConfiguration(const QSslConfiguration
    #      &configuration)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth219setSslConfigurationERK17QSslConfigurat'
        'ion',
        self._valueOf(configuration),
    )

  @overload(str)
  def setResponseType(self, responseType: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::setResponseType(const QString
    &responseType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#setResponseType

    Parameters
    ----------

    responseType : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::setResponseType(const QString &responseType)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth215setResponseTypeERK7QString',
        responseType,
    )

  @overload(QObject, WAIT['QtPrivate.QSlotObjectBase'])
  @overload(QObject, NoneType)
  @overload(NoneType, WAIT['QtPrivate.QSlotObjectBase'])
  @overload(NoneType, NoneType)
  def setNetworkRequestModifierImpl(
      self,
      context: Optional[QObject],
      slot: Optional[QtPrivate.QSlotObjectBase],
  ) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::setNetworkRequestModifierImpl(const
    QObject *context, QtPrivate::QSlotObjectBase *slot)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#setNetworkRequestModifierImpl

    Parameters
    ----------

    context : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slot : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractOAuth2::setNetworkRequestModifierImpl(const QObject
    #      *context, QtPrivate::QSlotObjectBase *slot)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth229setNetworkRequestModifierImplEPK7QObje'
        'ctPN9QtPrivate15QSlotObjectBaseE',
        self._addressOf(context, 'QObject'), self._addressOf(slot,
        'QtPrivate::QSlotObjectBase'),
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

  @overload(QNetworkAccessManager)
  @overload(QNetworkAccessManager, QObject)
  @overload(QNetworkAccessManager, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      manager: Optional[QNetworkAccessManager],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractOAuth2::QAbstractOAuth2(QNetworkAccessManager *manager, QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#QAbstractOAuth2

    Parameters
    ----------

    manager : Optional[QNetworkAccessManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAbstractOAuth2::QAbstractOAuth2(QNetworkAccessManager *manager,
    #      QObject *parent)
    self._noteCreation(QAbstractOAuth2, lambda: Rituals.callFrom(
        'QtNetworkAuth',
        'ritual_ZN15QAbstractOAuth2C1EP21QNetworkAccessManagerP7QObject',
        self._addressOf(manager), self._addressOf(parent, 'QObject'),
    ))

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QAbstractOAuth2::QAbstractOAuth2(QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#QAbstractOAuth2

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAbstractOAuth2::QAbstractOAuth2(QObject *parent)
    self._noteCreation(QAbstractOAuth2, lambda: Rituals.callFrom(
        'QtNetworkAuth', 'ritual_ZN15QAbstractOAuth2C1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QAbstractOAuth2Private)
  @overload(QAbstractOAuth2Private, QObject)
  @overload(QAbstractOAuth2Private, NoneType)
  def __init__(
      self,
      a0: QAbstractOAuth2Private,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractOAuth2::QAbstractOAuth2(QAbstractOAuth2Private &a0, QObject
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#QAbstractOAuth2

    Parameters
    ----------

    a0 : QAbstractOAuth2Private
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAbstractOAuth2::QAbstractOAuth2(QAbstractOAuth2Private &a0, QObject
    #      *parent)
    self._noteCreation(QAbstractOAuth2, lambda: Rituals.callFrom(
        'QtNetworkAuth',
        'ritual_ZN15QAbstractOAuth2C1ER22QAbstractOAuth2PrivateP7QObject',
        self._addressOf(a0), self._addressOf(parent, 'QObject'),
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

  @overload(QUrl)
  @overload(QUrl, QMap[str, QVariant])
  def createAuthenticatedUrl(
      self,
      url: QUrl,
      parameters: Optional[QMap[str, QVariant]] = None,
  ) -> QUrl:
    """
    Calls Qt's 'QUrl QAbstractOAuth2::createAuthenticatedUrl(const QUrl &url,
    const QVariantMap &parameters)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#createAuthenticatedUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: a new 'QMap[str,
      QVariant]()' is then passed on.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QAbstractOAuth2::createAuthenticatedUrl(const QUrl &url, const
    #      QVariantMap &parameters)
    if parameters is None:
      from ..QtCore import QVariant
      parameters = QMap[str, QVariant]()
    ritual = (
        'ritual_ZN15QAbstractOAuth222createAuthenticatedUrlERK4QUrlRK4QMapI'
        '7QString8QVariantE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QAbstractOAuth222createAuthenticatedUrlERK4QUrlRK'
          '4QMapI7QString8QVariantE')
    address = self.uglySide.call(
        ritual, self._valueOf(url), self._valueOf(parameters),
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @overload(QUrl)
  @overload(QUrl, QMap[str, QVariant])
  def head(
      self,
      url: QUrl,
      parameters: Optional[QMap[str, QVariant]] = None,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QAbstractOAuth2::head(const QUrl &url, const
    QVariantMap &parameters)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#head

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: a new 'QMap[str,
      QVariant]()' is then passed on.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QAbstractOAuth2::head(const QUrl &url, const
    #      QVariantMap &parameters)
    if parameters is None:
      from ..QtCore import QVariant
      parameters = QMap[str, QVariant]()
    ritual = (
        'ritual_ZN15QAbstractOAuth24headERK4QUrlRK4QMapI7QString8QVariantE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QAbstractOAuth24headERK4QUrlRK4QMapI7QString8QVar'
          'iantE')
    address = self.uglySide.call(
        ritual, self._valueOf(url), self._valueOf(parameters),
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QUrl)
  @overload(QUrl, QMap[str, QVariant])
  def get(
      self,
      url: QUrl,
      parameters: Optional[QMap[str, QVariant]] = None,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QAbstractOAuth2::get(const QUrl &url, const
    QVariantMap &parameters)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#get

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: a new 'QMap[str,
      QVariant]()' is then passed on.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QAbstractOAuth2::get(const QUrl &url, const QVariantMap
    #      &parameters)
    if parameters is None:
      from ..QtCore import QVariant
      parameters = QMap[str, QVariant]()
    ritual = (
        'ritual_ZN15QAbstractOAuth23getERK4QUrlRK4QMapI7QString8QVariantE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QAbstractOAuth23getERK4QUrlRK4QMapI7QString8QVari'
          'antE')
    address = self.uglySide.call(
        ritual, self._valueOf(url), self._valueOf(parameters),
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QUrl)
  @overload(QUrl, QMap[str, QVariant])
  def post(
      self,
      url: QUrl,
      parameters: Optional[QMap[str, QVariant]] = None,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QAbstractOAuth2::post(const QUrl &url, const
    QVariantMap &parameters)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#post

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: a new 'QMap[str,
      QVariant]()' is then passed on.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QAbstractOAuth2::post(const QUrl &url, const
    #      QVariantMap &parameters)
    if parameters is None:
      from ..QtCore import QVariant
      parameters = QMap[str, QVariant]()
    ritual = (
        'ritual_ZN15QAbstractOAuth24postERK4QUrlRK4QMapI7QString8QVariantE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QAbstractOAuth24postERK4QUrlRK4QMapI7QString8QVar'
          'iantE')
    address = self.uglySide.call(
        ritual, self._valueOf(url), self._valueOf(parameters),
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QUrl, QByteArray)
  def post(self, url: QUrl, data: QByteArray) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QAbstractOAuth2::post(const QUrl &url, const
    QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#post

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QAbstractOAuth2::post(const QUrl &url, const QByteArray
    #      &data)
    ritual = 'ritual_ZN15QAbstractOAuth24postERK4QUrlRK10QByteArray'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QAbstractOAuth24postERK4QUrlRK10QByteArray'
    address = self.uglySide.call(
        ritual, self._valueOf(url), self._valueOf(data),
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QUrl, QHttpMultiPart)
  @overload(QUrl, NoneType)
  def post(
      self,
      url: QUrl,
      multiPart: Optional[QHttpMultiPart],
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QAbstractOAuth2::post(const QUrl &url,
    QHttpMultiPart *multiPart)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#post

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    multiPart : Optional[QHttpMultiPart]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QAbstractOAuth2::post(const QUrl &url, QHttpMultiPart
    #      *multiPart)
    ritual = 'ritual_ZN15QAbstractOAuth24postERK4QUrlP14QHttpMultiPart'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QAbstractOAuth24postERK4QUrlP14QHttpMultiPart'
    address = self.uglySide.call(
        ritual, self._valueOf(url), self._addressOf(multiPart),
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QUrl)
  @overload(QUrl, QMap[str, QVariant])
  def put(
      self,
      url: QUrl,
      parameters: Optional[QMap[str, QVariant]] = None,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QAbstractOAuth2::put(const QUrl &url, const
    QVariantMap &parameters)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#put

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: a new 'QMap[str,
      QVariant]()' is then passed on.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QAbstractOAuth2::put(const QUrl &url, const QVariantMap
    #      &parameters)
    if parameters is None:
      from ..QtCore import QVariant
      parameters = QMap[str, QVariant]()
    ritual = (
        'ritual_ZN15QAbstractOAuth23putERK4QUrlRK4QMapI7QString8QVariantE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QAbstractOAuth23putERK4QUrlRK4QMapI7QString8QVari'
          'antE')
    address = self.uglySide.call(
        ritual, self._valueOf(url), self._valueOf(parameters),
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QUrl, QByteArray)
  def put(self, url: QUrl, data: QByteArray) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QAbstractOAuth2::put(const QUrl &url, const
    QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#put

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QAbstractOAuth2::put(const QUrl &url, const QByteArray
    #      &data)
    ritual = 'ritual_ZN15QAbstractOAuth23putERK4QUrlRK10QByteArray'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QAbstractOAuth23putERK4QUrlRK10QByteArray'
    address = self.uglySide.call(
        ritual, self._valueOf(url), self._valueOf(data),
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QUrl, QHttpMultiPart)
  @overload(QUrl, NoneType)
  def put(
      self,
      url: QUrl,
      multiPart: Optional[QHttpMultiPart],
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QAbstractOAuth2::put(const QUrl &url,
    QHttpMultiPart *multiPart)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#put

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    multiPart : Optional[QHttpMultiPart]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QAbstractOAuth2::put(const QUrl &url, QHttpMultiPart
    #      *multiPart)
    ritual = 'ritual_ZN15QAbstractOAuth23putERK4QUrlP14QHttpMultiPart'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QAbstractOAuth23putERK4QUrlP14QHttpMultiPart'
    address = self.uglySide.call(
        ritual, self._valueOf(url), self._addressOf(multiPart),
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QUrl)
  @overload(QUrl, QMap[str, QVariant])
  def deleteResource(
      self,
      url: QUrl,
      parameters: Optional[QMap[str, QVariant]] = None,
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply *QAbstractOAuth2::deleteResource(const QUrl
    &url, const QVariantMap &parameters)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#deleteResource

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : Optional[QMap[str, QVariant]]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit. May be left out, as in Qt: a new 'QMap[str,
      QVariant]()' is then passed on.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QAbstractOAuth2::deleteResource(const QUrl &url, const
    #      QVariantMap &parameters)
    if parameters is None:
      from ..QtCore import QVariant
      parameters = QMap[str, QVariant]()
    ritual = (
        'ritual_ZN15QAbstractOAuth214deleteResourceERK4QUrlRK4QMapI7QString'
        '8QVariantE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QAbstractOAuth214deleteResourceERK4QUrlRK4QMapI7Q'
          'String8QVariantE')
    address = self.uglySide.call(
        ritual, self._valueOf(url), self._valueOf(parameters),
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  @overload(QNetworkRequest, QByteArray)
  @overload(NoneType, QByteArray)
  @overload(QNetworkRequest, QByteArray, QByteArray)
  @overload(NoneType, QByteArray, QByteArray)
  def prepareRequest(
      self,
      request: Optional[QNetworkRequest],
      verb: QByteArray,
      body: Optional[QByteArray] = None,
  ) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::prepareRequest(QNetworkRequest
    *request, const QByteArray &verb, const QByteArray &body)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#prepareRequest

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
    """
    #  void QAbstractOAuth2::prepareRequest(QNetworkRequest *request, const
    #      QByteArray &verb, const QByteArray &body)
    if body is None:
      from ..QtCore import QByteArray
      body = QByteArray()
    ritual = (
        'ritual_ZN15QAbstractOAuth214prepareRequestEP15QNetworkRequestRK10Q'
        'ByteArrayS4_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QAbstractOAuth214prepareRequestEP15QNetworkReques'
          'tRK10QByteArrayS4_')
    self.uglySide.call(
        ritual,
        self._addressOf(request), self._valueOf(verb), self._valueOf(body),
    )

  def clearNetworkRequestModifier(self) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::clearNetworkRequestModifier()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#clearNetworkRequestModifier
    """
    #  void QAbstractOAuth2::clearNetworkRequestModifier()
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth227clearNetworkRequestModifierEv',
    )

  def refreshTokensImplementation(self) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::refreshTokensImplementation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#refreshTokensImplementation
    """
    #  void QAbstractOAuth2::refreshTokensImplementation()
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth227refreshTokensImplementationEv',
    )

  def refreshTokens(self) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::refreshTokens()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#refreshTokens
    """
    #  void QAbstractOAuth2::refreshTokens()
    self.uglySide.call('ritual_ZN15QAbstractOAuth213refreshTokensEv')

  @overload(str)
  def scopeChanged(self, scope: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::scopeChanged(const QString &scope)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#scopeChanged

    Parameters
    ----------

    scope : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::scopeChanged(const QString &scope)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth212scopeChangedERK7QString', scope,
    )

  @overload(QSet[QByteArray])
  def grantedScopeTokensChanged(self, tokens: QSet[QByteArray]) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::grantedScopeTokensChanged(const
    QSet<QByteArray> &tokens)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#grantedScopeTokensChanged

    Parameters
    ----------

    tokens : QSet[QByteArray]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QAbstractOAuth2::grantedScopeTokensChanged(const QSet<QByteArray>
    #      &tokens)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth225grantedScopeTokensChangedERK4QSetI10QB'
        'yteArrayE',
        self._valueOf(tokens),
    )

  @overload(QSet[QByteArray])
  def requestedScopeTokensChanged(self, tokens: QSet[QByteArray]) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::requestedScopeTokensChanged(const
    QSet<QByteArray> &tokens)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#requestedScopeTokensChanged

    Parameters
    ----------

    tokens : QSet[QByteArray]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QAbstractOAuth2::requestedScopeTokensChanged(const
    #      QSet<QByteArray> &tokens)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth227requestedScopeTokensChangedERK4QSetI10'
        'QByteArrayE',
        self._valueOf(tokens),
    )

  @overload(str)
  def userAgentChanged(self, userAgent: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::userAgentChanged(const QString
    &userAgent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#userAgentChanged

    Parameters
    ----------

    userAgent : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::userAgentChanged(const QString &userAgent)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth216userAgentChangedERK7QString', userAgent,
    )

  @overload(str)
  def responseTypeChanged(self, responseType: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::responseTypeChanged(const QString
    &responseType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#responseTypeChanged

    Parameters
    ----------

    responseType : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::responseTypeChanged(const QString &responseType)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth219responseTypeChangedERK7QString',
        responseType,
    )

  @overload(str)
  def clientIdentifierSharedKeyChanged(
      self,
      clientIdentifierSharedKey: str,
  ) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::clientIdentifierSharedKeyChanged(const
    QString &clientIdentifierSharedKey)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html

    Parameters
    ----------

    clientIdentifierSharedKey : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::clientIdentifierSharedKeyChanged(const QString
    #      &clientIdentifierSharedKey)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth232clientIdentifierSharedKeyChangedERK7QS'
        'tring',
        clientIdentifierSharedKey,
    )

  @overload(str)
  def stateChanged(self, state: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::stateChanged(const QString &state)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#stateChanged

    Parameters
    ----------

    state : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::stateChanged(const QString &state)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth212stateChangedERK7QString', state,
    )

  @overload(QDateTime)
  def expirationAtChanged(self, expiration: QDateTime) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::expirationAtChanged(const QDateTime
    &expiration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#expirationAtChanged

    Parameters
    ----------

    expiration : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  void QAbstractOAuth2::expirationAtChanged(const QDateTime &expiration)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth219expirationAtChangedERK9QDateTime',
        self._valueOf(expiration),
    )

  @overload(str)
  def refreshTokenChanged(self, refreshToken: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::refreshTokenChanged(const QString
    &refreshToken)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#refreshTokenChanged

    Parameters
    ----------

    refreshToken : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::refreshTokenChanged(const QString &refreshToken)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth219refreshTokenChangedERK7QString',
        refreshToken,
    )

  def accessTokenAboutToExpire(self) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::accessTokenAboutToExpire()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#accessTokenAboutToExpire
    """
    #  void QAbstractOAuth2::accessTokenAboutToExpire()
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth224accessTokenAboutToExpireEv',
    )

  @overload(int)
  def refreshLeadTimeChanged(self, leadTime: int) -> None:
    """
    Calls Qt's 'void
    QAbstractOAuth2::refreshLeadTimeChanged(std::chrono::seconds leadTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#refreshLeadTimeChanged

    Parameters
    ----------

    leadTime : int
      A span of time, as the number of its steps, each step as long as Qt's
      'std::chrono::seconds' says. Passed on as it is.
    """
    #  void QAbstractOAuth2::refreshLeadTimeChanged(std::chrono::seconds
    #      leadTime)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth222refreshLeadTimeChangedENSt6chrono8dura'
        'tionIlSt5ratioILl1ELl1EEEE',
        leadTime,
    )

  @overload(bool)
  def autoRefreshChanged(self, enable: bool) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::autoRefreshChanged(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#autoRefreshChanged

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QAbstractOAuth2::autoRefreshChanged(bool enable)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth218autoRefreshChangedEb', enable,
    )

  @overload(NonceMode)
  def nonceModeChanged(self, mode: NonceMode) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::nonceModeChanged(NonceMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#nonceModeChanged

    Parameters
    ----------

    mode : NonceMode
      Passed on as its number.
    """
    #  void QAbstractOAuth2::nonceModeChanged(NonceMode mode)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth216nonceModeChangedENS_9NonceModeE',
        mode.value,
    )

  @overload(str)
  def nonceChanged(self, nonce: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::nonceChanged(const QString &nonce)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#nonceChanged

    Parameters
    ----------

    nonce : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::nonceChanged(const QString &nonce)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth212nonceChangedERK7QString', nonce,
    )

  @overload(str)
  def idTokenChanged(self, idToken: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::idTokenChanged(const QString
    &idToken)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#idTokenChanged

    Parameters
    ----------

    idToken : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2::idTokenChanged(const QString &idToken)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth214idTokenChangedERK7QString', idToken,
    )

  @overload(QUrl)
  def tokenUrlChanged(self, tokenUrl: QUrl) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::tokenUrlChanged(const QUrl &tokenUrl)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#tokenUrlChanged

    Parameters
    ----------

    tokenUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QAbstractOAuth2::tokenUrlChanged(const QUrl &tokenUrl)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth215tokenUrlChangedERK4QUrl',
        self._valueOf(tokenUrl),
    )

  @overload(QSslConfiguration)
  def sslConfigurationChanged(
      self,
      configuration: QSslConfiguration,
  ) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::sslConfigurationChanged(const
    QSslConfiguration &configuration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#sslConfigurationChanged

    Parameters
    ----------

    configuration : QSslConfiguration
      Passed on as a value: Qt reads the C++ QSslConfiguration, which stays
      Python's own.
    """
    #  void QAbstractOAuth2::sslConfigurationChanged(const QSslConfiguration
    #      &configuration)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth223sslConfigurationChangedERK17QSslConfig'
        'uration',
        self._valueOf(configuration),
    )

  @overload(str, str, QUrl)
  def error(self, error: str, errorDescription: str, uri: QUrl) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::error(const QString &error, const
    QString &errorDescription, const QUrl &uri)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#error

    Parameters
    ----------

    error : str
      Passed on as it is: a QString is made of it for the call.

    errorDescription : str
      Passed on as it is: a QString is made of it for the call.

    uri : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QAbstractOAuth2::error(const QString &error, const QString
    #      &errorDescription, const QUrl &uri)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth25errorERK7QStringS2_RK4QUrl',
        error, errorDescription, self._valueOf(uri),
    )

  @overload(str, str, QUrl)
  def serverReportedErrorOccurred(
      self,
      error: str,
      errorDescription: str,
      uri: QUrl,
  ) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::serverReportedErrorOccurred(const
    QString &error, const QString &errorDescription, const QUrl &uri)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#serverReportedErrorOccurred

    Parameters
    ----------

    error : str
      Passed on as it is: a QString is made of it for the call.

    errorDescription : str
      Passed on as it is: a QString is made of it for the call.

    uri : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QAbstractOAuth2::serverReportedErrorOccurred(const QString
    #      &error, const QString &errorDescription, const QUrl &uri)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth227serverReportedErrorOccurredERK7QString'
        'S2_RK4QUrl',
        error, errorDescription, self._valueOf(uri),
    )

  @overload(QMap[str, QVariant])
  def authorizationCallbackReceived(self, data: QMap[str, QVariant]) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2::authorizationCallbackReceived(const
    QVariantMap &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#authorizationCallbackReceived

    Parameters
    ----------

    data : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QAbstractOAuth2::authorizationCallbackReceived(const QVariantMap
    #      &data)
    self.uglySide.call(
        'ritual_ZN15QAbstractOAuth229authorizationCallbackReceivedERK4QMapI'
        '7QString8QVariantE',
        self._valueOf(data),
    )

  def d_func(self) -> Optional[QAbstractOAuth2Private]:
    """
    Calls Qt's 'QAbstractOAuth2Private *QAbstractOAuth2::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2.html#d_func

    Returns
    -------

    Optional[QAbstractOAuth2Private]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractOAuth2Private *QAbstractOAuth2::d_func()
    address = self.uglySide.call('ritual_ZN15QAbstractOAuth26d_funcEv')
    from . import QAbstractOAuth2Private
    return QAbstractOAuth2Private._cuteAt(address)

  @overload(QObject, object)
  def setNetworkRequestModifier(
      self,
      context: QObject,
      callback: Callable,
  ) -> None:
    """
    Sets the function that changes each request before Qt sends it to the
    server, as Qt's template 'void
    QAbstractOAuth2::setNetworkRequestModifier(const
    ContextTypeForFunctor<Functor> *context, Functor &&callback)' does.
    Written by hand, as Qt's: 'setNetworkRequestModifierImpl' with a slot
    object that calls the function, as Qt's
    'QtPrivate::makeCallableObject' makes one of a functor of C++. It
    stands on no ritual of its own: the slot object is a QSlotObjectBase
    of Qt around one function of C, which 'ctypes' makes of a function of
    Python, once for all of them.

    Qt calls the function with the QNetworkRequest it has prepared and the
    QAbstractOAuth.Stage the request is of:

      def modify(request: QNetworkRequest,
                 stage: QAbstractOAuth.Stage) -> None:
        request.setRawHeader(QByteArray(b'X-Device'), QByteArray(b'cute'))

      flow.setNetworkRequestModifier(flow, modify)

    The request is Qt's own, in place: Qt sends it as the function leaves
    it. It is good until the function returns. A function taking the
    request alone, or nothing, is called so.

    Python holds the function exactly as long as Qt keeps it: until
    'clearNetworkRequestModifier', until another function is set, or
    until Qt removes the QAbstractOAuth2; Qt calls it while the context
    lives. What it raises is raised where Python was, by
    'Rituals.keepException'; while an exception is kept, it is not
    called.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2.html#setNetworkRequestModifier

    Parameters
    ----------

    context : QObject
      The object the function goes with: Qt calls the function while it
      lives. Where it lives in another thread than the QAbstractOAuth2,
      Qt takes no function, with a warning, and the one set before
      stays; the function is then not held.

    callback : Callable
      Any callable of Python. A function of the class of the context,
      read through the class as C++ writes '&Receiver::slot', or read
      through the context, is called on the context. The context is not
      held: as C++ holds the address of the receiver, Python holds the
      address of the context and finds its cute object at each call.

    Raises
    ------

    TypeException
      'callback' cannot be called.

    TypeError
      What the C++ compiler refuses: a function that cannot be called
      with the request and the stage, or with the first of them. Nothing
      reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    import inspect
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    from ..cute import Signal
    if not callable(callback):
      raise TypeException('callback', callback, Callable)
    name = getattr(callback, '__name__', None)
    member = None
    if isinstance(name, str):
      inClass = getattr(type(context), name, None)
      if inClass is not None and (
          inClass is callback
          or getattr(callback, '__self__', None) is context):
        #  A method of the context: read through it here, for what it
        #  takes, and at each call through the cute object of the
        #  address, so that Python holds no context, as C++ holds no
        #  receiver.
        member = name
        callback = getattr(context, name)
    count = Signal._countTaken(callback, 2)
    try:
      signature = inspect.signature(callback)
    except (TypeError, ValueError):
      #  A callable Python cannot read the parameters of is handed the
      #  request and the stage.
      signature = None
    if signature is not None and Signal._findDispatcher(callback) is None:
      try:
        signature.bind(*('request', 'stage')[:count])
      except TypeError as typeError:
        infoSpec = """Qt's 'setNetworkRequestModifier' takes a function
        it can call with the QNetworkRequest and the QAbstractOAuth.Stage,
        or with the first of them, and %r cannot be called so: %s."""
        info = infoSpec % (callback, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    here = self.thread().uglySide.getAddress()
    if context.thread().uglySide.getAddress() != here:
      #  Qt takes no function with a context of another thread, and says
      #  so in a warning. It would never let go of a slot object handed
      #  over with it, so none is made.
      self.setNetworkRequestModifierImpl(context, None)
      return
    kept = callback if member is None else None
    if member is not None:
      contextClass = type(context)
      contextAddress = context.uglySide.getAddress()
    del callback

    def call(args: int) -> None:
      """Hands the function what Qt hands the slot object: 'args' is
      where the addresses of the request and of the stage stand, after
      the place of a return value."""
      size = ctypes.sizeof(ctypes.c_void_p)
      request = ctypes.c_void_p.from_address(args + size).value
      stage = ctypes.c_void_p.from_address(args + 2 * size).value
      handed = (
          #  Qt's own, which the function changes in place.
          CuteMixin._cuteOfHanded(
              'address', 'QtNetwork:QNetworkRequest', request),
          QAbstractOAuth.Stage(ctypes.c_int.from_address(stage).value),
      )
      function = kept
      if function is None:
        function = getattr(contextClass._cuteAt(contextAddress), member)
      function(*handed[:count])

    state = globals().get('__request_modifiers__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only addresses:
      #  what each slot object calls, by the address of the slot object,
      #  and the one function of C all of them have.
      held = dict()

      def run(which: int, this: int, receiver: int, args: int,
              ret: int) -> None:
        """Qt's 'ImplFn' of every slot object made here: called with 0
        to remove the slot object at 'this', with 1 to call it, and with
        2 to compare it."""
        try:
          if which == 1:
            if not Rituals.hasKeptException():
              held[this](args)
          elif which == 0:
            held.pop(this, None)
            Rituals.callFrom(
                'QtCore', 'ritual_ZN9QtPrivate15QSlotObjectBaseD1Ev', this)
          elif which == 2 and ret:
            #  Qt compares slot objects to end a connection by a function
            #  of C++, which none of these is.
            ctypes.c_bool.from_address(ret).value = False
        except BaseException as exception:
          Rituals.keepException(exception)

      implShape = ctypes.CFUNCTYPE(
          None, ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p,
          ctypes.c_void_p, ctypes.c_void_p)
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault(
          '__request_modifiers__', (held, implShape(run)))
    held, run = state
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QtPrivate15QSlotObjectBaseC1EPFviPS0_P7QObjectPPvPbE',
        ctypes.cast(run, ctypes.c_void_p).value)
    held[address] = call
    slot = QtPrivate.QSlotObjectBase._cuteAt(address)
    try:
      self.setNetworkRequestModifierImpl(context, slot)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      slot.destroyIfLastRef()
      raise
