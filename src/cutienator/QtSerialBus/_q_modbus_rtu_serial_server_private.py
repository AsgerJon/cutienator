"""
QModbusRtuSerialServerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/6.12.0/QtSerialBus/private/qmodbusrtuserialserver_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QModbusRtuSerialServerPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QModbusServerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QIODevice
  from . import QModbusRtuSerialServer

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QModbusRtuSerialServerPrivate(QModbusServerPrivate):
  """
  The cute side of Qt's QModbusRtuSerialServerPrivate: a plain Python object
  standing in front of one C++ QModbusRtuSerialServerPrivate.

  It is built on the cute 'QModbusServerPrivate', as Qt's
  QModbusRtuSerialServerPrivate is built on Qt's QModbusServerPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QModbusRtuSerialServerPrivate that has a ritual and
  that Python can call so far, 4 names in all: 'q_func', 'setupSerialPort',
  'setupEnvironment', 'device'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QModbusRtuSerialServerPrivate that
  Python can read are attributes, 4 in all: 'm_requestBuffer',
  'm_processesBroadcast', 'm_serialPort', 'm_interFrameTimer'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QModbusRtuSerialServer
    *QModbusRtuSerialServerPrivate::q_func() const': takes in Python what
    'QModbusRtuSerialServer *QModbusRtuSerialServerPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QModbusRtuSerialServerPrivate is created at the first use, not by
    'QModbusRtuSerialServerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QModbusRtuSerialServerPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QModbusRtuSerialServerPrivate'

  #  A C++ QModbusRtuSerialServerPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QModbusRtuSerialServerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QModbusRtuSerialServerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_requestBuffer = Field()
  m_processesBroadcast = Field()
  m_serialPort = Field()
  m_interFrameTimer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_requestBuffer.GET
  def _getM_requestBuffer(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QModbusRtuSerialServerPrivate::m_requestBuffer' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QModbusRtuSerialServerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QModbusRtuSerialServerPrivate::m_requestBuffer
    address = self.uglySide.call(
        'ritual_get_29QModbusRtuSerialServerPrivate15m_requestBuffer',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_processesBroadcast.GET
  def _getM_processesBroadcast(self) -> bool:
    """
    Reads Qt's data member 'bool
    QModbusRtuSerialServerPrivate::m_processesBroadcast'.
    """
    #  reads the data member bool
    #      QModbusRtuSerialServerPrivate::m_processesBroadcast
    return self.uglySide.call(
        'ritual_get_29QModbusRtuSerialServerPrivate20m_processesBroadcast',
    )

  @m_serialPort.GET
  def _getM_serialPort(self) -> Optional[QSerialPort]:
    """
    Reads Qt's data member 'QSerialPort *
    QModbusRtuSerialServerPrivate::m_serialPort'.
    """
    #  reads the data member QSerialPort *
    #      QModbusRtuSerialServerPrivate::m_serialPort
    address = self.uglySide.call(
        'ritual_get_29QModbusRtuSerialServerPrivate12m_serialPort',
    )
    from ..QtSerialPort import QSerialPort
    return QSerialPort._cuteAt(address)

  @m_interFrameTimer.GET
  def _getM_interFrameTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    QModbusRtuSerialServerPrivate::m_interFrameTimer' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QModbusRtuSerialServerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QElapsedTimer
    #      QModbusRtuSerialServerPrivate::m_interFrameTimer
    address = self.uglySide.call(
        'ritual_get_29QModbusRtuSerialServerPrivate17m_interFrameTimer',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  def device(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QModbusRtuSerialServerPrivate::device() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrtuserialserverprivate.html#device

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QModbusRtuSerialServerPrivate::device() const
    ritual = 'ritual_ZNK29QModbusRtuSerialServerPrivate6deviceEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK29QModbusRtuSerialServerPrivate6deviceEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_requestBuffer.SET
  def _setM_requestBuffer(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QModbusRtuSerialServerPrivate::m_requestBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_requestBuffer', value, QByteArray)
    #  writes the data member QByteArray
    #      QModbusRtuSerialServerPrivate::m_requestBuffer
    self.uglySide.call(
        'ritual_set_29QModbusRtuSerialServerPrivate15m_requestBuffer',
        self._valueOf(value),
    )

  @m_processesBroadcast.SET
  def _setM_processesBroadcast(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QModbusRtuSerialServerPrivate::m_processesBroadcast'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_processesBroadcast', value, bool)
    #  writes the data member bool
    #      QModbusRtuSerialServerPrivate::m_processesBroadcast
    self.uglySide.call(
        'ritual_set_29QModbusRtuSerialServerPrivate20m_processesBroadcast',
        value,
    )

  @m_serialPort.SET
  def _setM_serialPort(self, value: QSerialPort) -> None:
    """
    Writes Qt's data member 'QSerialPort *
    QModbusRtuSerialServerPrivate::m_serialPort'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtSerialPort import QSerialPort
    if not isinstance(value, (QSerialPort, NoneType)):
      raise TypeException('m_serialPort', value, QSerialPort, NoneType)
    #  writes the data member QSerialPort *
    #      QModbusRtuSerialServerPrivate::m_serialPort
    self.uglySide.call(
        'ritual_set_29QModbusRtuSerialServerPrivate12m_serialPort',
        self._addressOf(value),
    )

  @m_interFrameTimer.SET
  def _setM_interFrameTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QModbusRtuSerialServerPrivate::m_interFrameTimer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('m_interFrameTimer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      QModbusRtuSerialServerPrivate::m_interFrameTimer
    self.uglySide.call(
        'ritual_set_29QModbusRtuSerialServerPrivate17m_interFrameTimer',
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QModbusRtuSerialServerPrivate::QModbusRtuSerialServerPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrtuserialserverprivate.html
    """
    #  QModbusRtuSerialServerPrivate::QModbusRtuSerialServerPrivate()
    self._noteCreation(
        QModbusRtuSerialServerPrivate, lambda: Rituals.callFrom(
            'QtSerialBus', 'ritual_ZN29QModbusRtuSerialServerPrivateC1Ev',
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

  def q_func(self) -> Optional[QModbusRtuSerialServer]:
    """
    Calls Qt's 'QModbusRtuSerialServer
    *QModbusRtuSerialServerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrtuserialserverprivate.html#q_func

    Returns
    -------

    Optional[QModbusRtuSerialServer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QModbusRtuSerialServer *QModbusRtuSerialServerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN29QModbusRtuSerialServerPrivate6q_funcEv',
    )
    from . import QModbusRtuSerialServer
    return QModbusRtuSerialServer._cuteAt(address)

  def setupSerialPort(self) -> None:
    """
    Calls Qt's 'void QModbusRtuSerialServerPrivate::setupSerialPort()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrtuserialserverprivate.html#setupSerialPort
    """
    #  void QModbusRtuSerialServerPrivate::setupSerialPort()
    self.uglySide.call(
        'ritual_ZN29QModbusRtuSerialServerPrivate15setupSerialPortEv',
    )

  def setupEnvironment(self) -> None:
    """
    Calls Qt's 'void QModbusRtuSerialServerPrivate::setupEnvironment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusrtuserialserverprivate.html
    """
    #  void QModbusRtuSerialServerPrivate::setupEnvironment()
    self.uglySide.call(
        'ritual_ZN29QModbusRtuSerialServerPrivate16setupEnvironmentEv',
    )
