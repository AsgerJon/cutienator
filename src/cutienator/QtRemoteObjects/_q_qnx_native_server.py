"""
QQnxNativeServer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/qconnection_qnx_server.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QMetaObject
  from . import QIOQnxSource

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQnxNativeServer(QObject):
  """
  The cute side of Qt's QQnxNativeServer: a plain Python object standing in
  front of one C++ QQnxNativeServer.

  It is built on the cute 'QObject', as Qt's QQnxNativeServer is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQnxNativeServer that has a ritual and that Python
  can call so far, 12 names in all: 'metaObject', 'tr', 'd_func',
  'newConnection', 'close', 'hasPendingConnections', 'isListening', 'listen',
  'nextPendingConnection', 'serverName', 'waitForNewConnection',
  'onSourceClosed'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQnxNativeServer::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQnxNativeServer::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'const QQnxNativeServerPrivate *QQnxNativeServer::d_func() const':
    takes in Python what 'QQnxNativeServerPrivate
    *QQnxNativeServer::d_func()' takes.
  - Qt's 'QQnxNativeServer::~QQnxNativeServer()': the destructor: Python
    never removes a C++ QQnxNativeServer.

  What has no ritual
  ------------------

  4 of the 21 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QQnxNativeServer is created at the first use, not by
    'QQnxNativeServer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQnxNativeServer.
  - Qt tells when it has removed the C++ QQnxNativeServer. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QQnxNativeServer::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqnxnativeserver.html#tr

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
    #  QString QQnxNativeServer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN16QQnxNativeServer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQnxNativeServer'
  #  The signals Qt declares in QQnxNativeServer, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('newConnection',)

  #  A C++ QQnxNativeServer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQnxNativeServer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQnxNativeServer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqnxnativeserver.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQnxNativeServer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QQnxNativeServer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def hasPendingConnections(self) -> bool:
    """
    Calls Qt's 'bool QQnxNativeServer::hasPendingConnections() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqnxnativeserver.html#hasPendingConnections
    """
    #  bool QQnxNativeServer::hasPendingConnections() const
    return self.uglySide.call(
        'ritual_ZNK16QQnxNativeServer21hasPendingConnectionsEv',
    )

  def isListening(self) -> bool:
    """
    Calls Qt's 'bool QQnxNativeServer::isListening() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqnxnativeserver.html#isListening
    """
    #  bool QQnxNativeServer::isListening() const
    return self.uglySide.call('ritual_ZNK16QQnxNativeServer11isListeningEv')

  def serverName(self) -> str:
    """
    Calls Qt's 'QString QQnxNativeServer::serverName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqnxnativeserver.html#serverName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQnxNativeServer::serverName() const
    return self.uglySide.call('ritual_ZNK16QQnxNativeServer10serverNameEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Notes what was given, for Qt's
    'QQnxNativeServer::QQnxNativeServer(QObject *parent)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqnxnativeserver.html#QQnxNativeServer

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQnxNativeServer::QQnxNativeServer(QObject *parent)
    self._noteCreation(QQnxNativeServer, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN16QQnxNativeServerC1EP7QObject',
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QQnxNativeServerPrivate *QQnxNativeServer::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqnxnativeserver.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QQnxNativeServerPrivate *', as a number;
      None when Qt gave back no address.
    """
    #  QQnxNativeServerPrivate *QQnxNativeServer::d_func()
    return self.uglySide.call('ritual_ZN16QQnxNativeServer6d_funcEv')

  def newConnection(self) -> None:
    """
    Calls Qt's 'void QQnxNativeServer::newConnection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqnxnativeserver.html#newConnection
    """
    #  void QQnxNativeServer::newConnection()
    self.uglySide.call('ritual_ZN16QQnxNativeServer13newConnectionEv')

  def close(self) -> None:
    """
    Calls Qt's 'void QQnxNativeServer::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qqnxnativeserver.html#close
    """
    #  void QQnxNativeServer::close()
    self.uglySide.call('ritual_ZN16QQnxNativeServer5closeEv')

  @overload(str)
  def listen(self, name: str) -> bool:
    """
    Calls Qt's 'bool QQnxNativeServer::listen(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qqnxnativeserver.html#listen

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQnxNativeServer::listen(const QString &name)
    return self.uglySide.call(
        'ritual_ZN16QQnxNativeServer6listenERK7QString', name,
    )

  def nextPendingConnection(self) -> Optional[QIOQnxSource]:
    """
    Calls Qt's 'QSharedPointer<QIOQnxSource>
    QQnxNativeServer::nextPendingConnection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqnxnativeserver.html#nextPendingConnection

    Returns
    -------

    Optional[QIOQnxSource]
      The cute object the QSharedPointer<QIOQnxSource> Qt gave back points
      at, which holds a copy of it, so the object lives as long as Python
      holds it; None when it points at none.
    """
    #  QSharedPointer<QIOQnxSource> QQnxNativeServer::nextPendingConnection()
    address = self.uglySide.call(
        'ritual_ZN16QQnxNativeServer21nextPendingConnectionEv',
    )
    from . import QIOQnxSource
    return QIOQnxSource._cuteShared(
        address,
        'QtRemoteObjects',
        'QQnxNativeServer__qsp_QIOQnxSource')

  @overload()
  @overload(int)
  def waitForNewConnection(self, msec: int = 0) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool QQnxNativeServer::waitForNewConnection(int msec, bool
    *timedOut)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqnxnativeserver.html#waitForNewConnection

    Parameters
    ----------

    msec : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'timedOut'.
    """
    #  bool QQnxNativeServer::waitForNewConnection(int msec, bool *timedOut)
    timedOut = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZN16QQnxNativeServer20waitForNewConnectionEiPb',
        msec, ctypes.addressof(timedOut),
    )
    return given, timedOut.value

  def onSourceClosed(self) -> None:
    """
    Calls Qt's 'void QQnxNativeServer::onSourceClosed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqnxnativeserver.html#onSourceClosed
    """
    #  void QQnxNativeServer::onSourceClosed()
    self.uglySide.call('ritual_ZN16QQnxNativeServer14onSourceClosedEv')
