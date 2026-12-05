"""
QTcpSocket binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/qtcpsocket.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QAbstractSocket, QHostAddress

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QTcpSocketPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTcpSocketPrivate = WAIT['QTcpSocketPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTcpSocket(QAbstractSocket):
  """
  The cute side of Qt's QTcpSocket: a plain Python object standing in front
  of one C++ QTcpSocket.

  It is built on the cute 'QAbstractSocket', as Qt's QTcpSocket is built on
  Qt's QAbstractSocket, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QTcpSocket that has a ritual and that Python can
  call so far, 4 names in all: 'metaObject', 'tr', 'bind', 'd_func'. It can
  be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QTcpSocket::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QTcpSocket::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QTcpSocket::~QTcpSocket()': the destructor: Python never removes a
    C++ QTcpSocket.
  - Qt's 'const QTcpSocketPrivate *QTcpSocket::d_func() const': takes in
    Python what 'QTcpSocketPrivate *QTcpSocket::d_func()' takes.

  What has no ritual
  ------------------

  6 of the 17 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QTcpSocket is created at the first use, not by 'QTcpSocket(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTcpSocket.
  - Qt tells when it has removed the C++ QTcpSocket. Every call on the cute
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
    Calls Qt's 'QString QTcpSocket::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qtcpsocket.html#tr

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
    #  QString QTcpSocket::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtNetwork', 'ritual_ZN10QTcpSocket2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTcpSocket'

  #  What C++ makes a QTcpSocket of, unasked, where a QTcpSocket is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QTcpSocket is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QTcpSocketPrivate',)

  #  A C++ QTcpSocket Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTcpSocket'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QTcpSocket::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtcpsocket.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QTcpSocket::metaObject() const
    address = self.uglySide.call('ritual_ZNK10QTcpSocket10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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
    Notes what was given, for Qt's 'QTcpSocket::QTcpSocket(QObject *parent)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtcpsocket.html#QTcpSocket

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QTcpSocket::QTcpSocket(QObject *parent)
    self._noteCreation(QTcpSocket, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN10QTcpSocketC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QTcpSocketPrivate)
  @overload(QTcpSocketPrivate, QObject)
  @overload(QTcpSocketPrivate, NoneType)
  def __init__(
      self,
      dd: QTcpSocketPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QTcpSocket::QTcpSocket(QTcpSocketPrivate
    &dd, QObject *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtcpsocket.html#QTcpSocket

    Parameters
    ----------

    dd : QTcpSocketPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QTcpSocket::QTcpSocket(QTcpSocketPrivate &dd, QObject *parent)
    self._noteCreation(QTcpSocket, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN10QTcpSocketC1ER17QTcpSocketPrivateP7QObject',
        self._addressOf(dd), self._addressOf(parent, 'QObject'),
    ))

  @overload(QAbstractSocket.SocketType, QTcpSocketPrivate)
  @overload(QAbstractSocket.SocketType, QTcpSocketPrivate, QObject)
  @overload(QAbstractSocket.SocketType, QTcpSocketPrivate, NoneType)
  def __init__(
      self,
      socketType: QAbstractSocket.SocketType,
      dd: QTcpSocketPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QTcpSocket::QTcpSocket(QAbstractSocket::SocketType socketType,
    QTcpSocketPrivate &dd, QObject *parent)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/qtcpsocket.html#QTcpSocket

    Parameters
    ----------

    socketType : QAbstractSocket.SocketType
      Passed on as its number.

    dd : QTcpSocketPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QTcpSocket::QTcpSocket(QAbstractSocket::SocketType socketType,
    #      QTcpSocketPrivate &dd, QObject *parent)
    self._noteCreation(QTcpSocket, lambda: Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN10QTcpSocketC1EN15QAbstractSocket10SocketTypeER17QTcpSock'
        'etPrivateP7QObject',
        socketType.value, self._addressOf(dd), self._addressOf(parent,
        'QObject'),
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

  @overload(QHostAddress.SpecialAddress)
  @overload(QHostAddress.SpecialAddress, int)
  @overload(QHostAddress.SpecialAddress, int, QAbstractSocket.BindMode)
  def bind(
      self,
      addr: QHostAddress.SpecialAddress,
      port: int = 0,
      mode: QAbstractSocket.BindMode = (
          QAbstractSocket.BindMode.DefaultForPlatform),
  ) -> bool:
    """
    Calls Qt's 'bool QTcpSocket::bind(QHostAddress::SpecialAddress addr,
    quint16 port, BindMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qtcpsocket.html#bind

    Parameters
    ----------

    addr : QHostAddress.SpecialAddress
      Passed on as its number.

    port : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    mode : QAbstractSocket.BindMode
      Passed on as its number. May be left out, as in Qt: it is then
      QAbstractSocket.BindMode.DefaultForPlatform.
    """
    #  bool QTcpSocket::bind(QHostAddress::SpecialAddress addr, quint16 port,
    #      BindMode mode)
    return self.uglySide.call(
        'ritual_ZN10QTcpSocket4bindEN12QHostAddress14SpecialAddressEt6QFlag'
        'sIN15QAbstractSocket8BindFlagEE',
        addr.value, port, mode.value,
    )

  def d_func(self) -> Optional[QTcpSocketPrivate]:
    """
    Calls Qt's 'QTcpSocketPrivate *QTcpSocket::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qtcpsocket.html#d_func

    Returns
    -------

    Optional[QTcpSocketPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTcpSocketPrivate *QTcpSocket::d_func()
    address = self.uglySide.call('ritual_ZN10QTcpSocket6d_funcEv')
    from . import QTcpSocketPrivate
    return QTcpSocketPrivate._cuteAt(address)


#  Qt's 'QList<QTcpSocket *>': the list of QTcpSocket, which
#  'QList[QTcpSocket]' gives. It is made here, so that there is one as soon
#  as there can be a QTcpSocket.
QList.createSpecialization(
    QTcpSocket, 'address',
    make='ritual_list_make_QTcpSocket_ptr',
    add='ritual_list_add_QTcpSocket_ptr',
    size='ritual_list_size_QTcpSocket_ptr',
    at='ritual_list_at_QTcpSocket_ptr',
    drop='ritual_list_drop_QTcpSocket_ptr',
)
