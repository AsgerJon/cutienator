"""
QnxClientIo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qconnection_qnx_backend_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QnxClientIo to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject
from ..QtNetwork import QAbstractSocket
from . import QtROClientIoDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QIODevice, QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QnxClientIo(QtROClientIoDevice):
  """
  The cute side of Qt's QnxClientIo: a plain Python object standing in front
  of one C++ QnxClientIo.

  It is built on the cute 'QtROClientIoDevice', as Qt's QnxClientIo is built
  on Qt's QtROClientIoDevice, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QnxClientIo that has a ritual and that Python can
  call so far, 9 names in all: 'metaObject', 'tr', 'connection',
  'connectToServer', 'isOpen', 'onError', 'onStateChanged', 'doClose',
  'doDisconnectFromServer'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QnxClientIo that Python can read are
  attributes, 1 in all: 'm_socket'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QnxClientIo::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QnxClientIo::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QnxClientIo::~QnxClientIo()': the destructor: Python never removes
    a C++ QnxClientIo.

  What has no ritual
  ------------------

  2 of the 15 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QnxClientIo is created at the first use, not by
    'QnxClientIo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QnxClientIo.
  - Qt tells when it has removed the C++ QnxClientIo. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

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
    Calls Qt's 'QString QnxClientIo::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qnxclientio.html#tr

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
    #  QString QnxClientIo::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN11QnxClientIo2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QnxClientIo'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QnxClientIo, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_socket = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_socket.GET
  def _getM_socket(self) -> Optional[QQnxNativeIo]:
    """
    Reads Qt's data member 'QQnxNativeIo * QnxClientIo::m_socket'.
    """
    #  reads the data member QQnxNativeIo * QnxClientIo::m_socket
    address = self.uglySide.call('ritual_get_11QnxClientIo8m_socket')
    from . import QQnxNativeIo
    return QQnxNativeIo._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QnxClientIo::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnxclientio.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QnxClientIo::metaObject() const
    address = self.uglySide.call('ritual_ZNK11QnxClientIo10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def connection(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QnxClientIo::connection() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnxclientio.html#connection

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QnxClientIo::connection() const
    address = self.uglySide.call('ritual_ZNK11QnxClientIo10connectionEv')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  def isOpen(self) -> bool:
    """
    Calls Qt's 'bool QnxClientIo::isOpen() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnxclientio.html#isOpen
    """
    #  bool QnxClientIo::isOpen() const
    return self.uglySide.call('ritual_ZNK11QnxClientIo6isOpenEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_socket.SET
  def _setM_socket(self, value: QQnxNativeIo) -> None:
    """
    Writes Qt's data member 'QQnxNativeIo * QnxClientIo::m_socket'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QQnxNativeIo
    if not isinstance(value, (QQnxNativeIo, NoneType)):
      raise TypeException('m_socket', value, QQnxNativeIo, NoneType)
    #  writes the data member QQnxNativeIo * QnxClientIo::m_socket
    self.uglySide.call(
        'ritual_set_11QnxClientIo8m_socket', self._addressOf(value),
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

  @overload()
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's 'QnxClientIo::QnxClientIo(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qnxclientio.html#QnxClientIo

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QnxClientIo::QnxClientIo(QObject *parent)
    self._noteCreation(QnxClientIo, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN11QnxClientIoC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def connectToServer(self) -> None:
    """
    Calls Qt's 'void QnxClientIo::connectToServer()'.

    Qt's own words: https://doc.qt.io/qt-6/qnxclientio.html#connectToServer
    """
    #  void QnxClientIo::connectToServer()
    self.uglySide.call('ritual_ZN11QnxClientIo15connectToServerEv')

  @overload(QAbstractSocket.SocketError)
  def onError(self, error: QAbstractSocket.SocketError) -> None:
    """
    Calls Qt's 'void QnxClientIo::onError(QAbstractSocket::SocketError
    error)'.

    Qt's own words: https://doc.qt.io/qt-6/qnxclientio.html#onError

    Parameters
    ----------

    error : QAbstractSocket.SocketError
      Passed on as its number.
    """
    #  void QnxClientIo::onError(QAbstractSocket::SocketError error)
    self.uglySide.call(
        'ritual_ZN11QnxClientIo7onErrorEN15QAbstractSocket11SocketErrorE',
        error.value,
    )

  @overload(QAbstractSocket.SocketState)
  def onStateChanged(self, state: QAbstractSocket.SocketState) -> None:
    """
    Calls Qt's 'void QnxClientIo::onStateChanged(QAbstractSocket::SocketState
    state)'.

    Qt's own words: https://doc.qt.io/qt-6/qnxclientio.html#onStateChanged

    Parameters
    ----------

    state : QAbstractSocket.SocketState
      Passed on as its number.
    """
    #  void QnxClientIo::onStateChanged(QAbstractSocket::SocketState state)
    self.uglySide.call(
        'ritual_ZN11QnxClientIo14onStateChangedEN15QAbstractSocket11SocketS'
        'tateE',
        state.value,
    )

  def doClose(self) -> None:
    """
    Calls Qt's 'void QnxClientIo::doClose()'.

    Qt's own words: https://doc.qt.io/qt-6/qnxclientio.html#doClose
    """
    #  void QnxClientIo::doClose()
    self.uglySide.call('ritual_ZN11QnxClientIo7doCloseEv')

  def doDisconnectFromServer(self) -> None:
    """
    Calls Qt's 'void QnxClientIo::doDisconnectFromServer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnxclientio.html#doDisconnectFromServer
    """
    #  void QnxClientIo::doDisconnectFromServer()
    self.uglySide.call('ritual_ZN11QnxClientIo22doDisconnectFromServerEv')
