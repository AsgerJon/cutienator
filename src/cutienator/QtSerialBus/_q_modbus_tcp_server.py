"""
QModbusTcpServer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/qmodbustcpserver.h, Qt 6.12.0. Changes made here are lost,
#  save 'installConnectionObserver', written by hand on 2026-12-24, and kept
#  by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QModbusServer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtNetwork import QTcpSocket
  from . import QModbusPdu, QModbusResponse, QModbusTcpConnectionObserver
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModbusPdu = WAIT['QModbusPdu']
  QModbusTcpConnectionObserver = WAIT['QModbusTcpConnectionObserver']
  QTcpSocket = WAIT['QTcpSocket']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QModbusTcpServer(QModbusServer):
  """
  The cute side of Qt's QModbusTcpServer: a plain Python object standing in
  front of one C++ QModbusTcpServer.

  It is built on the cute 'QModbusServer', as Qt's QModbusTcpServer is built
  on Qt's QModbusServer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QModbusTcpServer that has a ritual and that Python
  can call so far, 7 names in all: 'metaObject', 'tr',
  'installConnectionObserver', 'modbusClientDisconnected', 'open', 'close',
  'processRequest'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QModbusTcpServer::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QModbusTcpServer::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QModbusTcpServer::~QModbusTcpServer()': the destructor: Python
    never removes a C++ QModbusTcpServer.

  What has no ritual
  ------------------

  5 of the 16 functions Qt declares: 5 not a gap.

  What to expect
  --------------

  - The C++ QModbusTcpServer is created by 'QModbusTcpServer(...)' at once,
    as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QModbusTcpServer.
  - Qt tells when it has removed the C++ QModbusTcpServer. Every call on the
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
    Calls Qt's 'QString QModbusTcpServer::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbustcpserver.html#tr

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
    #  QString QModbusTcpServer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN16QModbusTcpServer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QModbusTcpServer'
  #  The signals Qt declares in QModbusTcpServer, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('modbusClientDisconnected',)

  #  A C++ QModbusTcpServer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QModbusTcpServer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QModbusTcpServer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbustcpserver.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QModbusTcpServer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QModbusTcpServer10metaObjectEv',
    )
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
    Calls Qt's 'QModbusTcpServer::QModbusTcpServer(QObject *parent)' at once:
    Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbustcpserver.html#QModbusTcpServer

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QModbusTcpServer::QModbusTcpServer(QObject *parent)
    self._noteCreation(QModbusTcpServer, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN16QModbusTcpServerC1EP7QObject',
        self._addressOf(parent),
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

  @overload(QModbusTcpConnectionObserver)
  @overload(NoneType)
  def installConnectionObserver(
      self,
      observer: Optional[QModbusTcpConnectionObserver],
  ) -> None:
    """
    Calls Qt's 'void
    QModbusTcpServer::installConnectionObserver(QModbusTcpConnectionObserver
    *observer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbustcpserver.html#installConnectionObserver

    Parameters
    ----------

    observer : Optional[QModbusTcpConnectionObserver]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    ValueError
      Something has it already; see '_refuseTaken'.
    """
    self._refuseTaken(observer)
    #  void QModbusTcpServer::installConnectionObserver(
    #      QModbusTcpConnectionObserver *observer)
    self.uglySide.call(
        'ritual_ZN16QModbusTcpServer25installConnectionObserverEP28QModbusT'
        'cpConnectionObserver',
        self._addressOf(observer),
    )

  @overload(QTcpSocket)
  @overload(NoneType)
  def modbusClientDisconnected(
      self,
      modbusClient: Optional[QTcpSocket],
  ) -> None:
    """
    Calls Qt's 'void QModbusTcpServer::modbusClientDisconnected(QTcpSocket
    *modbusClient)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbustcpserver.html#modbusClientDisconnected

    Parameters
    ----------

    modbusClient : Optional[QTcpSocket]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QModbusTcpServer::modbusClientDisconnected(QTcpSocket
    #      *modbusClient)
    self.uglySide.call(
        'ritual_ZN16QModbusTcpServer24modbusClientDisconnectedEP10QTcpSocke'
        't',
        self._addressOf(modbusClient),
    )

  def open(self) -> bool:
    """
    Calls Qt's 'bool QModbusTcpServer::open()'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbustcpserver.html#open
    """
    #  bool QModbusTcpServer::open()
    ritual = 'ritual_ZN16QModbusTcpServer4openEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QModbusTcpServer4openEv'
    return self.uglySide.call(ritual)

  def close(self) -> None:
    """
    Calls Qt's 'void QModbusTcpServer::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbustcpserver.html#close
    """
    #  void QModbusTcpServer::close()
    ritual = 'ritual_ZN16QModbusTcpServer5closeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QModbusTcpServer5closeEv'
    self.uglySide.call(ritual)

  @overload(QModbusPdu)
  def processRequest(self, request: QModbusPdu) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse QModbusTcpServer::processRequest(const
    QModbusPdu &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbustcpserver.html#processRequest

    Parameters
    ----------

    request : QModbusPdu
      Passed on as a value: Qt reads the C++ QModbusPdu, which stays Python's
      own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse QModbusTcpServer::processRequest(const QModbusPdu
    #      &request)
    ritual = 'ritual_ZN16QModbusTcpServer14processRequestERK10QModbusPdu'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN16QModbusTcpServer14processRequestERK10QModbusPdu')
    address = self.uglySide.call(ritual, self._valueOf(request))
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)
