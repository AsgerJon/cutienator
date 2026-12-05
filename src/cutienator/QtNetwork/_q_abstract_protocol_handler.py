"""
QAbstractProtocolHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qabstractprotocolhandler_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QAbstractProtocolHandler to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QHttpNetworkConnectionChannel, QHttpNetworkReply
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHttpNetworkConnectionChannel = WAIT['QHttpNetworkConnectionChannel']
  QHttpNetworkReply = WAIT['QHttpNetworkReply']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractProtocolHandler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractProtocolHandler: a plain Python object
  standing in front of one C++ QAbstractProtocolHandler.

  What exists
  -----------

  Every function of Qt's QAbstractProtocolHandler that has a ritual and that
  Python can call so far, 5 names in all: '_q_receiveReply', '_q_readyRead',
  'sendRequest', 'tryRemoveReply', 'setReply'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QAbstractProtocolHandler
  that Python can read are attributes, 4 in all: 'm_channel', 'm_reply',
  'm_socket', 'm_connection'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractProtocolHandler::~QAbstractProtocolHandler()': the
    destructor: Python never removes a C++ QAbstractProtocolHandler.

  What to expect
  --------------

  - The C++ QAbstractProtocolHandler is created at the first use, not by
    'QAbstractProtocolHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractProtocolHandler.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractProtocolHandler'

  #  What C++ makes a QAbstractProtocolHandler of, unasked, where a
  #  QAbstractProtocolHandler is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QAbstractProtocolHandler is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QHttpNetworkConnectionChannel',)

  #  A C++ QAbstractProtocolHandler Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractProtocolHandler'

  #  The functions Qt calls itself that QAbstractProtocolHandler is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      '_q_receiveReply': (
          ('_ZN24QAbstractProtocolHandler15_q_receiveReplyEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      '_q_readyRead': (
          ('_ZN24QAbstractProtocolHandler12_q_readyReadEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'sendRequest': (
          ('_ZN24QAbstractProtocolHandler11sendRequestEv',
           ('bool', 'number', ''),
           ()),
      ),
      'tryRemoveReply': (
          ('_ZN24QAbstractProtocolHandler14tryRemoveReplyEP17QHttpNetworkRe'
           'ply',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtNetwork:QHttpNetworkReply'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractProtocolHandler, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_channel = Field()
  m_reply = Field()
  m_socket = Field()
  m_connection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_channel.GET
  def _getM_channel(self) -> Optional[QHttpNetworkConnectionChannel]:
    """
    Reads Qt's data member 'QHttpNetworkConnectionChannel *
    QAbstractProtocolHandler::m_channel'.
    """
    #  reads the data member QHttpNetworkConnectionChannel *
    #      QAbstractProtocolHandler::m_channel
    address = self._callAs(
        'QAbstractProtocolHandler',
        'ritual_get_24QAbstractProtocolHandler9m_channel',
    )
    from . import QHttpNetworkConnectionChannel
    return QHttpNetworkConnectionChannel._cuteAt(address)

  @m_reply.GET
  def _getM_reply(self) -> Optional[QHttpNetworkReply]:
    """
    Reads Qt's data member 'QHttpNetworkReply *
    QAbstractProtocolHandler::m_reply'.
    """
    #  reads the data member QHttpNetworkReply *
    #      QAbstractProtocolHandler::m_reply
    address = self._callAs(
        'QAbstractProtocolHandler',
        'ritual_get_24QAbstractProtocolHandler7m_reply',
    )
    from . import QHttpNetworkReply
    return QHttpNetworkReply._cuteAt(address)

  @m_socket.GET
  def _getM_socket(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice * QAbstractProtocolHandler::m_socket'.
    """
    #  reads the data member QIODevice * QAbstractProtocolHandler::m_socket
    address = self._callAs(
        'QAbstractProtocolHandler',
        'ritual_get_24QAbstractProtocolHandler8m_socket',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @m_connection.GET
  def _getM_connection(self) -> Optional[QHttpNetworkConnection]:
    """
    Reads Qt's data member 'QHttpNetworkConnection *
    QAbstractProtocolHandler::m_connection'.
    """
    #  reads the data member QHttpNetworkConnection *
    #      QAbstractProtocolHandler::m_connection
    address = self._callAs(
        'QAbstractProtocolHandler',
        'ritual_get_24QAbstractProtocolHandler12m_connection',
    )
    from . import QHttpNetworkConnection
    return QHttpNetworkConnection._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_channel.SET
  def _setM_channel(self, value: QHttpNetworkConnectionChannel) -> None:
    """
    Writes Qt's data member 'QHttpNetworkConnectionChannel *
    QAbstractProtocolHandler::m_channel'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QHttpNetworkConnectionChannel
    if not isinstance(value, (QHttpNetworkConnectionChannel, NoneType)):
      raise TypeException(
          'm_channel', value, QHttpNetworkConnectionChannel, NoneType)
    #  writes the data member QHttpNetworkConnectionChannel *
    #      QAbstractProtocolHandler::m_channel
    self._callAs(
        'QAbstractProtocolHandler',
        'ritual_set_24QAbstractProtocolHandler9m_channel',
        self._addressOf(value),
    )

  @m_reply.SET
  def _setM_reply(self, value: QHttpNetworkReply) -> None:
    """
    Writes Qt's data member 'QHttpNetworkReply *
    QAbstractProtocolHandler::m_reply'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QHttpNetworkReply
    if not isinstance(value, (QHttpNetworkReply, NoneType)):
      raise TypeException('m_reply', value, QHttpNetworkReply, NoneType)
    #  writes the data member QHttpNetworkReply *
    #      QAbstractProtocolHandler::m_reply
    self._callAs(
        'QAbstractProtocolHandler',
        'ritual_set_24QAbstractProtocolHandler7m_reply',
        self._addressOf(value),
    )

  @m_socket.SET
  def _setM_socket(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice * QAbstractProtocolHandler::m_socket'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('m_socket', value, QIODevice, NoneType)
    #  writes the data member QIODevice * QAbstractProtocolHandler::m_socket
    self._callAs(
        'QAbstractProtocolHandler',
        'ritual_set_24QAbstractProtocolHandler8m_socket',
        self._addressOf(value),
    )

  @m_connection.SET
  def _setM_connection(self, value: QHttpNetworkConnection) -> None:
    """
    Writes Qt's data member 'QHttpNetworkConnection *
    QAbstractProtocolHandler::m_connection'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QHttpNetworkConnection
    if not isinstance(value, (QHttpNetworkConnection, NoneType)):
      raise TypeException(
          'm_connection', value, QHttpNetworkConnection, NoneType)
    #  writes the data member QHttpNetworkConnection *
    #      QAbstractProtocolHandler::m_connection
    self._callAs(
        'QAbstractProtocolHandler',
        'ritual_set_24QAbstractProtocolHandler12m_connection',
        self._addressOf(value),
    )

  @overload(QHttpNetworkReply)
  @overload(NoneType)
  def setReply(self, reply: Optional[QHttpNetworkReply]) -> None:
    """
    Calls Qt's 'void QAbstractProtocolHandler::setReply(QHttpNetworkReply
    *reply)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotocolhandler.html#setReply

    Parameters
    ----------

    reply : Optional[QHttpNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractProtocolHandler::setReply(QHttpNetworkReply *reply)
    self._callAs(
        'QAbstractProtocolHandler',
        'ritual_ZN24QAbstractProtocolHandler8setReplyEP17QHttpNetworkReply',
        self._addressOf(reply),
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

  @overload(QHttpNetworkConnectionChannel)
  @overload(NoneType)
  def __init__(
      self,
      channel: Optional[QHttpNetworkConnectionChannel],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractProtocolHandler::QAbstractProtocolHandler(
    QHttpNetworkConnectionChannel *channel)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotocolhandler.html

    Parameters
    ----------

    channel : Optional[QHttpNetworkConnectionChannel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QAbstractProtocolHandler::QAbstractProtocolHandler(
    #      QHttpNetworkConnectionChannel *channel)
    self._noteCreation(QAbstractProtocolHandler, lambda: Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN24QAbstractProtocolHandlerC1EP29QHttpNetworkConnectionCha'
        'nnel',
        self._addressOf(channel),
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

  @abstract
  def _q_receiveReply(self) -> None:
    """
    Qt's 'void QAbstractProtocolHandler::_q_receiveReply()', an abstract
    method: a class built on QAbstractProtocolHandler writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotocolhandler.html#_q_receiveReply
    """

  @abstract
  def _q_readyRead(self) -> None:
    """
    Qt's 'void QAbstractProtocolHandler::_q_readyRead()', an abstract method:
    a class built on QAbstractProtocolHandler writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotocolhandler.html#_q_readyRead
    """

  @abstract
  def sendRequest(self) -> bool:
    """
    Qt's 'bool QAbstractProtocolHandler::sendRequest()', an abstract method:
    a class built on QAbstractProtocolHandler writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotocolhandler.html#sendRequest
    """

  @overload(QHttpNetworkReply)
  @overload(NoneType)
  def tryRemoveReply(self, reply: Optional[QHttpNetworkReply]) -> bool:
    """
    Calls Qt's 'bool
    QAbstractProtocolHandler::tryRemoveReply(QHttpNetworkReply *reply)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractprotocolhandler.html#tryRemoveReply

    Parameters
    ----------

    reply : Optional[QHttpNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QAbstractProtocolHandler::tryRemoveReply(QHttpNetworkReply
    #      *reply)
    ritual = (
        'ritual_ZN24QAbstractProtocolHandler14tryRemoveReplyEP17QHttpNetwor'
        'kReply')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QAbstractProtocolHandler14tryRemoveReplyEP17QHttp'
          'NetworkReply')
    return self._callAs(
        'QAbstractProtocolHandler', ritual, self._addressOf(reply),
    )
