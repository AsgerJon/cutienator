"""
QHttpNetworkConnectionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhttpnetworkconnection_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QHttpNetworkConnectionPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QAbstractSocket, QHttpNetworkConnection, QNetworkReply

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QIODevice, QUrl
  from . import QAuthenticator, QHttpNetworkConnectionChannel
  from . import QHttpNetworkReply, QHttpNetworkRequest, QNetworkProxy
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAuthenticator = WAIT['QAuthenticator']
  QHttpNetworkConnectionChannel = WAIT['QHttpNetworkConnectionChannel']
  QHttpNetworkReply = WAIT['QHttpNetworkReply']
  QHttpNetworkRequest = WAIT['QHttpNetworkRequest']
  QIODevice = WAIT['QIODevice']
  QNetworkProxy = WAIT['QNetworkProxy']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpNetworkConnectionPrivate(QObjectPrivate):
  """
  The cute side of Qt's QHttpNetworkConnectionPrivate: a plain Python object
  standing in front of one C++ QHttpNetworkConnectionPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QHttpNetworkConnectionPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QHttpNetworkConnectionPrivate that has a ritual and
  that Python can call so far, 21 names in all: 'q_func', 'init',
  'pauseConnection', 'resumeConnection', 'indexOf', 'fillHttp2Queue',
  'dequeueRequest', 'predictNextRequest', 'predictNextRequestsReply',
  'readMoreLater', 'copyCredentials', 'networkLayerDetected',
  'createAuthorization', 'errorDetail', 'removeReply',
  'uncompressedBytesAvailable', 'uncompressedBytesAvailableNextBlock',
  'emitReplyError', 'handleAuthenticateChallenge', 'parseRedirectResponse',
  'emitProxyAuthenticationRequired'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QHttpNetworkConnectionPrivate that Python can read are attributes, 16
  in all: 'state', 'networkLayerState', 'hostName', 'port', 'encrypt',
  'isLocalSocket', 'delayIpv4', 'activeChannelCount', 'channelCount',
  'channels', 'networkProxy', 'preConnectRequests', 'connectionType',
  'http2Parameters', 'peerVerifyName', 'tcpKeepAliveConfiguration'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QHttpNetworkConnection
    *QHttpNetworkConnectionPrivate::q_func() const': takes in Python what
    'QHttpNetworkConnection *QHttpNetworkConnectionPrivate::q_func()' takes.
  - Qt's 'QHttpNetworkConnectionPrivate::~QHttpNetworkConnectionPrivate()':
    the destructor: Python never removes a C++ QHttpNetworkConnectionPrivate.
  - Qt's 'void QHttpNetworkConnectionPrivate::requeueRequest(const
    HttpMessagePair &pair)': names 'HttpMessagePair', which has no cute class
    yet.
  - Qt's 'void QHttpNetworkConnectionPrivate::prepareRequest(HttpMessagePair
    &request)': names 'HttpMessagePair', which has no cute class yet.
  - Qt's 'void QHttpNetworkConnectionPrivate::updateChannel(int i, const
    HttpMessagePair &messagePair)': names 'HttpMessagePair', which has no
    cute class yet.
  - Qt's 'bool
    QHttpNetworkConnectionPrivate::fillPipeline(QList<HttpMessagePair>
    &queue, QHttpNetworkConnectionChannel &channel)': names
    'QList<HttpMessagePair>', which has no cute class yet.

  What has no ritual
  ------------------

  13 of the 41 functions Qt declares: 5 leans on 'QHttp2ProtocolHandler; 4
  forbidden; 3 leans on 'QHttpNetworkConnectionPrivate; 1 leans on 'vtable
  for QHttpNetworkConnectionChannel', which Qt's source does not mark for use
  from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QHttpNetworkConnectionPrivate is created at the first use, not by
    'QHttpNetworkConnectionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHttpNetworkConnectionPrivate.
  - Each name of Qt's QHttpNetworkConnectionPrivate that has no cute function
    yet, '__init__', '_q_connectDelayedChannel', '_q_hostLookupFinished',
    '_q_startNextRequest', 'fillPipeline', 'prepareRequest', 'queueRequest',
    'requeueRequest', 'shouldEmitChannelError', 'startHostInfoLookup',
    'startNetworkLayerStateLookup', 'updateChannel', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  - Qt's QHttpNetworkConnectionPrivate has static functions beside functions
    of the object at 'parseRedirectResponse'. Through an object, as in C++, a
    call only a static function takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QHttpNetworkConnectionPrivate, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class ConnectionState(CuteNum):
    """
    The enum 'QHttpNetworkConnectionPrivate::ConnectionState' of Qt, with the
    2 names Qt gives in it.
    """

    RunningState = Kee[int](0)
    PausedState = Kee[int](1)

  class NetworkLayerPreferenceState(CuteNum):
    """
    The enum 'QHttpNetworkConnectionPrivate::NetworkLayerPreferenceState' of
    Qt, with the 5 names Qt gives in it.
    """

    Unknown = Kee[int](0)
    HostLookupPending = Kee[int](1)
    IPv4 = Kee[int](2)
    IPv6 = Kee[int](3)
    IPv4or6 = Kee[int](4)

  #  The classes Qt writes inside QHttpNetworkConnectionPrivate, each a class
  #  in here as in C++.

  class ParseRedirectResult(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QHttpNetworkConnectionPrivate::ParseRedirectResult:
    a plain Python object standing in front of one C++
    QHttpNetworkConnectionPrivate::ParseRedirectResult.

    C++ hands a QHttpNetworkConnectionPrivate::ParseRedirectResult around as
    a copy, so every C++ QHttpNetworkConnectionPrivate::ParseRedirectResult
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QHttpNetworkConnectionPrivate::ParseRedirectResult
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QHttpNetworkConnectionPrivate::ParseRedirectResult that
    Python can read are attributes, 2 in all: 'redirectUrl', 'errorCode'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QHttpNetworkConnectionPrivate::ParseRedirectResult::
      ~ParseRedirectResult()': the destructor: Python removes its C++
      QHttpNetworkConnectionPrivate::ParseRedirectResult by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QHttpNetworkConnectionPrivate::ParseRedirectResult is created
      at the first use, not by
      'QHttpNetworkConnectionPrivate::ParseRedirectResult(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QHttpNetworkConnectionPrivate::ParseRedirectResult
      back gives a copy the ritual made for Python, in a new cute
      QHttpNetworkConnectionPrivate::ParseRedirectResult.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QHttpNetworkConnectionPrivate::ParseRedirectResult'

    #  Qt's '~QHttpNetworkConnectionPrivate::ParseRedirectResult()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QHttpNetworkConnectionPrivate::ParseRedirectResult behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QHttpNetworkConnectionPrivate19ParseRedirectResultD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QHttpNetworkConnectionPrivate::ParseRedirectResult, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    redirectUrl = Field()
    errorCode = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @redirectUrl.GET
    def _getRedirectUrl(self) -> QUrl:
      """
      Reads Qt's data member 'QUrl
      QHttpNetworkConnectionPrivate::ParseRedirectResult::redirectUrl' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QHttpNetworkConnectionPrivate::ParseRedirectResult. It keeps this
      object alive while it is held.
      """
      #  reads the data member QUrl
      #      QHttpNetworkConnectionPrivate::ParseRedirectResult::redirectUrl
      address = self.uglySide.call(
          'ritual_get_29QHttpNetworkConnectionPrivate19ParseRedirectResult1'
          '1redirectUrl',
      )
      from ..QtCore import QUrl
      return QUrl._cuteInside(address, self)

    @errorCode.GET
    def _getErrorCode(self) -> QNetworkReply.NetworkError:
      """
      Reads Qt's data member 'QNetworkReply::NetworkError
      QHttpNetworkConnectionPrivate::ParseRedirectResult::errorCode'.
      """
      #  reads the data member QNetworkReply::NetworkError
      #      QHttpNetworkConnectionPrivate::ParseRedirectResult::errorCode
      return QNetworkReply.NetworkError(self.uglySide.call(
          'ritual_get_29QHttpNetworkConnectionPrivate19ParseRedirectResult9'
          'errorCode',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @redirectUrl.SET
    def _setRedirectUrl(self, value: QUrl) -> None:
      """
      Writes Qt's data member 'QUrl
      QHttpNetworkConnectionPrivate::ParseRedirectResult::redirectUrl'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QUrl
      if not isinstance(value, QUrl):
        raise TypeException('redirectUrl', value, QUrl)
      #  writes the data member QUrl
      #      QHttpNetworkConnectionPrivate::ParseRedirectResult::redirectUrl
      self.uglySide.call(
          'ritual_set_29QHttpNetworkConnectionPrivate19ParseRedirectResult1'
          '1redirectUrl',
          self._valueOf(value),
      )

    @errorCode.SET
    def _setErrorCode(self, value: QNetworkReply.NetworkError) -> None:
      """
      Writes Qt's data member 'QNetworkReply::NetworkError
      QHttpNetworkConnectionPrivate::ParseRedirectResult::errorCode'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QNetworkReply.NetworkError):
        raise TypeException('errorCode', value, QNetworkReply.NetworkError)
      #  writes the data member QNetworkReply::NetworkError
      #      QHttpNetworkConnectionPrivate::ParseRedirectResult::errorCode
      self.uglySide.call(
          'ritual_set_29QHttpNetworkConnectionPrivate19ParseRedirectResult9'
          'errorCode',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ParseRedirectResult:
      """
      Gives a new QHttpNetworkConnectionPrivate::ParseRedirectResult made by
      Qt's copy constructor: a C++
      QHttpNetworkConnectionPrivate::ParseRedirectResult of its own, which
      Python owns, holding what this one holds.
      """
      return QHttpNetworkConnectionPrivate.ParseRedirectResult(self)

    def __deepcopy__(self, memo: dict) -> ParseRedirectResult:
      """As '__copy__': C++ copies a QHttpNetworkConnectionPrivate::ParseRedirectResult whole."""
      return QHttpNetworkConnectionPrivate.ParseRedirectResult(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QHttpNetworkConnectionPrivate::ParseRedirectResult::
      ParseRedirectResult()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate-parseredirectresult.html
      """
      #  QHttpNetworkConnectionPrivate::ParseRedirectResult::
      #      ParseRedirectResult()
      self._noteCreation(
          QHttpNetworkConnectionPrivate.ParseRedirectResult,
          lambda: Rituals.callFrom(
              'QtNetwork',
              'ritual_ZN29QHttpNetworkConnectionPrivate19ParseRedirectResul'
              'tC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QHttpNetworkConnectionPrivate.ParseRedirectResult,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QHttpNetworkConnectionPrivate::ParseRedirectResult::
      ParseRedirectResult(const
      QHttpNetworkConnectionPrivate::ParseRedirectResult &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate-parseredirectresult.html

      Parameters
      ----------

      other : QHttpNetworkConnectionPrivate.ParseRedirectResult
        Passed on as a value: Qt reads the C++
        QHttpNetworkConnectionPrivate::ParseRedirectResult, which stays
        Python's own.
      """
      #  QHttpNetworkConnectionPrivate::ParseRedirectResult::
      #      ParseRedirectResult(const
      #      QHttpNetworkConnectionPrivate::ParseRedirectResult &other)
      self._noteCreation(
          QHttpNetworkConnectionPrivate.ParseRedirectResult,
          lambda: Rituals.callFrom(
              'QtNetwork',
              'ritual_ZN29QHttpNetworkConnectionPrivate19ParseRedirectResul'
              'tC1ERKS0_',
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
  @overload(QHttpNetworkReply)
  @overload(NoneType)
  def parseRedirectResponse(
      reply: Optional[QHttpNetworkReply],
  ) -> ParseRedirectResult:
    """
    Calls Qt's 'ParseRedirectResult
    QHttpNetworkConnectionPrivate::parseRedirectResponse(QHttpNetworkReply
    *reply)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html

    Parameters
    ----------

    reply : Optional[QHttpNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    ParseRedirectResult
      A new cute QHttpNetworkConnectionPrivate::ParseRedirectResult around
      the copy Qt gave back. Python owns it.
    """
    #  ParseRedirectResult
    #      QHttpNetworkConnectionPrivate::parseRedirectResponse(
    #      QHttpNetworkReply *reply)
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN29QHttpNetworkConnectionPrivate21parseRedirectResponseEP1'
        '7QHttpNetworkReply',
        CuteMixin._addressOf(reply),
    )
    return QHttpNetworkConnectionPrivate.ParseRedirectResult._cuteOwning(address)

  @overload(QIODevice, QHttpNetworkReply)
  @overload(QIODevice, NoneType)
  @overload(NoneType, QHttpNetworkReply)
  @overload(NoneType, NoneType)
  def parseRedirectResponse(
      self,
      socket: Optional[QIODevice],
      reply: Optional[QHttpNetworkReply],
  ) -> QUrl:
    """
    Calls Qt's 'QUrl
    QHttpNetworkConnectionPrivate::parseRedirectResponse(QIODevice *socket,
    QHttpNetworkReply *reply)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    reply : Optional[QHttpNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QHttpNetworkConnectionPrivate::parseRedirectResponse(QIODevice
    #      *socket, QHttpNetworkReply *reply)
    address = self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate21parseRedirectResponseEP9'
        'QIODeviceP17QHttpNetworkReply',
        self._addressOf(socket), self._addressOf(reply),
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @overload(QHttpNetworkReply)
  @overload(NoneType)
  def parseRedirectResponse(
      self,
      *args: object,
      **kwargs: object,
  ) -> ParseRedirectResult:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QHttpNetworkConnectionPrivate.parseRedirectResponse(...)', which calls
    Qt's 'static ParseRedirectResult
    QHttpNetworkConnectionPrivate::parseRedirectResponse(QHttpNetworkReply
    *reply)'.
    """
    return QHttpNetworkConnectionPrivate.parseRedirectResponse(
        *args, **kwargs)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpNetworkConnectionPrivate'

  #  A C++ QHttpNetworkConnectionPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QHttpNetworkConnectionPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpNetworkConnectionPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  state = Field()
  networkLayerState = Field()
  hostName = Field()
  port = Field()
  encrypt = Field()
  isLocalSocket = Field()
  delayIpv4 = Field()
  activeChannelCount = Field()
  channelCount = Field()
  channels = Field()
  networkProxy = Field()
  preConnectRequests = Field()
  connectionType = Field()
  http2Parameters = Field()
  peerVerifyName = Field()
  tcpKeepAliveConfiguration = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.GET
  def _getState(self) -> ConnectionState:
    """
    Reads Qt's data member 'QHttpNetworkConnectionPrivate::ConnectionState
    QHttpNetworkConnectionPrivate::state'.
    """
    #  reads the data member ConnectionState
    #      QHttpNetworkConnectionPrivate::state
    return QHttpNetworkConnectionPrivate.ConnectionState(self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate5state',
    ))

  @networkLayerState.GET
  def _getNetworkLayerState(self) -> NetworkLayerPreferenceState:
    """
    Reads Qt's data member
    'QHttpNetworkConnectionPrivate::NetworkLayerPreferenceState
    QHttpNetworkConnectionPrivate::networkLayerState'.
    """
    #  reads the data member NetworkLayerPreferenceState
    #      QHttpNetworkConnectionPrivate::networkLayerState
    return QHttpNetworkConnectionPrivate.NetworkLayerPreferenceState(
        self.uglySide.call(
            'ritual_get_29QHttpNetworkConnectionPrivate17networkLayerState',
        ))

  @hostName.GET
  def _getHostName(self) -> str:
    """
    Reads Qt's data member 'QString QHttpNetworkConnectionPrivate::hostName'.
    """
    #  reads the data member QString QHttpNetworkConnectionPrivate::hostName
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate8hostName',
    )

  @port.GET
  def _getPort(self) -> int:
    """
    Reads Qt's data member 'quint16 QHttpNetworkConnectionPrivate::port'.
    """
    #  reads the data member quint16 QHttpNetworkConnectionPrivate::port
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate4port',
    )

  @encrypt.GET
  def _getEncrypt(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpNetworkConnectionPrivate::encrypt'.
    """
    #  reads the data member bool QHttpNetworkConnectionPrivate::encrypt
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate7encrypt',
    )

  @isLocalSocket.GET
  def _getIsLocalSocket(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkConnectionPrivate::isLocalSocket'.
    """
    #  reads the data member bool
    #      QHttpNetworkConnectionPrivate::isLocalSocket
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate13isLocalSocket',
    )

  @delayIpv4.GET
  def _getDelayIpv4(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpNetworkConnectionPrivate::delayIpv4'.
    """
    #  reads the data member bool QHttpNetworkConnectionPrivate::delayIpv4
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate9delayIpv4',
    )

  @activeChannelCount.GET
  def _getActiveChannelCount(self) -> int:
    """
    Reads Qt's data member 'int
    QHttpNetworkConnectionPrivate::activeChannelCount'.
    """
    #  reads the data member int
    #      QHttpNetworkConnectionPrivate::activeChannelCount
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate18activeChannelCount',
    )

  @channelCount.GET
  def _getChannelCount(self) -> int:
    """
    Reads Qt's data member 'int QHttpNetworkConnectionPrivate::channelCount'.
    """
    #  reads the data member const int
    #      QHttpNetworkConnectionPrivate::channelCount
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate12channelCount',
    )

  @channels.GET
  def _getChannels(self) -> Optional[QHttpNetworkConnectionChannel]:
    """
    Reads Qt's data member 'QHttpNetworkConnectionChannel *
    QHttpNetworkConnectionPrivate::channels'.
    """
    #  reads the data member QHttpNetworkConnectionChannel *const
    #      QHttpNetworkConnectionPrivate::channels
    address = self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate8channels',
    )
    from . import QHttpNetworkConnectionChannel
    return QHttpNetworkConnectionChannel._cuteAt(address)

  @networkProxy.GET
  def _getNetworkProxy(self) -> QNetworkProxy:
    """
    Reads Qt's data member 'QNetworkProxy
    QHttpNetworkConnectionPrivate::networkProxy' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QHttpNetworkConnectionPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QNetworkProxy
    #      QHttpNetworkConnectionPrivate::networkProxy
    address = self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate12networkProxy',
    )
    from . import QNetworkProxy
    return QNetworkProxy._cuteInside(address, self)

  @preConnectRequests.GET
  def _getPreConnectRequests(self) -> int:
    """
    Reads Qt's data member 'int
    QHttpNetworkConnectionPrivate::preConnectRequests'.
    """
    #  reads the data member int
    #      QHttpNetworkConnectionPrivate::preConnectRequests
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate18preConnectRequests',
    )

  @connectionType.GET
  def _getConnectionType(self) -> QHttpNetworkConnection.ConnectionType:
    """
    Reads Qt's data member 'QHttpNetworkConnection::ConnectionType
    QHttpNetworkConnectionPrivate::connectionType'.
    """
    #  reads the data member QHttpNetworkConnection::ConnectionType
    #      QHttpNetworkConnectionPrivate::connectionType
    return QHttpNetworkConnection.ConnectionType(self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate14connectionType',
    ))

  @http2Parameters.GET
  def _getHttp2Parameters(self) -> QHttp2Configuration:
    """
    Reads Qt's data member 'QHttp2Configuration
    QHttpNetworkConnectionPrivate::http2Parameters' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QHttpNetworkConnectionPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHttp2Configuration
    #      QHttpNetworkConnectionPrivate::http2Parameters
    address = self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate15http2Parameters',
    )
    from . import QHttp2Configuration
    return QHttp2Configuration._cuteInside(address, self)

  @peerVerifyName.GET
  def _getPeerVerifyName(self) -> str:
    """
    Reads Qt's data member 'QString
    QHttpNetworkConnectionPrivate::peerVerifyName'.
    """
    #  reads the data member QString
    #      QHttpNetworkConnectionPrivate::peerVerifyName
    return self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate14peerVerifyName',
    )

  @tcpKeepAliveConfiguration.GET
  def _getTcpKeepAliveConfiguration(self) -> QTcpKeepAliveConfiguration:
    """
    Reads Qt's data member 'QTcpKeepAliveConfiguration
    QHttpNetworkConnectionPrivate::tcpKeepAliveConfiguration' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QHttpNetworkConnectionPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTcpKeepAliveConfiguration
    #      QHttpNetworkConnectionPrivate::tcpKeepAliveConfiguration
    address = self.uglySide.call(
        'ritual_get_29QHttpNetworkConnectionPrivate25tcpKeepAliveConfigurat'
        'ion',
    )
    from . import QTcpKeepAliveConfiguration
    return QTcpKeepAliveConfiguration._cuteInside(address, self)

  @overload(QIODevice)
  @overload(NoneType)
  def indexOf(self, socket: Optional[QIODevice]) -> int:
    """
    Calls Qt's 'int QHttpNetworkConnectionPrivate::indexOf(QIODevice *socket)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html#indexOf

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QHttpNetworkConnectionPrivate::indexOf(QIODevice *socket) const
    return self.uglySide.call(
        'ritual_ZNK29QHttpNetworkConnectionPrivate7indexOfEP9QIODevice',
        self._addressOf(socket),
    )

  def predictNextRequest(self) -> QHttpNetworkRequest:
    """
    Calls Qt's 'QHttpNetworkRequest
    QHttpNetworkConnectionPrivate::predictNextRequest() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html

    Returns
    -------

    QHttpNetworkRequest
      A new cute QHttpNetworkRequest around the copy Qt gave back. Python
      owns it.
    """
    #  QHttpNetworkRequest
    #      QHttpNetworkConnectionPrivate::predictNextRequest() const
    address = self.uglySide.call(
        'ritual_ZNK29QHttpNetworkConnectionPrivate18predictNextRequestEv',
    )
    from . import QHttpNetworkRequest
    return QHttpNetworkRequest._cuteOwning(address)

  def predictNextRequestsReply(self) -> Optional[QHttpNetworkReply]:
    """
    Calls Qt's 'QHttpNetworkReply
    *QHttpNetworkConnectionPrivate::predictNextRequestsReply() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html

    Returns
    -------

    Optional[QHttpNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHttpNetworkReply
    #      *QHttpNetworkConnectionPrivate::predictNextRequestsReply() const
    address = self.uglySide.call(
        'ritual_ZNK29QHttpNetworkConnectionPrivate24predictNextRequestsRepl'
        'yEv',
    )
    from . import QHttpNetworkReply
    return QHttpNetworkReply._cuteAt(address)

  @overload(QHttpNetworkReply)
  def uncompressedBytesAvailable(self, reply: QHttpNetworkReply) -> int:
    """
    Calls Qt's 'qint64
    QHttpNetworkConnectionPrivate::uncompressedBytesAvailable(const
    QHttpNetworkReply &reply) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html

    Parameters
    ----------

    reply : QHttpNetworkReply
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  qint64 QHttpNetworkConnectionPrivate::uncompressedBytesAvailable(const
    #      QHttpNetworkReply &reply) const
    return self.uglySide.call(
        'ritual_ZNK29QHttpNetworkConnectionPrivate26uncompressedBytesAvaila'
        'bleERK17QHttpNetworkReply',
        self._addressOf(reply),
    )

  @overload(QHttpNetworkReply)
  def uncompressedBytesAvailableNextBlock(
      self,
      reply: QHttpNetworkReply,
  ) -> int:
    """
    Calls Qt's 'qint64
    QHttpNetworkConnectionPrivate::uncompressedBytesAvailableNextBlock(const
    QHttpNetworkReply &reply) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html

    Parameters
    ----------

    reply : QHttpNetworkReply
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  qint64 QHttpNetworkConnectionPrivate::
    #      uncompressedBytesAvailableNextBlock(const QHttpNetworkReply
    #      &reply) const
    return self.uglySide.call(
        'ritual_ZNK29QHttpNetworkConnectionPrivate35uncompressedBytesAvaila'
        'bleNextBlockERK17QHttpNetworkReply',
        self._addressOf(reply),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.SET
  def _setState(self, value: ConnectionState) -> None:
    """
    Writes Qt's data member 'QHttpNetworkConnectionPrivate::ConnectionState
    QHttpNetworkConnectionPrivate::state'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QHttpNetworkConnectionPrivate.ConnectionState):
      raise TypeException(
          'state', value, QHttpNetworkConnectionPrivate.ConnectionState)
    #  writes the data member ConnectionState
    #      QHttpNetworkConnectionPrivate::state
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionPrivate5state', value.value,
    )

  @networkLayerState.SET
  def _setNetworkLayerState(
      self,
      value: NetworkLayerPreferenceState,
  ) -> None:
    """
    Writes Qt's data member
    'QHttpNetworkConnectionPrivate::NetworkLayerPreferenceState
    QHttpNetworkConnectionPrivate::networkLayerState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QHttpNetworkConnectionPrivate.NetworkLayerPreferenceState):
      raise TypeException(
          'networkLayerState', value, QHttpNetworkConnectionPrivate.NetworkLayerPreferenceState)
    #  writes the data member NetworkLayerPreferenceState
    #      QHttpNetworkConnectionPrivate::networkLayerState
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionPrivate17networkLayerState',
        value.value,
    )

  @hostName.SET
  def _setHostName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QHttpNetworkConnectionPrivate::hostName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('hostName', value, str)
    #  writes the data member QString QHttpNetworkConnectionPrivate::hostName
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionPrivate8hostName', value,
    )

  @port.SET
  def _setPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QHttpNetworkConnectionPrivate::port'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('port', value, int)
    #  writes the data member quint16 QHttpNetworkConnectionPrivate::port
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionPrivate4port', value,
    )

  @encrypt.SET
  def _setEncrypt(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpNetworkConnectionPrivate::encrypt'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('encrypt', value, bool)
    #  writes the data member bool QHttpNetworkConnectionPrivate::encrypt
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionPrivate7encrypt', value,
    )

  @isLocalSocket.SET
  def _setIsLocalSocket(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkConnectionPrivate::isLocalSocket'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isLocalSocket', value, bool)
    #  writes the data member bool
    #      QHttpNetworkConnectionPrivate::isLocalSocket
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionPrivate13isLocalSocket', value,
    )

  @delayIpv4.SET
  def _setDelayIpv4(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpNetworkConnectionPrivate::delayIpv4'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('delayIpv4', value, bool)
    #  writes the data member bool QHttpNetworkConnectionPrivate::delayIpv4
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionPrivate9delayIpv4', value,
    )

  @activeChannelCount.SET
  def _setActiveChannelCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QHttpNetworkConnectionPrivate::activeChannelCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('activeChannelCount', value, int)
    #  writes the data member int
    #      QHttpNetworkConnectionPrivate::activeChannelCount
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionPrivate18activeChannelCount',
        value,
    )

  @networkProxy.SET
  def _setNetworkProxy(self, value: QNetworkProxy) -> None:
    """
    Writes Qt's data member 'QNetworkProxy
    QHttpNetworkConnectionPrivate::networkProxy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QNetworkProxy
    if not isinstance(value, QNetworkProxy):
      raise TypeException('networkProxy', value, QNetworkProxy)
    #  writes the data member QNetworkProxy
    #      QHttpNetworkConnectionPrivate::networkProxy
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionPrivate12networkProxy',
        self._valueOf(value),
    )

  @preConnectRequests.SET
  def _setPreConnectRequests(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QHttpNetworkConnectionPrivate::preConnectRequests'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('preConnectRequests', value, int)
    #  writes the data member int
    #      QHttpNetworkConnectionPrivate::preConnectRequests
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionPrivate18preConnectRequests',
        value,
    )

  @connectionType.SET
  def _setConnectionType(
      self,
      value: QHttpNetworkConnection.ConnectionType,
  ) -> None:
    """
    Writes Qt's data member 'QHttpNetworkConnection::ConnectionType
    QHttpNetworkConnectionPrivate::connectionType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QHttpNetworkConnection.ConnectionType):
      raise TypeException(
          'connectionType', value, QHttpNetworkConnection.ConnectionType)
    #  writes the data member QHttpNetworkConnection::ConnectionType
    #      QHttpNetworkConnectionPrivate::connectionType
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionPrivate14connectionType',
        value.value,
    )

  @http2Parameters.SET
  def _setHttp2Parameters(self, value: QHttp2Configuration) -> None:
    """
    Writes Qt's data member 'QHttp2Configuration
    QHttpNetworkConnectionPrivate::http2Parameters'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QHttp2Configuration
    if not isinstance(value, QHttp2Configuration):
      raise TypeException('http2Parameters', value, QHttp2Configuration)
    #  writes the data member QHttp2Configuration
    #      QHttpNetworkConnectionPrivate::http2Parameters
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionPrivate15http2Parameters',
        self._valueOf(value),
    )

  @peerVerifyName.SET
  def _setPeerVerifyName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QHttpNetworkConnectionPrivate::peerVerifyName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('peerVerifyName', value, str)
    #  writes the data member QString
    #      QHttpNetworkConnectionPrivate::peerVerifyName
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionPrivate14peerVerifyName', value,
    )

  @tcpKeepAliveConfiguration.SET
  def _setTcpKeepAliveConfiguration(
      self,
      value: QTcpKeepAliveConfiguration,
  ) -> None:
    """
    Writes Qt's data member 'QTcpKeepAliveConfiguration
    QHttpNetworkConnectionPrivate::tcpKeepAliveConfiguration'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QTcpKeepAliveConfiguration
    if not isinstance(value, QTcpKeepAliveConfiguration):
      raise TypeException(
          'tcpKeepAliveConfiguration', value, QTcpKeepAliveConfiguration)
    #  writes the data member QTcpKeepAliveConfiguration
    #      QHttpNetworkConnectionPrivate::tcpKeepAliveConfiguration
    self.uglySide.call(
        'ritual_set_29QHttpNetworkConnectionPrivate25tcpKeepAliveConfigurat'
        'ion',
        self._valueOf(value),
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
    Qt's
    'QHttpNetworkConnectionPrivate::QHttpNetworkConnectionPrivate(quint16
    connectionCount, const QString &hostName, quint16 port, bool encrypt,
    bool isLocalSocket, QHttpNetworkConnection::ConnectionType type)': leans
    on 'vtable for QHttpNetworkConnectionChannel', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionPrivate.__init__' has no cute function yet. "
        "Qt's "
        "'QHttpNetworkConnectionPrivate::QHttpNetworkConnectionPrivate(quint"
        "16 connectionCount, const QString &hostName, quint16 port, bool "
        "encrypt, bool isLocalSocket, "
        "QHttpNetworkConnection::ConnectionType type)': leans on 'vtable "
        "for QHttpNetworkConnectionChannel', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  def q_func(self) -> Optional[QHttpNetworkConnection]:
    """
    Calls Qt's 'QHttpNetworkConnection
    *QHttpNetworkConnectionPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html#q_func

    Returns
    -------

    Optional[QHttpNetworkConnection]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHttpNetworkConnection *QHttpNetworkConnectionPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate6q_funcEv',
    )
    return QHttpNetworkConnection._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html#init
    """
    #  void QHttpNetworkConnectionPrivate::init()
    self.uglySide.call('ritual_ZN29QHttpNetworkConnectionPrivate4initEv')

  def pauseConnection(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionPrivate::pauseConnection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html#pauseConnection
    """
    #  void QHttpNetworkConnectionPrivate::pauseConnection()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate15pauseConnectionEv',
    )

  def resumeConnection(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionPrivate::resumeConnection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html
    """
    #  void QHttpNetworkConnectionPrivate::resumeConnection()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate16resumeConnectionEv',
    )

  def fillHttp2Queue(self) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionPrivate::fillHttp2Queue()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html#fillHttp2Queue
    """
    #  void QHttpNetworkConnectionPrivate::fillHttp2Queue()
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate14fillHttp2QueueEv',
    )

  @overload(QIODevice)
  @overload(NoneType)
  def dequeueRequest(self, socket: Optional[QIODevice]) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkConnectionPrivate::dequeueRequest(QIODevice
    *socket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html#dequeueRequest

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QHttpNetworkConnectionPrivate::dequeueRequest(QIODevice *socket)
    return self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate14dequeueRequestEP9QIODevi'
        'ce',
        self._addressOf(socket),
    )

  @overload(QHttpNetworkReply)
  @overload(NoneType)
  def readMoreLater(self, reply: Optional[QHttpNetworkReply]) -> None:
    """
    Calls Qt's 'void
    QHttpNetworkConnectionPrivate::readMoreLater(QHttpNetworkReply *reply)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html#readMoreLater

    Parameters
    ----------

    reply : Optional[QHttpNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpNetworkConnectionPrivate::readMoreLater(QHttpNetworkReply
    #      *reply)
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate13readMoreLaterEP17QHttpNe'
        'tworkReply',
        self._addressOf(reply),
    )

  @overload(int, QAuthenticator, bool)
  @overload(int, NoneType, bool)
  def copyCredentials(
      self,
      fromChannel: int,
      auth: Optional[QAuthenticator],
      isProxy: bool,
  ) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionPrivate::copyCredentials(int
    fromChannel, QAuthenticator *auth, bool isProxy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html#copyCredentials

    Parameters
    ----------

    fromChannel : int
      Passed on as it is.

    auth : Optional[QAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isProxy : bool
      Passed on as it is.
    """
    #  void QHttpNetworkConnectionPrivate::copyCredentials(int fromChannel,
    #      QAuthenticator *auth, bool isProxy)
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate15copyCredentialsEiP14QAut'
        'henticatorb',
        fromChannel, self._addressOf(auth), isProxy,
    )

  @overload(QAbstractSocket.NetworkLayerProtocol)
  def networkLayerDetected(
      self,
      protocol: QAbstractSocket.NetworkLayerProtocol,
  ) -> None:
    """
    Calls Qt's 'void
    QHttpNetworkConnectionPrivate::networkLayerDetected(QAbstractSocket::
    NetworkLayerProtocol protocol)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html

    Parameters
    ----------

    protocol : QAbstractSocket.NetworkLayerProtocol
      Passed on as its number.
    """
    #  void QHttpNetworkConnectionPrivate::networkLayerDetected(
    #      QAbstractSocket::NetworkLayerProtocol protocol)
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate20networkLayerDetectedEN15'
        'QAbstractSocket20NetworkLayerProtocolE',
        protocol.value,
    )

  @overload(QIODevice, QHttpNetworkRequest)
  @overload(NoneType, QHttpNetworkRequest)
  def createAuthorization(
      self,
      socket: Optional[QIODevice],
      request: QHttpNetworkRequest,
  ) -> None:
    """
    Calls Qt's 'void
    QHttpNetworkConnectionPrivate::createAuthorization(QIODevice *socket,
    QHttpNetworkRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    request : QHttpNetworkRequest
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QHttpNetworkConnectionPrivate::createAuthorization(QIODevice
    #      *socket, QHttpNetworkRequest &request)
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate19createAuthorizationEP9QI'
        'ODeviceR19QHttpNetworkRequest',
        self._addressOf(socket), self._addressOf(request),
    )

  @overload(QNetworkReply.NetworkError, QIODevice)
  @overload(QNetworkReply.NetworkError, NoneType)
  @overload(QNetworkReply.NetworkError, QIODevice, str)
  @overload(QNetworkReply.NetworkError, NoneType, str)
  def errorDetail(
      self,
      errorCode: QNetworkReply.NetworkError,
      socket: Optional[QIODevice],
      extraDetail: str = '',
  ) -> str:
    """
    Calls Qt's 'QString
    QHttpNetworkConnectionPrivate::errorDetail(QNetworkReply::NetworkError
    errorCode, QIODevice *socket, const QString &extraDetail)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html#errorDetail

    Parameters
    ----------

    errorCode : QNetworkReply.NetworkError
      Passed on as its number.

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    extraDetail : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QHttpNetworkConnectionPrivate::errorDetail(QNetworkReply::
    #      NetworkError errorCode, QIODevice *socket, const QString
    #      &extraDetail)
    return self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate11errorDetailEN13QNetworkR'
        'eply12NetworkErrorEP9QIODeviceRK7QString',
        errorCode.value, self._addressOf(socket), extraDetail,
    )

  @overload(QHttpNetworkReply)
  @overload(NoneType)
  def removeReply(self, reply: Optional[QHttpNetworkReply]) -> None:
    """
    Calls Qt's 'void
    QHttpNetworkConnectionPrivate::removeReply(QHttpNetworkReply *reply)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html#removeReply

    Parameters
    ----------

    reply : Optional[QHttpNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpNetworkConnectionPrivate::removeReply(QHttpNetworkReply
    #      *reply)
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate11removeReplyEP17QHttpNetw'
        'orkReply',
        self._addressOf(reply),
    )

  @overload(QIODevice, QHttpNetworkReply, QNetworkReply.NetworkError)
  @overload(QIODevice, NoneType, QNetworkReply.NetworkError)
  @overload(NoneType, QHttpNetworkReply, QNetworkReply.NetworkError)
  @overload(NoneType, NoneType, QNetworkReply.NetworkError)
  def emitReplyError(
      self,
      socket: Optional[QIODevice],
      reply: Optional[QHttpNetworkReply],
      errorCode: QNetworkReply.NetworkError,
  ) -> None:
    """
    Calls Qt's 'void QHttpNetworkConnectionPrivate::emitReplyError(QIODevice
    *socket, QHttpNetworkReply *reply, QNetworkReply::NetworkError
    errorCode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html#emitReplyError

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    reply : Optional[QHttpNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    errorCode : QNetworkReply.NetworkError
      Passed on as its number.
    """
    #  void QHttpNetworkConnectionPrivate::emitReplyError(QIODevice *socket,
    #      QHttpNetworkReply *reply, QNetworkReply::NetworkError errorCode)
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate14emitReplyErrorEP9QIODevi'
        'ceP17QHttpNetworkReplyN13QNetworkReply12NetworkErrorE',
        self._addressOf(socket), self._addressOf(reply), errorCode.value,
    )

  @overload(QIODevice, QHttpNetworkReply, bool, bool)
  @overload(QIODevice, NoneType, bool, bool)
  @overload(NoneType, QHttpNetworkReply, bool, bool)
  @overload(NoneType, NoneType, bool, bool)
  def handleAuthenticateChallenge(
      self,
      socket: Optional[QIODevice],
      reply: Optional[QHttpNetworkReply],
      isProxy: bool,
      resend: bool,
  ) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool
    QHttpNetworkConnectionPrivate::handleAuthenticateChallenge(QIODevice
    *socket, QHttpNetworkReply *reply, bool isProxy, bool &resend)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html

    Parameters
    ----------

    socket : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    reply : Optional[QHttpNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isProxy : bool
      Passed on as it is.

    resend : bool
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'resend'.
    """
    #  bool QHttpNetworkConnectionPrivate::handleAuthenticateChallenge(
    #      QIODevice *socket, QHttpNetworkReply *reply, bool isProxy, bool
    #      &resend)
    resend = ctypes.c_bool(resend)
    given = self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate27handleAuthenticateChalle'
        'ngeEP9QIODeviceP17QHttpNetworkReplybRb',
        self._addressOf(socket), self._addressOf(reply), isProxy,
        ctypes.addressof(resend),
    )
    return given, resend.value

  @overload(QHttpNetworkConnectionChannel, QNetworkProxy, QAuthenticator)
  @overload(QHttpNetworkConnectionChannel, QNetworkProxy, NoneType)
  @overload(NoneType, QNetworkProxy, QAuthenticator)
  @overload(NoneType, QNetworkProxy, NoneType)
  def emitProxyAuthenticationRequired(
      self,
      chan: Optional[QHttpNetworkConnectionChannel],
      proxy: QNetworkProxy,
      auth: Optional[QAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void
    QHttpNetworkConnectionPrivate::emitProxyAuthenticationRequired(const
    QHttpNetworkConnectionChannel *chan, const QNetworkProxy &proxy,
    QAuthenticator *auth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkconnectionprivate.html

    Parameters
    ----------

    chan : Optional[QHttpNetworkConnectionChannel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    proxy : QNetworkProxy
      Passed on as a value: Qt reads the C++ QNetworkProxy, which stays
      Python's own.

    auth : Optional[QAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpNetworkConnectionPrivate::emitProxyAuthenticationRequired(
    #      const QHttpNetworkConnectionChannel *chan, const QNetworkProxy
    #      &proxy, QAuthenticator *auth)
    self.uglySide.call(
        'ritual_ZN29QHttpNetworkConnectionPrivate31emitProxyAuthenticationR'
        'equiredEPK29QHttpNetworkConnectionChannelRK13QNetworkProxyP14QAuth'
        'enticator',
        self._addressOf(chan), self._valueOf(proxy), self._addressOf(auth),
    )

  @staticmethod
  def _q_connectDelayedChannel(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionPrivate::_q_connectDelayedChannel()':
    leans on 'QHttp2ProtocolHandler::QHttp2ProtocolHandler(
    QHttpNetworkConnectionChannel*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionPrivate._q_connectDelayedChannel' has no "
        "cute function yet. Qt's 'void "
        "QHttpNetworkConnectionPrivate::_q_connectDelayedChannel()': leans "
        "on "
        "'QHttp2ProtocolHandler::QHttp2ProtocolHandler(QHttpNetworkConnectio"
        "nChannel*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def _q_hostLookupFinished(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionPrivate::_q_hostLookupFinished(const
    QHostInfo &info)': leans on
    'QHttp2ProtocolHandler::QHttp2ProtocolHandler(
    QHttpNetworkConnectionChannel*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionPrivate._q_hostLookupFinished' has no cute "
        "function yet. Qt's 'void "
        "QHttpNetworkConnectionPrivate::_q_hostLookupFinished(const "
        "QHostInfo &info)': leans on "
        "'QHttp2ProtocolHandler::QHttp2ProtocolHandler(QHttpNetworkConnectio"
        "nChannel*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def _q_startNextRequest(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionPrivate::_q_startNextRequest()': leans
    on 'QHttpNetworkConnectionPrivate::defaultPipelineLength', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionPrivate._q_startNextRequest' has no cute "
        "function yet. Qt's 'void "
        "QHttpNetworkConnectionPrivate::_q_startNextRequest()': leans on "
        "'QHttpNetworkConnectionPrivate::defaultPipelineLength', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def fillPipeline(*__, **_) -> Never:
    """
    - Qt's 'bool
      QHttpNetworkConnectionPrivate::fillPipeline(QList<HttpMessagePair>
      &queue, QHttpNetworkConnectionChannel &channel)': names
      'QList<HttpMessagePair>', which has no cute class yet.
    - Qt's 'void QHttpNetworkConnectionPrivate::fillPipeline(QIODevice
      *socket)': leans on
      'QHttpNetworkConnectionPrivate::defaultPipelineLength', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionPrivate.fillPipeline' has no cute function "
        "yet. Qt's 'bool "
        "QHttpNetworkConnectionPrivate::fillPipeline(QList<HttpMessagePair> "
        "&queue, QHttpNetworkConnectionChannel &channel)': names "
        "'QList<HttpMessagePair>', which has no cute class yet. Qt's 'void "
        "QHttpNetworkConnectionPrivate::fillPipeline(QIODevice *socket)': "
        "leans on 'QHttpNetworkConnectionPrivate::defaultPipelineLength', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def prepareRequest(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionPrivate::prepareRequest(HttpMessagePair
    &request)': names 'HttpMessagePair', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionPrivate.prepareRequest' has no cute "
        "function yet. Qt's 'void "
        "QHttpNetworkConnectionPrivate::prepareRequest(HttpMessagePair "
        "&request)': names 'HttpMessagePair', which has no cute class yet.")

  @staticmethod
  def queueRequest(*__, **_) -> Never:
    """
    Qt's 'QHttpNetworkReply
    *QHttpNetworkConnectionPrivate::queueRequest(const QHttpNetworkRequest
    &request)': leans on
    'QHttpNetworkConnectionPrivate::defaultPipelineLength', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionPrivate.queueRequest' has no cute function "
        "yet. Qt's 'QHttpNetworkReply "
        "*QHttpNetworkConnectionPrivate::queueRequest(const "
        "QHttpNetworkRequest &request)': leans on "
        "'QHttpNetworkConnectionPrivate::defaultPipelineLength', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def requeueRequest(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionPrivate::requeueRequest(const
    HttpMessagePair &pair)': names 'HttpMessagePair', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionPrivate.requeueRequest' has no cute "
        "function yet. Qt's 'void "
        "QHttpNetworkConnectionPrivate::requeueRequest(const "
        "HttpMessagePair &pair)': names 'HttpMessagePair', which has no "
        "cute class yet.")

  @staticmethod
  def shouldEmitChannelError(*__, **_) -> Never:
    """
    Qt's 'bool
    QHttpNetworkConnectionPrivate::shouldEmitChannelError(QIODevice
    *socket)': leans on 'QHttp2ProtocolHandler::QHttp2ProtocolHandler(
    QHttpNetworkConnectionChannel*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionPrivate.shouldEmitChannelError' has no cute "
        "function yet. Qt's 'bool "
        "QHttpNetworkConnectionPrivate::shouldEmitChannelError(QIODevice "
        "*socket)': leans on "
        "'QHttp2ProtocolHandler::QHttp2ProtocolHandler(QHttpNetworkConnectio"
        "nChannel*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def startHostInfoLookup(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionPrivate::startHostInfoLookup()': leans
    on 'QHttp2ProtocolHandler::QHttp2ProtocolHandler(
    QHttpNetworkConnectionChannel*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionPrivate.startHostInfoLookup' has no cute "
        "function yet. Qt's 'void "
        "QHttpNetworkConnectionPrivate::startHostInfoLookup()': leans on "
        "'QHttp2ProtocolHandler::QHttp2ProtocolHandler(QHttpNetworkConnectio"
        "nChannel*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def startNetworkLayerStateLookup(*__, **_) -> Never:
    """
    Qt's 'void
    QHttpNetworkConnectionPrivate::startNetworkLayerStateLookup()': leans on
    'QHttp2ProtocolHandler::QHttp2ProtocolHandler(
    QHttpNetworkConnectionChannel*)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionPrivate.startNetworkLayerStateLookup' has "
        "no cute function yet. Qt's 'void "
        "QHttpNetworkConnectionPrivate::startNetworkLayerStateLookup()': "
        "leans on "
        "'QHttp2ProtocolHandler::QHttp2ProtocolHandler(QHttpNetworkConnectio"
        "nChannel*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def updateChannel(*__, **_) -> Never:
    """
    Qt's 'void QHttpNetworkConnectionPrivate::updateChannel(int i, const
    HttpMessagePair &messagePair)': names 'HttpMessagePair', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QHttpNetworkConnectionPrivate.updateChannel' has no cute function "
        "yet. Qt's 'void QHttpNetworkConnectionPrivate::updateChannel(int "
        "i, const HttpMessagePair &messagePair)': names 'HttpMessagePair', "
        "which has no cute class yet.")
