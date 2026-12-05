"""
QModbusRtuSerialServer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/qmodbusrtuserialserver.h, Qt 6.12.0. Changes made here are
#  lost.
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
  from . import QModbusPdu, QModbusResponse, QModbusRtuSerialServerPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModbusPdu = WAIT['QModbusPdu']
  QModbusRtuSerialServerPrivate = WAIT['QModbusRtuSerialServerPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QModbusRtuSerialServer(QModbusServer):
  """
  The cute side of Qt's QModbusRtuSerialServer: a plain Python object
  standing in front of one C++ QModbusRtuSerialServer.

  It is built on the cute 'QModbusServer', as Qt's QModbusRtuSerialServer is
  built on Qt's QModbusServer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QModbusRtuSerialServer that has a ritual and that
  Python can call so far, 9 names in all: 'metaObject', 'tr', 'd_func',
  'processesBroadcast', 'interFrameDelay', 'setInterFrameDelay', 'open',
  'close', 'processRequest'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QModbusRtuSerialServer::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QModbusRtuSerialServer::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QModbusRtuSerialServerPrivate
    *QModbusRtuSerialServer::d_func() const': takes in Python what
    'QModbusRtuSerialServerPrivate *QModbusRtuSerialServer::d_func()' takes.
  - Qt's 'QModbusRtuSerialServer::~QModbusRtuSerialServer()': the destructor:
    Python never removes a C++ QModbusRtuSerialServer.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QModbusRtuSerialServer is created at the first use, not by
    'QModbusRtuSerialServer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QModbusRtuSerialServer.
  - Qt tells when it has removed the C++ QModbusRtuSerialServer. Every call
    on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QModbusRtuSerialServer::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusrtuserialserver.html#tr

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
    #  QString QModbusRtuSerialServer::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN22QModbusRtuSerialServer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QModbusRtuSerialServer'

  #  What C++ makes a QModbusRtuSerialServer of, unasked, where a
  #  QModbusRtuSerialServer is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QModbusRtuSerialServer is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QModbusRtuSerialServerPrivate',)

  #  A C++ QModbusRtuSerialServer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QModbusRtuSerialServer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QModbusRtuSerialServer::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrtuserialserver.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QModbusRtuSerialServer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QModbusRtuSerialServer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def processesBroadcast(self) -> bool:
    """
    Calls Qt's 'bool QModbusRtuSerialServer::processesBroadcast() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrtuserialserver.html#processesBroadcast
    """
    #  bool QModbusRtuSerialServer::processesBroadcast() const
    ritual = 'ritual_ZNK22QModbusRtuSerialServer18processesBroadcastEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QModbusRtuSerialServer18processesBroadcastEv'
    return self.uglySide.call(ritual)

  def interFrameDelay(self) -> int:
    """
    Calls Qt's 'int QModbusRtuSerialServer::interFrameDelay() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrtuserialserver.html#interFrameDelay
    """
    #  int QModbusRtuSerialServer::interFrameDelay() const
    return self.uglySide.call(
        'ritual_ZNK22QModbusRtuSerialServer15interFrameDelayEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setInterFrameDelay(self, microseconds: int) -> None:
    """
    Calls Qt's 'void QModbusRtuSerialServer::setInterFrameDelay(int
    microseconds)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrtuserialserver.html#setInterFrameDelay

    Parameters
    ----------

    microseconds : int
      Passed on as it is.
    """
    #  void QModbusRtuSerialServer::setInterFrameDelay(int microseconds)
    self.uglySide.call(
        'ritual_ZN22QModbusRtuSerialServer18setInterFrameDelayEi',
        microseconds,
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
    Notes what was given, for Qt's
    'QModbusRtuSerialServer::QModbusRtuSerialServer(QObject *parent)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrtuserialserver.html#QModbusRtuSerialServer

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QModbusRtuSerialServer::QModbusRtuSerialServer(QObject *parent)
    self._noteCreation(QModbusRtuSerialServer, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN22QModbusRtuSerialServerC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QModbusRtuSerialServerPrivate)
  @overload(QModbusRtuSerialServerPrivate, QObject)
  @overload(QModbusRtuSerialServerPrivate, NoneType)
  def __init__(
      self,
      dd: QModbusRtuSerialServerPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QModbusRtuSerialServer::QModbusRtuSerialServer(
    QModbusRtuSerialServerPrivate &dd, QObject *parent)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrtuserialserver.html#QModbusRtuSerialServer

    Parameters
    ----------

    dd : QModbusRtuSerialServerPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QModbusRtuSerialServer::QModbusRtuSerialServer(
    #      QModbusRtuSerialServerPrivate &dd, QObject *parent)
    self._noteCreation(QModbusRtuSerialServer, lambda: Rituals.callFrom(
        'QtSerialBus',
        'ritual_ZN22QModbusRtuSerialServerC1ER29QModbusRtuSerialServerPriva'
        'teP7QObject',
        self._addressOf(dd), self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[QModbusRtuSerialServerPrivate]:
    """
    Calls Qt's 'QModbusRtuSerialServerPrivate
    *QModbusRtuSerialServer::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusrtuserialserver.html#d_func

    Returns
    -------

    Optional[QModbusRtuSerialServerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QModbusRtuSerialServerPrivate *QModbusRtuSerialServer::d_func()
    address = self.uglySide.call(
        'ritual_ZN22QModbusRtuSerialServer6d_funcEv',
    )
    from . import QModbusRtuSerialServerPrivate
    return QModbusRtuSerialServerPrivate._cuteAt(address)

  def open(self) -> bool:
    """
    Calls Qt's 'bool QModbusRtuSerialServer::open()'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusrtuserialserver.html#open
    """
    #  bool QModbusRtuSerialServer::open()
    ritual = 'ritual_ZN22QModbusRtuSerialServer4openEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QModbusRtuSerialServer4openEv'
    return self.uglySide.call(ritual)

  def close(self) -> None:
    """
    Calls Qt's 'void QModbusRtuSerialServer::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusrtuserialserver.html#close
    """
    #  void QModbusRtuSerialServer::close()
    ritual = 'ritual_ZN22QModbusRtuSerialServer5closeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QModbusRtuSerialServer5closeEv'
    self.uglySide.call(ritual)

  @overload(QModbusPdu)
  def processRequest(self, request: QModbusPdu) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse QModbusRtuSerialServer::processRequest(const
    QModbusPdu &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrtuserialserver.html#processRequest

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
    #  QModbusResponse QModbusRtuSerialServer::processRequest(const
    #      QModbusPdu &request)
    ritual = (
        'ritual_ZN22QModbusRtuSerialServer14processRequestERK10QModbusPdu')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QModbusRtuSerialServer14processRequestERK10QModbu'
          'sPdu')
    address = self.uglySide.call(ritual, self._valueOf(request))
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)
