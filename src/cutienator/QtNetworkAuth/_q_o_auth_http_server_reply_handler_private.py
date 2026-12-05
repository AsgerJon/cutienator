"""
QOAuthHttpServerReplyHandlerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetworkAuth/6.12.0/QtNetworkAuth/private/qoauthhttpserverreplyhandler_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QOAuthHttpServerReplyHandlerPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QUrl
  from ..QtNetwork import QHostAddress, QTcpSocket
  from . import QOAuthHttpServerReplyHandler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHostAddress = WAIT['QHostAddress']
  QOAuthHttpServerReplyHandler = WAIT['QOAuthHttpServerReplyHandler']
  QTcpSocket = WAIT['QTcpSocket']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOAuthHttpServerReplyHandlerPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOAuthHttpServerReplyHandlerPrivate: a plain Python
  object standing in front of one C++ QOAuthHttpServerReplyHandlerPrivate.

  C++ hands a QOAuthHttpServerReplyHandlerPrivate around as a copy, so every
  C++ QOAuthHttpServerReplyHandlerPrivate behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QOAuthHttpServerReplyHandlerPrivate that has a
  ritual and that Python can call so far, 8 names in all: 'q_func',
  'callback', 'callbackHost', '_q_clientConnected', '_q_readData',
  '_q_answerClient', 'initializeLocalServer', 'listen'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QOAuthHttpServerReplyHandlerPrivate that Python can read are attributes, 7
  in all: 'httpServer', 'text', 'path', 'callbackAddress',
  'callbackHostname', 'callbackPort', 'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QOAuthHttpServerReplyHandler
    *QOAuthHttpServerReplyHandlerPrivate::q_func() const': takes in Python
    what 'QOAuthHttpServerReplyHandler
    *QOAuthHttpServerReplyHandlerPrivate::q_func()' takes.
  - Qt's 'QOAuthHttpServerReplyHandlerPrivate::
    ~QOAuthHttpServerReplyHandlerPrivate()': the destructor: Python removes
    its C++ QOAuthHttpServerReplyHandlerPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QOAuthHttpServerReplyHandlerPrivate is created at the first use,
    not by 'QOAuthHttpServerReplyHandlerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOAuthHttpServerReplyHandlerPrivate back gives a copy
    the ritual made for Python, in a new cute
    QOAuthHttpServerReplyHandlerPrivate.
  """

  #  The classes Qt writes inside QOAuthHttpServerReplyHandlerPrivate, each a
  #  class in here as in C++.

  class QHttpRequest(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOAuthHttpServerReplyHandlerPrivate::QHttpRequest:
    a plain Python object standing in front of one C++
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest.

    C++ hands a QOAuthHttpServerReplyHandlerPrivate::QHttpRequest around as a
    copy, so every C++ QOAuthHttpServerReplyHandlerPrivate::QHttpRequest
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QOAuthHttpServerReplyHandlerPrivate::QHttpRequest
    that has a ritual and that Python can call so far, 4 names in all:
    'readMethod', 'readUrl', 'readStatus', 'readHeader'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QOAuthHttpServerReplyHandlerPrivate::QHttpRequest that Python can read
    are attributes, 4 in all: 'port', 'fragment', 'url', 'headers'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::~QHttpRequest()':
      the destructor: Python removes its C++
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QOAuthHttpServerReplyHandlerPrivate::QHttpRequest is created at
      the first use, not by
      'QOAuthHttpServerReplyHandlerPrivate::QHttpRequest(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOAuthHttpServerReplyHandlerPrivate::QHttpRequest
      back gives a copy the ritual made for Python, in a new cute
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QTcpSocket = WAIT['QTcpSocket']

    #  The enums Qt writes inside
    #  QOAuthHttpServerReplyHandlerPrivate::QHttpRequest, each a class in
    #  here as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class Method(CuteNum, scoped=True):
      """
      The enum 'QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::Method' of
      Qt, with the 6 names Qt gives in it. C++ keeps these names inside the
      enum, so the class that holds the enum does not have them.
      """

      Unknown = Kee[int](0)
      Head = Kee[int](1)
      Get = Kee[int](2)
      Put = Kee[int](3)
      Post = Kee[int](4)
      Delete = Kee[int](5)

    class State(CuteNum, scoped=True):
      """
      The enum 'QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::State' of
      Qt, with the 6 names Qt gives in it. C++ keeps these names inside the
      enum, so the class that holds the enum does not have them.
      """

      ReadingMethod = Kee[int](0)
      ReadingUrl = Kee[int](1)
      ReadingStatus = Kee[int](2)
      ReadingHeader = Kee[int](3)
      ReadingBody = Kee[int](4)
      AllDone = Kee[int](5)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOAuthHttpServerReplyHandlerPrivate::QHttpRequest'

    #  Qt's '~QOAuthHttpServerReplyHandlerPrivate::QHttpRequest()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOAuthHttpServerReplyHandlerPrivate::QHttpRequest behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequestD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QOAuthHttpServerReplyHandlerPrivate::QHttpRequest, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    port = Field()
    fragment = Field()
    url = Field()
    headers = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @port.GET
    def _getPort(self) -> int:
      """
      Reads Qt's data member 'quint16
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::port'.
      """
      #  reads the data member quint16
      #      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::port
      return self.uglySide.call(
          'ritual_get_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest4p'
          'ort',
      )

    @fragment.GET
    def _getFragment(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::fragment' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QOAuthHttpServerReplyHandlerPrivate::QHttpRequest. It
      keeps this object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::fragment
      address = self.uglySide.call(
          'ritual_get_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest8f'
          'ragment',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @url.GET
    def _getUrl(self) -> QUrl:
      """
      Reads Qt's data member 'QUrl
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::url' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QOAuthHttpServerReplyHandlerPrivate::QHttpRequest. It
      keeps this object alive while it is held.
      """
      #  reads the data member QUrl
      #      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::url
      address = self.uglySide.call(
          'ritual_get_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest3u'
          'rl',
      )
      from ..QtCore import QUrl
      return QUrl._cuteInside(address, self)

    @headers.GET
    def _getHeaders(self) -> QMap[QByteArray, QByteArray]:
      """
      Reads Qt's data member 'QMap<QByteArray, QByteArray>
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::headers' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QOAuthHttpServerReplyHandlerPrivate::QHttpRequest. It
      keeps this object alive while it is held.
      """
      #  reads the data member QMap<QByteArray, QByteArray>
      #      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::headers
      address = self.uglySide.call(
          'ritual_get_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest7h'
          'eaders',
      )
      from ..QtCore import QByteArray
      return QMap[QByteArray, QByteArray]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @port.SET
    def _setPort(self, value: int) -> None:
      """
      Writes Qt's data member 'quint16
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::port'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('port', value, int)
      #  writes the data member quint16
      #      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::port
      self.uglySide.call(
          'ritual_set_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest4p'
          'ort',
          value,
      )

    @fragment.SET
    def _setFragment(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::fragment'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('fragment', value, QByteArray)
      #  writes the data member QByteArray
      #      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::fragment
      self.uglySide.call(
          'ritual_set_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest8f'
          'ragment',
          self._valueOf(value),
      )

    @url.SET
    def _setUrl(self, value: QUrl) -> None:
      """
      Writes Qt's data member 'QUrl
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::url'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QUrl
      if not isinstance(value, QUrl):
        raise TypeException('url', value, QUrl)
      #  writes the data member QUrl
      #      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::url
      self.uglySide.call(
          'ritual_set_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest3u'
          'rl',
          self._valueOf(value),
      )

    @headers.SET
    def _setHeaders(self, value: QMap[QByteArray, QByteArray]) -> None:
      """
      Writes Qt's data member 'QMap<QByteArray, QByteArray>
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::headers'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if isinstance(value, (list, tuple)):
        value = QMap[QByteArray, QByteArray](value)
      if not isinstance(value, QMap[QByteArray, QByteArray]):
        raise TypeException('headers', value, QMap[QByteArray, QByteArray])
      #  writes the data member QMap<QByteArray, QByteArray>
      #      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::headers
      self.uglySide.call(
          'ritual_set_35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest7h'
          'eaders',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QHttpRequest:
      """
      Gives a new QOAuthHttpServerReplyHandlerPrivate::QHttpRequest made by
      Qt's copy constructor: a C++
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest of its own, which
      Python owns, holding what this one holds.
      """
      return QOAuthHttpServerReplyHandlerPrivate.QHttpRequest(self)

    def __deepcopy__(self, memo: dict) -> QHttpRequest:
      """As '__copy__': C++ copies a QOAuthHttpServerReplyHandlerPrivate::QHttpRequest whole."""
      return QOAuthHttpServerReplyHandlerPrivate.QHttpRequest(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::QHttpRequest()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate-qhttprequest.html
      """
      #  QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::QHttpRequest()
      self._noteCreation(
          QOAuthHttpServerReplyHandlerPrivate.QHttpRequest,
          lambda: Rituals.callFrom(
              'QtNetworkAuth',
              'ritual_ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest'
              'C1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOAuthHttpServerReplyHandlerPrivate.QHttpRequest,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::QHttpRequest(const
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate-qhttprequest.html

      Parameters
      ----------

      other : QOAuthHttpServerReplyHandlerPrivate.QHttpRequest
        Passed on as a value: Qt reads the C++
        QOAuthHttpServerReplyHandlerPrivate::QHttpRequest, which stays
        Python's own.
      """
      #  QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::QHttpRequest(
      #      const QOAuthHttpServerReplyHandlerPrivate::QHttpRequest &other)
      self._noteCreation(
          QOAuthHttpServerReplyHandlerPrivate.QHttpRequest,
          lambda: Rituals.callFrom(
              'QtNetworkAuth',
              'ritual_ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest'
              'C1ERKS0_',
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

    @overload(QTcpSocket)
    @overload(NoneType)
    def readMethod(self, socket: Optional[QTcpSocket]) -> bool:
      """
      Calls Qt's 'bool
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readMethod(
      QTcpSocket *socket)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate-qhttprequest.html

      Parameters
      ----------

      socket : Optional[QTcpSocket]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  bool QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readMethod(
      #      QTcpSocket *socket)
      return self.uglySide.call(
          'ritual_ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest10re'
          'adMethodEP10QTcpSocket',
          self._addressOf(socket),
      )

    @overload(QTcpSocket)
    @overload(NoneType)
    def readUrl(self, socket: Optional[QTcpSocket]) -> bool:
      """
      Calls Qt's 'bool
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readUrl(QTcpSocket
      *socket)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate-qhttprequest.html

      Parameters
      ----------

      socket : Optional[QTcpSocket]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  bool QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readUrl(
      #      QTcpSocket *socket)
      return self.uglySide.call(
          'ritual_ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest7rea'
          'dUrlEP10QTcpSocket',
          self._addressOf(socket),
      )

    @overload(QTcpSocket)
    @overload(NoneType)
    def readStatus(self, socket: Optional[QTcpSocket]) -> bool:
      """
      Calls Qt's 'bool
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readStatus(
      QTcpSocket *socket)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate-qhttprequest.html

      Parameters
      ----------

      socket : Optional[QTcpSocket]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  bool QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readStatus(
      #      QTcpSocket *socket)
      return self.uglySide.call(
          'ritual_ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest10re'
          'adStatusEP10QTcpSocket',
          self._addressOf(socket),
      )

    @overload(QTcpSocket)
    @overload(NoneType)
    def readHeader(self, socket: Optional[QTcpSocket]) -> bool:
      """
      Calls Qt's 'bool
      QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readHeader(
      QTcpSocket *socket)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate-qhttprequest.html

      Parameters
      ----------

      socket : Optional[QTcpSocket]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  bool QOAuthHttpServerReplyHandlerPrivate::QHttpRequest::readHeader(
      #      QTcpSocket *socket)
      return self.uglySide.call(
          'ritual_ZN35QOAuthHttpServerReplyHandlerPrivate12QHttpRequest10re'
          'adHeaderEP10QTcpSocket',
          self._addressOf(socket),
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOAuthHttpServerReplyHandlerPrivate'

  #  Qt's '~QOAuthHttpServerReplyHandlerPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QOAuthHttpServerReplyHandlerPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN35QOAuthHttpServerReplyHandlerPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOAuthHttpServerReplyHandlerPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  httpServer = Field()
  text = Field()
  path = Field()
  callbackAddress = Field()
  callbackHostname = Field()
  callbackPort = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @httpServer.GET
  def _getHttpServer(self) -> Optional[QTcpServer]:
    """
    Reads Qt's data member 'QTcpServer *
    QOAuthHttpServerReplyHandlerPrivate::httpServer'.
    """
    #  reads the data member QTcpServer *
    #      QOAuthHttpServerReplyHandlerPrivate::httpServer
    address = self.uglySide.call(
        'ritual_get_35QOAuthHttpServerReplyHandlerPrivate10httpServer',
    )
    from ..QtNetwork import QTcpServer
    return QTcpServer._cuteAt(address)

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString
    QOAuthHttpServerReplyHandlerPrivate::text'.
    """
    #  reads the data member QString
    #      QOAuthHttpServerReplyHandlerPrivate::text
    return self.uglySide.call(
        'ritual_get_35QOAuthHttpServerReplyHandlerPrivate4text',
    )

  @path.GET
  def _getPath(self) -> str:
    """
    Reads Qt's data member 'QString
    QOAuthHttpServerReplyHandlerPrivate::path'.
    """
    #  reads the data member QString
    #      QOAuthHttpServerReplyHandlerPrivate::path
    return self.uglySide.call(
        'ritual_get_35QOAuthHttpServerReplyHandlerPrivate4path',
    )

  @callbackAddress.GET
  def _getCallbackAddress(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress
    QOAuthHttpServerReplyHandlerPrivate::callbackAddress' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QOAuthHttpServerReplyHandlerPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QHostAddress
    #      QOAuthHttpServerReplyHandlerPrivate::callbackAddress
    address = self.uglySide.call(
        'ritual_get_35QOAuthHttpServerReplyHandlerPrivate15callbackAddress',
    )
    from ..QtNetwork import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @callbackHostname.GET
  def _getCallbackHostname(self) -> str:
    """
    Reads Qt's data member 'QString
    QOAuthHttpServerReplyHandlerPrivate::callbackHostname'.
    """
    #  reads the data member QString
    #      QOAuthHttpServerReplyHandlerPrivate::callbackHostname
    return self.uglySide.call(
        'ritual_get_35QOAuthHttpServerReplyHandlerPrivate16callbackHostname',
    )

  @callbackPort.GET
  def _getCallbackPort(self) -> int:
    """
    Reads Qt's data member 'quint16
    QOAuthHttpServerReplyHandlerPrivate::callbackPort'.
    """
    #  reads the data member quint16
    #      QOAuthHttpServerReplyHandlerPrivate::callbackPort
    return self.uglySide.call(
        'ritual_get_35QOAuthHttpServerReplyHandlerPrivate12callbackPort',
    )

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QOAuthHttpServerReplyHandler]:
    """
    Reads Qt's data member 'QOAuthHttpServerReplyHandler *
    QOAuthHttpServerReplyHandlerPrivate::q_ptr'.
    """
    #  reads the data member QOAuthHttpServerReplyHandler *
    #      QOAuthHttpServerReplyHandlerPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_35QOAuthHttpServerReplyHandlerPrivate5q_ptr',
    )
    from . import QOAuthHttpServerReplyHandler
    return QOAuthHttpServerReplyHandler._cuteAt(address)

  def callback(self) -> str:
    """
    Calls Qt's 'QString QOAuthHttpServerReplyHandlerPrivate::callback()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate.html#callback

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QOAuthHttpServerReplyHandlerPrivate::callback() const
    return self.uglySide.call(
        'ritual_ZNK35QOAuthHttpServerReplyHandlerPrivate8callbackEv',
    )

  def callbackHost(self) -> str:
    """
    Calls Qt's 'QString QOAuthHttpServerReplyHandlerPrivate::callbackHost()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QOAuthHttpServerReplyHandlerPrivate::callbackHost() const
    return self.uglySide.call(
        'ritual_ZNK35QOAuthHttpServerReplyHandlerPrivate12callbackHostEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @httpServer.SET
  def _setHttpServer(self, value: QTcpServer) -> None:
    """
    Writes Qt's data member 'QTcpServer *
    QOAuthHttpServerReplyHandlerPrivate::httpServer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QTcpServer
    if not isinstance(value, (QTcpServer, NoneType)):
      raise TypeException('httpServer', value, QTcpServer, NoneType)
    #  writes the data member QTcpServer *
    #      QOAuthHttpServerReplyHandlerPrivate::httpServer
    self.uglySide.call(
        'ritual_set_35QOAuthHttpServerReplyHandlerPrivate10httpServer',
        self._addressOf(value),
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QOAuthHttpServerReplyHandlerPrivate::text'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString
    #      QOAuthHttpServerReplyHandlerPrivate::text
    self.uglySide.call(
        'ritual_set_35QOAuthHttpServerReplyHandlerPrivate4text', value,
    )

  @path.SET
  def _setPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QOAuthHttpServerReplyHandlerPrivate::path'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('path', value, str)
    #  writes the data member QString
    #      QOAuthHttpServerReplyHandlerPrivate::path
    self.uglySide.call(
        'ritual_set_35QOAuthHttpServerReplyHandlerPrivate4path', value,
    )

  @callbackAddress.SET
  def _setCallbackAddress(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress
    QOAuthHttpServerReplyHandlerPrivate::callbackAddress'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('callbackAddress', value, QHostAddress)
    #  writes the data member QHostAddress
    #      QOAuthHttpServerReplyHandlerPrivate::callbackAddress
    self.uglySide.call(
        'ritual_set_35QOAuthHttpServerReplyHandlerPrivate15callbackAddress',
        self._valueOf(value),
    )

  @callbackHostname.SET
  def _setCallbackHostname(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QOAuthHttpServerReplyHandlerPrivate::callbackHostname'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('callbackHostname', value, str)
    #  writes the data member QString
    #      QOAuthHttpServerReplyHandlerPrivate::callbackHostname
    self.uglySide.call(
        'ritual_set_35QOAuthHttpServerReplyHandlerPrivate16callbackHostname',
        value,
    )

  @callbackPort.SET
  def _setCallbackPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QOAuthHttpServerReplyHandlerPrivate::callbackPort'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('callbackPort', value, int)
    #  writes the data member quint16
    #      QOAuthHttpServerReplyHandlerPrivate::callbackPort
    self.uglySide.call(
        'ritual_set_35QOAuthHttpServerReplyHandlerPrivate12callbackPort',
        value,
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QOAuthHttpServerReplyHandler) -> None:
    """
    Writes Qt's data member 'QOAuthHttpServerReplyHandler *
    QOAuthHttpServerReplyHandlerPrivate::q_ptr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOAuthHttpServerReplyHandler
    if not isinstance(value, (QOAuthHttpServerReplyHandler, NoneType)):
      raise TypeException(
          'q_ptr', value, QOAuthHttpServerReplyHandler, NoneType)
    #  writes the data member QOAuthHttpServerReplyHandler *
    #      QOAuthHttpServerReplyHandlerPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_35QOAuthHttpServerReplyHandlerPrivate5q_ptr',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOAuthHttpServerReplyHandlerPrivate:
    """
    Gives a new QOAuthHttpServerReplyHandlerPrivate made by Qt's copy
    constructor: a C++ QOAuthHttpServerReplyHandlerPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QOAuthHttpServerReplyHandlerPrivate(self)

  def __deepcopy__(self, memo: dict) -> QOAuthHttpServerReplyHandlerPrivate:
    """As '__copy__': C++ copies a QOAuthHttpServerReplyHandlerPrivate whole."""
    return QOAuthHttpServerReplyHandlerPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QOAuthHttpServerReplyHandler)
  @overload(NoneType)
  def __init__(self, p: Optional[QOAuthHttpServerReplyHandler]) -> None:
    """
    Notes what was given, for Qt's 'QOAuthHttpServerReplyHandlerPrivate::
    QOAuthHttpServerReplyHandlerPrivate(QOAuthHttpServerReplyHandler *p)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate.html

    Parameters
    ----------

    p : Optional[QOAuthHttpServerReplyHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOAuthHttpServerReplyHandlerPrivate::
    #      QOAuthHttpServerReplyHandlerPrivate(QOAuthHttpServerReplyHandler
    #      *p)
    self._noteCreation(
        QOAuthHttpServerReplyHandlerPrivate, lambda: Rituals.callFrom(
            'QtNetworkAuth',
            'ritual_ZN35QOAuthHttpServerReplyHandlerPrivateC1EP28QOAuthHttp'
            'ServerReplyHandler',
            self._addressOf(p),
        ))

  @overload(THIS)
  def __init__(self, other: QOAuthHttpServerReplyHandlerPrivate) -> None:
    """
    Notes what was given, for Qt's 'QOAuthHttpServerReplyHandlerPrivate::
    QOAuthHttpServerReplyHandlerPrivate(const
    QOAuthHttpServerReplyHandlerPrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate.html

    Parameters
    ----------

    other : QOAuthHttpServerReplyHandlerPrivate
      Passed on as a value: Qt reads the C++
      QOAuthHttpServerReplyHandlerPrivate, which stays Python's own.
    """
    #  QOAuthHttpServerReplyHandlerPrivate::
    #      QOAuthHttpServerReplyHandlerPrivate(const
    #      QOAuthHttpServerReplyHandlerPrivate &other)
    self._noteCreation(
        QOAuthHttpServerReplyHandlerPrivate, lambda: Rituals.callFrom(
            'QtNetworkAuth',
            'ritual_ZN35QOAuthHttpServerReplyHandlerPrivateC1ERKS_',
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

  def q_func(self) -> Optional[QOAuthHttpServerReplyHandler]:
    """
    Calls Qt's 'QOAuthHttpServerReplyHandler
    *QOAuthHttpServerReplyHandlerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate.html#q_func

    Returns
    -------

    Optional[QOAuthHttpServerReplyHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOAuthHttpServerReplyHandler
    #      *QOAuthHttpServerReplyHandlerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN35QOAuthHttpServerReplyHandlerPrivate6q_funcEv',
    )
    from . import QOAuthHttpServerReplyHandler
    return QOAuthHttpServerReplyHandler._cuteAt(address)

  def _q_clientConnected(self) -> None:
    """
    Calls Qt's 'void
    QOAuthHttpServerReplyHandlerPrivate::_q_clientConnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate.html
    """
    #  void QOAuthHttpServerReplyHandlerPrivate::_q_clientConnected()
    self.uglySide.call(
        'ritual_ZN35QOAuthHttpServerReplyHandlerPrivate18_q_clientConnected'
        'Ev',
    )

  @overload(QTcpSocket)
  @overload(NoneType)
  def _q_readData(self, socket: Optional[QTcpSocket]) -> None:
    """
    Calls Qt's 'void
    QOAuthHttpServerReplyHandlerPrivate::_q_readData(QTcpSocket *socket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate.html

    Parameters
    ----------

    socket : Optional[QTcpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOAuthHttpServerReplyHandlerPrivate::_q_readData(QTcpSocket
    #      *socket)
    self.uglySide.call(
        'ritual_ZN35QOAuthHttpServerReplyHandlerPrivate11_q_readDataEP10QTc'
        'pSocket',
        self._addressOf(socket),
    )

  @overload(QTcpSocket, QUrl)
  @overload(NoneType, QUrl)
  def _q_answerClient(self, socket: Optional[QTcpSocket], url: QUrl) -> None:
    """
    Calls Qt's 'void
    QOAuthHttpServerReplyHandlerPrivate::_q_answerClient(QTcpSocket *socket,
    const QUrl &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate.html

    Parameters
    ----------

    socket : Optional[QTcpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  void QOAuthHttpServerReplyHandlerPrivate::_q_answerClient(QTcpSocket
    #      *socket, const QUrl &url)
    self.uglySide.call(
        'ritual_ZN35QOAuthHttpServerReplyHandlerPrivate15_q_answerClientEP1'
        '0QTcpSocketRK4QUrl',
        self._addressOf(socket), self._valueOf(url),
    )

  def initializeLocalServer(self) -> None:
    """
    Calls Qt's 'void
    QOAuthHttpServerReplyHandlerPrivate::initializeLocalServer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate.html
    """
    #  void QOAuthHttpServerReplyHandlerPrivate::initializeLocalServer()
    self.uglySide.call(
        'ritual_ZN35QOAuthHttpServerReplyHandlerPrivate21initializeLocalSer'
        'verEv',
    )

  @overload(QHostAddress, int)
  def listen(self, address: QHostAddress, port: int) -> bool:
    """
    Calls Qt's 'bool QOAuthHttpServerReplyHandlerPrivate::listen(const
    QHostAddress &address, quint16 port)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthhttpserverreplyhandlerprivate.html#listen

    Parameters
    ----------

    address : QHostAddress
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own.

    port : int
      Passed on as it is.
    """
    #  bool QOAuthHttpServerReplyHandlerPrivate::listen(const QHostAddress
    #      &address, quint16 port)
    return self.uglySide.call(
        'ritual_ZN35QOAuthHttpServerReplyHandlerPrivate6listenERK12QHostAdd'
        'resst',
        self._valueOf(address), port,
    )
