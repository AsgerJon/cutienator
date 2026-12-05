"""
QAbstractOAuth2Private binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetworkAuth/6.12.0/QtNetworkAuth/private/qabstractoauth2_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QAbstractOAuth2Private to be private: it declares the class in a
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
from ..QtCore import QMap, QSet
from . import QAbstractOAuth, QAbstractOAuth2, QAbstractOAuthPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QDateTime, QLatin1String, QObject, QUrl
  from ..QtCore import QVariant
  from ..QtNetwork import QNetworkRequest
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QDateTime = WAIT['QDateTime']
  QLatin1String = WAIT['QLatin1String']
  QNetworkRequest = WAIT['QNetworkRequest']
  QObject = WAIT['QObject']
  QUrl = WAIT['QUrl']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractOAuth2Private(QAbstractOAuthPrivate):
  """
  The cute side of Qt's QAbstractOAuth2Private: a plain Python object
  standing in front of one C++ QAbstractOAuth2Private.

  It is built on the cute 'QAbstractOAuthPrivate', as Qt's
  QAbstractOAuth2Private is built on Qt's QAbstractOAuthPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractOAuth2Private that has a ritual and that
  Python can call so far, 16 names in all: 'q_func', 'setExpiresAt',
  'setGrantedScopeTokens', 'joinedScope', 'generateRandomState',
  'generateNonce', 'createRequest', 'authorizationShouldIncludeNonce',
  'setIdToken', '_q_tokenRequestFailed', 'handleRfcErrorResponseIfPresent',
  'createRefreshRequestAndBody', 'logAuthorizationStageWarning',
  'logTokenStageWarning', 'callNetworkRequestModifier',
  'verifyThreadAffinity'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QAbstractOAuth2Private that Python can read are attributes, 20 in all:
  'clientIdentifierSharedKey', 'requestedScopeTokens', 'grantedScopeTokens',
  'state', 'userAgent', 'responseType', 'bearerFormat', 'expiresAtUtc',
  'refreshToken', 'refreshLeadTime', 'legacyScope',
  'legacyScopeWasSetByUser', 'autoRefresh', 'nonceMode', 'nonce', 'idToken',
  'tokenType', 'tokenUrl', 'tokenLifetime', 'sslConfiguration'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractOAuth2 *QAbstractOAuth2Private::q_func() const':
    takes in Python what 'QAbstractOAuth2 *QAbstractOAuth2Private::q_func()'
    takes.
  - Qt's 'QAbstractOAuth2Private::QAbstractOAuth2Private(const
    std::pair<QString, QString> &clientCredentials, const QUrl
    &authorizationUrl, QNetworkAccessManager *manager)': names
    'std::pair<QString, QString>', which has no cute class yet.
  - Qt's 'QAbstractOAuth2Private::~QAbstractOAuth2Private()': the destructor:
    Python never removes a C++ QAbstractOAuth2Private.
  - Qt's 'writes the data member std::chrono::seconds
    QAbstractOAuth2Private::refreshLeadTime': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member std::optional<QSslConfiguration>
    QAbstractOAuth2Private::sslConfiguration': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  7 of the 27 functions Qt declares: 4 leans on 'QAbstractOAuth2Private; 3
  Qt's library has no name for it, and its code in Qt's source does not
  compile apart from its file.

  What to expect
  --------------

  - The C++ QAbstractOAuth2Private is created at the first use, not by
    'QAbstractOAuth2Private(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractOAuth2Private.
  - Each name of Qt's QAbstractOAuth2Private that has no cute function yet,
    '__init__', '_q_tokenRequestFinished', 'checkRequestedScopeTokenValid',
    'checkRequestedScopeTokensValid', 'initializeRefreshHandling',
    'splitScope', 'updateRefreshTimer', 'warnOnInvalidScopeToken', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QAbstractOAuth2Private, each a class in
  #  here as in C++.

  class CallerInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QAbstractOAuth2Private::CallerInfo: a plain Python
    object standing in front of one C++ QAbstractOAuth2Private::CallerInfo.

    What exists
    -----------

    No function of Qt's QAbstractOAuth2Private::CallerInfo yet. It can be
    made from Python, in 1 way; see '__init__'.

    What to expect
    --------------

    - The C++ QAbstractOAuth2Private::CallerInfo is created at the first use,
      not by 'QAbstractOAuth2Private::CallerInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QAbstractOAuth2Private::CallerInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QAbstractOAuth2Private::CallerInfo'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QAbstractOAuth2Private::CallerInfo::CallerInfo()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstractoauth2private-callerinfo.html
      """
      #  QAbstractOAuth2Private::CallerInfo::CallerInfo()
      self._noteCreation(
          QAbstractOAuth2Private.CallerInfo, lambda: Rituals.callFrom(
              'QtNetworkAuth',
              'ritual_ZN22QAbstractOAuth2Private10CallerInfoC1Ev',
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class RequestAndBody(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QAbstractOAuth2Private::RequestAndBody: a plain
    Python object standing in front of one C++
    QAbstractOAuth2Private::RequestAndBody.

    C++ hands a QAbstractOAuth2Private::RequestAndBody around as a copy, so
    every C++ QAbstractOAuth2Private::RequestAndBody behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QAbstractOAuth2Private::RequestAndBody yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QAbstractOAuth2Private::RequestAndBody that Python can read are
    attributes, 2 in all: 'request', 'body'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QAbstractOAuth2Private::RequestAndBody::~RequestAndBody()': the
      destructor: Python removes its C++
      QAbstractOAuth2Private::RequestAndBody by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QAbstractOAuth2Private::RequestAndBody is created at the first
      use, not by 'QAbstractOAuth2Private::RequestAndBody(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QAbstractOAuth2Private::RequestAndBody back gives a
      copy the ritual made for Python, in a new cute
      QAbstractOAuth2Private::RequestAndBody.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QAbstractOAuth2Private::RequestAndBody'

    #  Qt's '~QAbstractOAuth2Private::RequestAndBody()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QAbstractOAuth2Private::RequestAndBody behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN22QAbstractOAuth2Private14RequestAndBodyD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QAbstractOAuth2Private::RequestAndBody, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    request = Field()
    body = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @request.GET
    def _getRequest(self) -> QNetworkRequest:
      """
      Reads Qt's data member 'QNetworkRequest
      QAbstractOAuth2Private::RequestAndBody::request' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QAbstractOAuth2Private::RequestAndBody. It keeps this
      object alive while it is held.
      """
      #  reads the data member QNetworkRequest
      #      QAbstractOAuth2Private::RequestAndBody::request
      address = self.uglySide.call(
          'ritual_get_22QAbstractOAuth2Private14RequestAndBody7request',
      )
      from ..QtNetwork import QNetworkRequest
      return QNetworkRequest._cuteInside(address, self)

    @body.GET
    def _getBody(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QAbstractOAuth2Private::RequestAndBody::body' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QAbstractOAuth2Private::RequestAndBody. It keeps this object alive
      while it is held.
      """
      #  reads the data member QByteArray
      #      QAbstractOAuth2Private::RequestAndBody::body
      address = self.uglySide.call(
          'ritual_get_22QAbstractOAuth2Private14RequestAndBody4body',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @request.SET
    def _setRequest(self, value: QNetworkRequest) -> None:
      """
      Writes Qt's data member 'QNetworkRequest
      QAbstractOAuth2Private::RequestAndBody::request'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtNetwork import QNetworkRequest
      if not isinstance(value, QNetworkRequest):
        raise TypeException('request', value, QNetworkRequest)
      #  writes the data member QNetworkRequest
      #      QAbstractOAuth2Private::RequestAndBody::request
      self.uglySide.call(
          'ritual_set_22QAbstractOAuth2Private14RequestAndBody7request',
          self._valueOf(value),
      )

    @body.SET
    def _setBody(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QAbstractOAuth2Private::RequestAndBody::body'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('body', value, QByteArray)
      #  writes the data member QByteArray
      #      QAbstractOAuth2Private::RequestAndBody::body
      self.uglySide.call(
          'ritual_set_22QAbstractOAuth2Private14RequestAndBody4body',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RequestAndBody:
      """
      Gives a new QAbstractOAuth2Private::RequestAndBody made by Qt's copy
      constructor: a C++ QAbstractOAuth2Private::RequestAndBody of its own,
      which Python owns, holding what this one holds.
      """
      return QAbstractOAuth2Private.RequestAndBody(self)

    def __deepcopy__(self, memo: dict) -> RequestAndBody:
      """As '__copy__': C++ copies a QAbstractOAuth2Private::RequestAndBody whole."""
      return QAbstractOAuth2Private.RequestAndBody(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QAbstractOAuth2Private::RequestAndBody::RequestAndBody()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstractoauth2private-requestandbody.html
      """
      #  QAbstractOAuth2Private::RequestAndBody::RequestAndBody()
      self._noteCreation(
          QAbstractOAuth2Private.RequestAndBody, lambda: Rituals.callFrom(
              'QtNetworkAuth',
              'ritual_ZN22QAbstractOAuth2Private14RequestAndBodyC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QAbstractOAuth2Private.RequestAndBody) -> None:
      """
      Notes what was given, for Qt's
      'QAbstractOAuth2Private::RequestAndBody::RequestAndBody(const
      QAbstractOAuth2Private::RequestAndBody &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstractoauth2private-requestandbody.html

      Parameters
      ----------

      other : QAbstractOAuth2Private.RequestAndBody
        Passed on as a value: Qt reads the C++
        QAbstractOAuth2Private::RequestAndBody, which stays Python's own.
      """
      #  QAbstractOAuth2Private::RequestAndBody::RequestAndBody(const
      #      QAbstractOAuth2Private::RequestAndBody &other)
      self._noteCreation(
          QAbstractOAuth2Private.RequestAndBody, lambda: Rituals.callFrom(
              'QtNetworkAuth',
              'ritual_ZN22QAbstractOAuth2Private14RequestAndBodyC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSet[QByteArray])
  def joinedScope(scopeTokens: QSet[QByteArray]) -> str:
    """
    Calls Qt's 'QString QAbstractOAuth2Private::joinedScope(const
    QSet<QByteArray> &scopeTokens)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html#joinedScope

    Parameters
    ----------

    scopeTokens : QSet[QByteArray]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth2Private::joinedScope(const QSet<QByteArray>
    #      &scopeTokens)
    return Rituals.callFrom(
        'QtNetworkAuth',
        'ritual_ZN22QAbstractOAuth2Private11joinedScopeERK4QSetI10QByteArra'
        'yE',
        CuteMixin._valueOf(scopeTokens),
    )

  @staticmethod
  def generateRandomState() -> str:
    """
    Calls Qt's 'QString QAbstractOAuth2Private::generateRandomState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html#generateRandomState

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth2Private::generateRandomState()
    return Rituals.callFrom(
        'QtNetworkAuth',
        'ritual_ZN22QAbstractOAuth2Private19generateRandomStateEv',
    )

  @staticmethod
  def generateNonce() -> str:
    """
    Calls Qt's 'QString QAbstractOAuth2Private::generateNonce()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html#generateNonce

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QAbstractOAuth2Private::generateNonce()
    return Rituals.callFrom(
        'QtNetworkAuth',
        'ritual_ZN22QAbstractOAuth2Private13generateNonceEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractOAuth2Private'

  #  A C++ QAbstractOAuth2Private Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractOAuth2Private'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractOAuth2Private, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  clientIdentifierSharedKey = Field()
  requestedScopeTokens = Field()
  grantedScopeTokens = Field()
  state = Field()
  userAgent = Field()
  responseType = Field()
  bearerFormat = Field()
  expiresAtUtc = Field()
  refreshToken = Field()
  refreshLeadTime = Field()
  legacyScope = Field()
  legacyScopeWasSetByUser = Field()
  autoRefresh = Field()
  nonceMode = Field()
  nonce = Field()
  idToken = Field()
  tokenType = Field()
  tokenUrl = Field()
  tokenLifetime = Field()
  sslConfiguration = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clientIdentifierSharedKey.GET
  def _getClientIdentifierSharedKey(self) -> str:
    """
    Reads Qt's data member 'QString
    QAbstractOAuth2Private::clientIdentifierSharedKey'.
    """
    #  reads the data member QString
    #      QAbstractOAuth2Private::clientIdentifierSharedKey
    return self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private25clientIdentifierSharedKey',
    )

  @requestedScopeTokens.GET
  def _getRequestedScopeTokens(self) -> QSet[QByteArray]:
    """
    Reads Qt's data member 'QSet<QByteArray>
    QAbstractOAuth2Private::requestedScopeTokens' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstractOAuth2Private. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QByteArray>
    #      QAbstractOAuth2Private::requestedScopeTokens
    address = self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private20requestedScopeTokens',
    )
    from ..QtCore import QByteArray
    return QSet[QByteArray]._cuteInside(address, self)

  @grantedScopeTokens.GET
  def _getGrantedScopeTokens(self) -> QSet[QByteArray]:
    """
    Reads Qt's data member 'QSet<QByteArray>
    QAbstractOAuth2Private::grantedScopeTokens' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstractOAuth2Private. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QByteArray>
    #      QAbstractOAuth2Private::grantedScopeTokens
    address = self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private18grantedScopeTokens',
    )
    from ..QtCore import QByteArray
    return QSet[QByteArray]._cuteInside(address, self)

  @state.GET
  def _getState(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractOAuth2Private::state'.
    """
    #  reads the data member QString QAbstractOAuth2Private::state
    return self.uglySide.call('ritual_get_22QAbstractOAuth2Private5state')

  @userAgent.GET
  def _getUserAgent(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractOAuth2Private::userAgent'.
    """
    #  reads the data member QString QAbstractOAuth2Private::userAgent
    return self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private9userAgent',
    )

  @responseType.GET
  def _getResponseType(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractOAuth2Private::responseType'.
    """
    #  reads the data member QString QAbstractOAuth2Private::responseType
    return self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private12responseType',
    )

  @bearerFormat.GET
  def _getBearerFormat(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractOAuth2Private::bearerFormat'.
    """
    #  reads the data member const QString
    #      QAbstractOAuth2Private::bearerFormat
    return self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private12bearerFormat',
    )

  @expiresAtUtc.GET
  def _getExpiresAtUtc(self) -> QDateTime:
    """
    Reads Qt's data member 'QDateTime QAbstractOAuth2Private::expiresAtUtc'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractOAuth2Private. It keeps this object
    alive while it is held.
    """
    #  reads the data member QDateTime QAbstractOAuth2Private::expiresAtUtc
    address = self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private12expiresAtUtc',
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteInside(address, self)

  @refreshToken.GET
  def _getRefreshToken(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractOAuth2Private::refreshToken'.
    """
    #  reads the data member QString QAbstractOAuth2Private::refreshToken
    return self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private12refreshToken',
    )

  @refreshLeadTime.GET
  def _getRefreshLeadTime(self) -> int:
    """
    Reads Qt's data member 'std::chrono::seconds
    QAbstractOAuth2Private::refreshLeadTime'.
    """
    #  reads the data member std::chrono::seconds
    #      QAbstractOAuth2Private::refreshLeadTime
    return self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private15refreshLeadTime',
    )

  @legacyScope.GET
  def _getLegacyScope(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractOAuth2Private::legacyScope'.
    """
    #  reads the data member QString QAbstractOAuth2Private::legacyScope
    return self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private11legacyScope',
    )

  @legacyScopeWasSetByUser.GET
  def _getLegacyScopeWasSetByUser(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractOAuth2Private::legacyScopeWasSetByUser'.
    """
    #  reads the data member bool
    #      QAbstractOAuth2Private::legacyScopeWasSetByUser
    return self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private23legacyScopeWasSetByUser',
    )

  @autoRefresh.GET
  def _getAutoRefresh(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractOAuth2Private::autoRefresh'.
    """
    #  reads the data member bool QAbstractOAuth2Private::autoRefresh
    return self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private11autoRefresh',
    )

  @nonceMode.GET
  def _getNonceMode(self) -> QAbstractOAuth2.NonceMode:
    """
    Reads Qt's data member 'QAbstractOAuth2::NonceMode
    QAbstractOAuth2Private::nonceMode'.
    """
    #  reads the data member QAbstractOAuth2::NonceMode
    #      QAbstractOAuth2Private::nonceMode
    return QAbstractOAuth2.NonceMode(self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private9nonceMode',
    ))

  @nonce.GET
  def _getNonce(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractOAuth2Private::nonce'.
    """
    #  reads the data member QString QAbstractOAuth2Private::nonce
    return self.uglySide.call('ritual_get_22QAbstractOAuth2Private5nonce')

  @idToken.GET
  def _getIdToken(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractOAuth2Private::idToken'.
    """
    #  reads the data member QString QAbstractOAuth2Private::idToken
    return self.uglySide.call('ritual_get_22QAbstractOAuth2Private7idToken')

  @tokenType.GET
  def _getTokenType(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractOAuth2Private::tokenType'.
    """
    #  reads the data member QString QAbstractOAuth2Private::tokenType
    return self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private9tokenType',
    )

  @tokenUrl.GET
  def _getTokenUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QAbstractOAuth2Private::tokenUrl' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QAbstractOAuth2Private. It keeps this object alive while it
    is held.
    """
    #  reads the data member QUrl QAbstractOAuth2Private::tokenUrl
    address = self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private8tokenUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @tokenLifetime.GET
  def _getTokenLifetime(self) -> int:
    """
    Reads Qt's data member 'qlonglong QAbstractOAuth2Private::tokenLifetime'.
    """
    #  reads the data member qlonglong QAbstractOAuth2Private::tokenLifetime
    return self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private13tokenLifetime',
    )

  @sslConfiguration.GET
  def _getSslConfiguration(self) -> Optional[QSslConfiguration]:
    """
    Reads Qt's data member 'std::optional<QSslConfiguration>
    QAbstractOAuth2Private::sslConfiguration'.
    """
    #  reads the data member std::optional<QSslConfiguration>
    #      QAbstractOAuth2Private::sslConfiguration
    address = self.uglySide.call(
        'ritual_get_22QAbstractOAuth2Private16sslConfiguration',
    )
    if address is None:
      return None
    from ..QtNetwork import QSslConfiguration
    return QSslConfiguration._cuteOwning(address)

  def authorizationShouldIncludeNonce(self) -> bool:
    """
    Calls Qt's 'bool
    QAbstractOAuth2Private::authorizationShouldIncludeNonce() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html
    """
    #  bool QAbstractOAuth2Private::authorizationShouldIncludeNonce() const
    return self.uglySide.call(
        'ritual_ZNK22QAbstractOAuth2Private31authorizationShouldIncludeNonc'
        'eEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clientIdentifierSharedKey.SET
  def _setClientIdentifierSharedKey(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QAbstractOAuth2Private::clientIdentifierSharedKey'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('clientIdentifierSharedKey', value, str)
    #  writes the data member QString
    #      QAbstractOAuth2Private::clientIdentifierSharedKey
    self.uglySide.call(
        'ritual_set_22QAbstractOAuth2Private25clientIdentifierSharedKey',
        value,
    )

  @requestedScopeTokens.SET
  def _setRequestedScopeTokens(self, value: QSet[QByteArray]) -> None:
    """
    Writes Qt's data member 'QSet<QByteArray>
    QAbstractOAuth2Private::requestedScopeTokens'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QSet[QByteArray](value)
    if not isinstance(value, QSet[QByteArray]):
      raise TypeException('requestedScopeTokens', value, QSet[QByteArray])
    #  writes the data member QSet<QByteArray>
    #      QAbstractOAuth2Private::requestedScopeTokens
    self.uglySide.call(
        'ritual_set_22QAbstractOAuth2Private20requestedScopeTokens',
        self._valueOf(value),
    )

  @grantedScopeTokens.SET
  def _setGrantedScopeTokens(self, value: QSet[QByteArray]) -> None:
    """
    Writes Qt's data member 'QSet<QByteArray>
    QAbstractOAuth2Private::grantedScopeTokens'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QSet[QByteArray](value)
    if not isinstance(value, QSet[QByteArray]):
      raise TypeException('grantedScopeTokens', value, QSet[QByteArray])
    #  writes the data member QSet<QByteArray>
    #      QAbstractOAuth2Private::grantedScopeTokens
    self.uglySide.call(
        'ritual_set_22QAbstractOAuth2Private18grantedScopeTokens',
        self._valueOf(value),
    )

  @state.SET
  def _setState(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractOAuth2Private::state'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('state', value, str)
    #  writes the data member QString QAbstractOAuth2Private::state
    self.uglySide.call('ritual_set_22QAbstractOAuth2Private5state', value)

  @userAgent.SET
  def _setUserAgent(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractOAuth2Private::userAgent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('userAgent', value, str)
    #  writes the data member QString QAbstractOAuth2Private::userAgent
    self.uglySide.call(
        'ritual_set_22QAbstractOAuth2Private9userAgent', value,
    )

  @responseType.SET
  def _setResponseType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractOAuth2Private::responseType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('responseType', value, str)
    #  writes the data member QString QAbstractOAuth2Private::responseType
    self.uglySide.call(
        'ritual_set_22QAbstractOAuth2Private12responseType', value,
    )

  @expiresAtUtc.SET
  def _setExpiresAtUtc(self, value: QDateTime) -> None:
    """
    Writes Qt's data member 'QDateTime QAbstractOAuth2Private::expiresAtUtc'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QDateTime
    if not isinstance(value, QDateTime):
      raise TypeException('expiresAtUtc', value, QDateTime)
    #  writes the data member QDateTime QAbstractOAuth2Private::expiresAtUtc
    self.uglySide.call(
        'ritual_set_22QAbstractOAuth2Private12expiresAtUtc',
        self._valueOf(value),
    )

  @refreshToken.SET
  def _setRefreshToken(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractOAuth2Private::refreshToken'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('refreshToken', value, str)
    #  writes the data member QString QAbstractOAuth2Private::refreshToken
    self.uglySide.call(
        'ritual_set_22QAbstractOAuth2Private12refreshToken', value,
    )

  @legacyScope.SET
  def _setLegacyScope(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractOAuth2Private::legacyScope'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('legacyScope', value, str)
    #  writes the data member QString QAbstractOAuth2Private::legacyScope
    self.uglySide.call(
        'ritual_set_22QAbstractOAuth2Private11legacyScope', value,
    )

  @legacyScopeWasSetByUser.SET
  def _setLegacyScopeWasSetByUser(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractOAuth2Private::legacyScopeWasSetByUser'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('legacyScopeWasSetByUser', value, bool)
    #  writes the data member bool
    #      QAbstractOAuth2Private::legacyScopeWasSetByUser
    self.uglySide.call(
        'ritual_set_22QAbstractOAuth2Private23legacyScopeWasSetByUser',
        value,
    )

  @autoRefresh.SET
  def _setAutoRefresh(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractOAuth2Private::autoRefresh'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoRefresh', value, bool)
    #  writes the data member bool QAbstractOAuth2Private::autoRefresh
    self.uglySide.call(
        'ritual_set_22QAbstractOAuth2Private11autoRefresh', value,
    )

  @nonceMode.SET
  def _setNonceMode(self, value: QAbstractOAuth2.NonceMode) -> None:
    """
    Writes Qt's data member 'QAbstractOAuth2::NonceMode
    QAbstractOAuth2Private::nonceMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractOAuth2.NonceMode):
      raise TypeException('nonceMode', value, QAbstractOAuth2.NonceMode)
    #  writes the data member QAbstractOAuth2::NonceMode
    #      QAbstractOAuth2Private::nonceMode
    self.uglySide.call(
        'ritual_set_22QAbstractOAuth2Private9nonceMode', value.value,
    )

  @nonce.SET
  def _setNonce(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractOAuth2Private::nonce'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('nonce', value, str)
    #  writes the data member QString QAbstractOAuth2Private::nonce
    self.uglySide.call('ritual_set_22QAbstractOAuth2Private5nonce', value)

  @idToken.SET
  def _setIdToken(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractOAuth2Private::idToken'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('idToken', value, str)
    #  writes the data member QString QAbstractOAuth2Private::idToken
    self.uglySide.call('ritual_set_22QAbstractOAuth2Private7idToken', value)

  @tokenType.SET
  def _setTokenType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractOAuth2Private::tokenType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('tokenType', value, str)
    #  writes the data member QString QAbstractOAuth2Private::tokenType
    self.uglySide.call(
        'ritual_set_22QAbstractOAuth2Private9tokenType', value,
    )

  @tokenUrl.SET
  def _setTokenUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QAbstractOAuth2Private::tokenUrl'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('tokenUrl', value, QUrl)
    #  writes the data member QUrl QAbstractOAuth2Private::tokenUrl
    self.uglySide.call(
        'ritual_set_22QAbstractOAuth2Private8tokenUrl', self._valueOf(value),
    )

  @tokenLifetime.SET
  def _setTokenLifetime(self, value: int) -> None:
    """
    Writes Qt's data member 'qlonglong
    QAbstractOAuth2Private::tokenLifetime'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tokenLifetime', value, int)
    #  writes the data member qlonglong QAbstractOAuth2Private::tokenLifetime
    self.uglySide.call(
        'ritual_set_22QAbstractOAuth2Private13tokenLifetime', value,
    )

  @overload(QDateTime)
  def setExpiresAt(self, expiration: QDateTime) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2Private::setExpiresAt(const QDateTime
    &expiration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html#setExpiresAt

    Parameters
    ----------

    expiration : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  void QAbstractOAuth2Private::setExpiresAt(const QDateTime &expiration)
    self.uglySide.call(
        'ritual_ZN22QAbstractOAuth2Private12setExpiresAtERK9QDateTime',
        self._valueOf(expiration),
    )

  @overload(QSet[QByteArray])
  def setGrantedScopeTokens(self, tokens: QSet[QByteArray]) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2Private::setGrantedScopeTokens(const
    QSet<QByteArray> &tokens)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html#setGrantedScopeTokens

    Parameters
    ----------

    tokens : QSet[QByteArray]
      Passed on as a set of Qt: Qt reads the C++ set, which stays Python's
      own. A set, frozenset, list or tuple of Python is made into one first,
      and refused when an element does not fit.
    """
    #  void QAbstractOAuth2Private::setGrantedScopeTokens(const
    #      QSet<QByteArray> &tokens)
    self.uglySide.call(
        'ritual_ZN22QAbstractOAuth2Private21setGrantedScopeTokensERK4QSetI1'
        '0QByteArrayE',
        self._valueOf(tokens),
    )

  @overload(str)
  def setIdToken(self, token: str) -> None:
    """
    Calls Qt's 'void QAbstractOAuth2Private::setIdToken(const QString
    &token)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html#setIdToken

    Parameters
    ----------

    token : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2Private::setIdToken(const QString &token)
    self.uglySide.call(
        'ritual_ZN22QAbstractOAuth2Private10setIdTokenERK7QString', token,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QAbstractOAuth2Private::QAbstractOAuth2Private(const
    std::pair<QString, QString> &clientCredentials, const QUrl
    &authorizationUrl, QNetworkAccessManager *manager)': names
    'std::pair<QString, QString>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QAbstractOAuth2Private.__init__' has no cute function yet. Qt's "
        "'QAbstractOAuth2Private::QAbstractOAuth2Private(const "
        "std::pair<QString, QString> &clientCredentials, const QUrl "
        "&authorizationUrl, QNetworkAccessManager *manager)': names "
        "'std::pair<QString, QString>', which has no cute class yet.")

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

  def q_func(self) -> Optional[QAbstractOAuth2]:
    """
    Calls Qt's 'QAbstractOAuth2 *QAbstractOAuth2Private::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractoauth2private.html#q_func

    Returns
    -------

    Optional[QAbstractOAuth2]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractOAuth2 *QAbstractOAuth2Private::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QAbstractOAuth2Private6q_funcEv',
    )
    return QAbstractOAuth2._cuteAt(address)

  @overload(QUrl)
  @overload(QUrl, int)
  @overload(QUrl, NoneType)
  def createRequest(
      self,
      url: QUrl,
      parameters: Optional[int] = None,
  ) -> QNetworkRequest:
    """
    Calls Qt's 'QNetworkRequest QAbstractOAuth2Private::createRequest(QUrl
    url, const QVariantMap *parameters)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html#createRequest

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    parameters : Optional[int]
      The address of a 'QVariantMap', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
      May be left out, as in Qt: it is then None.

    Returns
    -------

    QNetworkRequest
      A new cute QNetworkRequest around the copy Qt gave back. Python owns
      it.
    """
    #  QNetworkRequest QAbstractOAuth2Private::createRequest(QUrl url, const
    #      QVariantMap *parameters)
    address = self.uglySide.call(
        'ritual_ZN22QAbstractOAuth2Private13createRequestE4QUrlPK4QMapI7QSt'
        'ring8QVariantE',
        self._valueOf(url), parameters,
    )
    from ..QtNetwork import QNetworkRequest
    return QNetworkRequest._cuteOwning(address)

  @overload(QAbstractOAuth.Error, str)
  def _q_tokenRequestFailed(
      self,
      error: QAbstractOAuth.Error,
      errorString: str,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractOAuth2Private::_q_tokenRequestFailed(QAbstractOAuth::Error
    error, const QString &errorString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html#_q_tokenRequestFailed

    Parameters
    ----------

    error : QAbstractOAuth.Error
      Passed on as its number.

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAbstractOAuth2Private::_q_tokenRequestFailed(QAbstractOAuth::
    #      Error error, const QString &errorString)
    self.uglySide.call(
        'ritual_ZN22QAbstractOAuth2Private21_q_tokenRequestFailedEN14QAbstr'
        'actOAuth5ErrorERK7QString',
        error.value, errorString,
    )

  @overload(QMap[str, QVariant])
  def handleRfcErrorResponseIfPresent(
      self,
      data: QMap[str, QVariant],
  ) -> bool:
    """
    Calls Qt's 'bool
    QAbstractOAuth2Private::handleRfcErrorResponseIfPresent(const QVariantMap
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html

    Parameters
    ----------

    data : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  bool QAbstractOAuth2Private::handleRfcErrorResponseIfPresent(const
    #      QVariantMap &data)
    return self.uglySide.call(
        'ritual_ZN22QAbstractOAuth2Private31handleRfcErrorResponseIfPresent'
        'ERK4QMapI7QString8QVariantE',
        self._valueOf(data),
    )

  @overload(QUrl)
  def createRefreshRequestAndBody(self, url: QUrl) -> RequestAndBody:
    """
    Calls Qt's 'RequestAndBody
    QAbstractOAuth2Private::createRefreshRequestAndBody(const QUrl &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    RequestAndBody
      A new cute QAbstractOAuth2Private::RequestAndBody around the copy Qt
      gave back. Python owns it.
    """
    #  RequestAndBody
    #      QAbstractOAuth2Private::createRefreshRequestAndBody(const QUrl
    #      &url)
    address = self.uglySide.call(
        'ritual_ZN22QAbstractOAuth2Private27createRefreshRequestAndBodyERK4'
        'QUrl',
        self._valueOf(url),
    )
    return QAbstractOAuth2Private.RequestAndBody._cuteOwning(address)

  @overload(QLatin1String)
  def logAuthorizationStageWarning(self, message: QLatin1String) -> None:
    """
    Calls Qt's 'void
    QAbstractOAuth2Private::logAuthorizationStageWarning(QLatin1StringView
    message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html

    Parameters
    ----------

    message : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  void QAbstractOAuth2Private::logAuthorizationStageWarning(
    #      QLatin1StringView message)
    self.uglySide.call(
        'ritual_ZN22QAbstractOAuth2Private28logAuthorizationStageWarningE13'
        'QLatin1String',
        self._valueOf(message),
    )

  @overload(QLatin1String, int)
  def logAuthorizationStageWarning(
      self,
      message: QLatin1String,
      detail: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractOAuth2Private::logAuthorizationStageWarning(QLatin1StringView
    message, int detail)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html

    Parameters
    ----------

    message : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.

    detail : int
      Passed on as it is.
    """
    #  void QAbstractOAuth2Private::logAuthorizationStageWarning(
    #      QLatin1StringView message, int detail)
    self.uglySide.call(
        'ritual_ZN22QAbstractOAuth2Private28logAuthorizationStageWarningE13'
        'QLatin1Stringi',
        self._valueOf(message), detail,
    )

  @overload(QLatin1String)
  def logTokenStageWarning(self, message: QLatin1String) -> None:
    """
    Calls Qt's 'void
    QAbstractOAuth2Private::logTokenStageWarning(QLatin1StringView message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html#logTokenStageWarning

    Parameters
    ----------

    message : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  void QAbstractOAuth2Private::logTokenStageWarning(QLatin1StringView
    #      message)
    self.uglySide.call(
        'ritual_ZN22QAbstractOAuth2Private20logTokenStageWarningE13QLatin1S'
        'tring',
        self._valueOf(message),
    )

  @overload(QNetworkRequest, QAbstractOAuth.Stage)
  def callNetworkRequestModifier(
      self,
      request: QNetworkRequest,
      stage: QAbstractOAuth.Stage,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractOAuth2Private::callNetworkRequestModifier(QNetworkRequest
    &request, QAbstractOAuth::Stage stage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    stage : QAbstractOAuth.Stage
      Passed on as its number.
    """
    #  void
    #      QAbstractOAuth2Private::callNetworkRequestModifier(QNetworkRequest
    #      &request, QAbstractOAuth::Stage stage)
    self.uglySide.call(
        'ritual_ZN22QAbstractOAuth2Private26callNetworkRequestModifierER15Q'
        'NetworkRequestN14QAbstractOAuth5StageE',
        self._addressOf(request), stage.value,
    )

  @overload(QObject)
  @overload(NoneType)
  def verifyThreadAffinity(self, contextObject: Optional[QObject]) -> bool:
    """
    Calls Qt's 'bool QAbstractOAuth2Private::verifyThreadAffinity(const
    QObject *contextObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractoauth2private.html#verifyThreadAffinity

    Parameters
    ----------

    contextObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QAbstractOAuth2Private::verifyThreadAffinity(const QObject
    #      *contextObject)
    return self.uglySide.call(
        'ritual_ZN22QAbstractOAuth2Private20verifyThreadAffinityEPK7QObject',
        self._addressOf(contextObject, 'QObject'),
    )

  @staticmethod
  def _q_tokenRequestFinished(*__, **_) -> Never:
    """
    Qt's 'void QAbstractOAuth2Private::_q_tokenRequestFinished(const
    QVariantMap &values)': leans on
    'QAbstractOAuth2Private::warnOnInvalidScopeToken(QStringView)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractOAuth2Private._q_tokenRequestFinished' has no cute "
        "function yet. Qt's 'void "
        "QAbstractOAuth2Private::_q_tokenRequestFinished(const QVariantMap "
        "&values)': leans on "
        "'QAbstractOAuth2Private::warnOnInvalidScopeToken(QStringView)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def checkRequestedScopeTokenValid(*__, **_) -> Never:
    """
    Qt's 'bool
    QAbstractOAuth2Private::checkRequestedScopeTokenValid(QByteArrayView
    token)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'lcOAuth2Validation'.
    """
    raise NotImplementedError(
        "'QAbstractOAuth2Private.checkRequestedScopeTokenValid' has no cute "
        "function yet. Qt's 'bool "
        "QAbstractOAuth2Private::checkRequestedScopeTokenValid(QByteArrayVie"
        "w token)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'lcOAuth2Validation'.")

  @staticmethod
  def checkRequestedScopeTokensValid(*__, **_) -> Never:
    """
    Qt's 'bool QAbstractOAuth2Private::checkRequestedScopeTokensValid(const
    QSet<QByteArray> &tokens)': leans on
    'QAbstractOAuth2Private::checkRequestedScopeTokenValid(QByteArrayView)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractOAuth2Private.checkRequestedScopeTokensValid' has no "
        "cute function yet. Qt's 'bool "
        "QAbstractOAuth2Private::checkRequestedScopeTokensValid(const "
        "QSet<QByteArray> &tokens)': leans on "
        "'QAbstractOAuth2Private::checkRequestedScopeTokenValid(QByteArrayVi"
        "ew)', which Qt's source does not mark for use from outside Qt and "
        "has no code for that could be taken.")

  @staticmethod
  def initializeRefreshHandling(*__, **_) -> Never:
    """
    Qt's 'void QAbstractOAuth2Private::initializeRefreshHandling()': leans on
    'QAbstractOAuth2Private::updateRefreshTimer(bool)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QAbstractOAuth2Private.initializeRefreshHandling' has no cute "
        "function yet. Qt's 'void "
        "QAbstractOAuth2Private::initializeRefreshHandling()': leans on "
        "'QAbstractOAuth2Private::updateRefreshTimer(bool)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def splitScope(*__, **_) -> Never:
    """
    Qt's 'QSet<QByteArray> QAbstractOAuth2Private::splitScope(QStringView
    scope)': leans on
    'QAbstractOAuth2Private::warnOnInvalidScopeToken(QStringView)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QAbstractOAuth2Private.splitScope' has no cute function yet. Qt's "
        "'QSet<QByteArray> QAbstractOAuth2Private::splitScope(QStringView "
        "scope)': leans on "
        "'QAbstractOAuth2Private::warnOnInvalidScopeToken(QStringView)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def updateRefreshTimer(*__, **_) -> Never:
    """
    Qt's 'void QAbstractOAuth2Private::updateRefreshTimer(bool
    clientSideUpdate)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: no matching literal operator
    for call to 'operator""s' with argument of type 'unsigned long long' or
    'const char *', and no matching literal operator template.
    """
    raise NotImplementedError(
        "'QAbstractOAuth2Private.updateRefreshTimer' has no cute function "
        "yet. Qt's 'void QAbstractOAuth2Private::updateRefreshTimer(bool "
        "clientSideUpdate)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: no matching "
        "literal operator for call to 'operator\"\"s' with argument of type "
        "'unsigned long long' or 'const char *', and no matching literal "
        "operator template.")

  @staticmethod
  def warnOnInvalidScopeToken(*__, **_) -> Never:
    """
    Qt's 'void QAbstractOAuth2Private::warnOnInvalidScopeToken(QStringView
    token)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'lcOAuth2Validation'.
    """
    raise NotImplementedError(
        "'QAbstractOAuth2Private.warnOnInvalidScopeToken' has no cute "
        "function yet. Qt's 'void "
        "QAbstractOAuth2Private::warnOnInvalidScopeToken(QStringView "
        "token)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'lcOAuth2Validation'.")
