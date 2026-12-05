"""
QIpPacketHeader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkdatagram_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QIpPacketHeader to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QHostAddress
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHostAddress = WAIT['QHostAddress']


class QIpPacketHeader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIpPacketHeader: a plain Python object standing in
  front of one C++ QIpPacketHeader.

  C++ hands a QIpPacketHeader around as a copy, so every C++ QIpPacketHeader
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QIpPacketHeader that has a ritual and that Python
  can call so far, 1 name in all: 'clear'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QIpPacketHeader that Python
  can read are attributes, 8 in all: 'senderAddress', 'destinationAddress',
  'ifindex', 'hopLimit', 'streamNumber', 'senderPort', 'destinationPort',
  'endOfRecord'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIpPacketHeader::~QIpPacketHeader()': the destructor: Python
    removes its C++ QIpPacketHeader by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QIpPacketHeader is created at the first use, not by
    'QIpPacketHeader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QIpPacketHeader back gives a copy the ritual made for
    Python, in a new cute QIpPacketHeader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIpPacketHeader'

  #  What C++ makes a QIpPacketHeader of, unasked, where a QIpPacketHeader is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QIpPacketHeader is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QHostAddress',)

  #  Qt's '~QIpPacketHeader()'. Naming it makes this a value class: Python
  #  owns every C++ QIpPacketHeader behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QIpPacketHeaderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIpPacketHeader, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  senderAddress = Field()
  destinationAddress = Field()
  ifindex = Field()
  hopLimit = Field()
  streamNumber = Field()
  senderPort = Field()
  destinationPort = Field()
  endOfRecord = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @senderAddress.GET
  def _getSenderAddress(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress QIpPacketHeader::senderAddress' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QIpPacketHeader. It keeps this object alive while
    it is held.
    """
    #  reads the data member QHostAddress QIpPacketHeader::senderAddress
    address = self.uglySide.call(
        'ritual_get_15QIpPacketHeader13senderAddress',
    )
    from . import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @destinationAddress.GET
  def _getDestinationAddress(self) -> QHostAddress:
    """
    Reads Qt's data member 'QHostAddress QIpPacketHeader::destinationAddress'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QIpPacketHeader. It keeps this object alive while
    it is held.
    """
    #  reads the data member QHostAddress QIpPacketHeader::destinationAddress
    address = self.uglySide.call(
        'ritual_get_15QIpPacketHeader18destinationAddress',
    )
    from . import QHostAddress
    return QHostAddress._cuteInside(address, self)

  @ifindex.GET
  def _getIfindex(self) -> int:
    """
    Reads Qt's data member 'uint QIpPacketHeader::ifindex'.
    """
    #  reads the data member uint QIpPacketHeader::ifindex
    return self.uglySide.call('ritual_get_15QIpPacketHeader7ifindex')

  @hopLimit.GET
  def _getHopLimit(self) -> int:
    """
    Reads Qt's data member 'int QIpPacketHeader::hopLimit'.
    """
    #  reads the data member int QIpPacketHeader::hopLimit
    return self.uglySide.call('ritual_get_15QIpPacketHeader8hopLimit')

  @streamNumber.GET
  def _getStreamNumber(self) -> int:
    """
    Reads Qt's data member 'int QIpPacketHeader::streamNumber'.
    """
    #  reads the data member int QIpPacketHeader::streamNumber
    return self.uglySide.call('ritual_get_15QIpPacketHeader12streamNumber')

  @senderPort.GET
  def _getSenderPort(self) -> int:
    """
    Reads Qt's data member 'quint16 QIpPacketHeader::senderPort'.
    """
    #  reads the data member quint16 QIpPacketHeader::senderPort
    return self.uglySide.call('ritual_get_15QIpPacketHeader10senderPort')

  @destinationPort.GET
  def _getDestinationPort(self) -> int:
    """
    Reads Qt's data member 'quint16 QIpPacketHeader::destinationPort'.
    """
    #  reads the data member quint16 QIpPacketHeader::destinationPort
    return self.uglySide.call(
        'ritual_get_15QIpPacketHeader15destinationPort',
    )

  @endOfRecord.GET
  def _getEndOfRecord(self) -> bool:
    """
    Reads Qt's data member 'bool QIpPacketHeader::endOfRecord'.
    """
    #  reads the data member bool QIpPacketHeader::endOfRecord
    return self.uglySide.call('ritual_get_15QIpPacketHeader11endOfRecord')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @senderAddress.SET
  def _setSenderAddress(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress QIpPacketHeader::senderAddress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('senderAddress', value, QHostAddress)
    #  writes the data member QHostAddress QIpPacketHeader::senderAddress
    self.uglySide.call(
        'ritual_set_15QIpPacketHeader13senderAddress', self._valueOf(value),
    )

  @destinationAddress.SET
  def _setDestinationAddress(self, value: QHostAddress) -> None:
    """
    Writes Qt's data member 'QHostAddress
    QIpPacketHeader::destinationAddress'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QHostAddress
    if not isinstance(value, QHostAddress):
      raise TypeException('destinationAddress', value, QHostAddress)
    #  writes the data member QHostAddress
    #      QIpPacketHeader::destinationAddress
    self.uglySide.call(
        'ritual_set_15QIpPacketHeader18destinationAddress',
        self._valueOf(value),
    )

  @ifindex.SET
  def _setIfindex(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QIpPacketHeader::ifindex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ifindex', value, int)
    #  writes the data member uint QIpPacketHeader::ifindex
    self.uglySide.call('ritual_set_15QIpPacketHeader7ifindex', value)

  @hopLimit.SET
  def _setHopLimit(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIpPacketHeader::hopLimit'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hopLimit', value, int)
    #  writes the data member int QIpPacketHeader::hopLimit
    self.uglySide.call('ritual_set_15QIpPacketHeader8hopLimit', value)

  @streamNumber.SET
  def _setStreamNumber(self, value: int) -> None:
    """
    Writes Qt's data member 'int QIpPacketHeader::streamNumber'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('streamNumber', value, int)
    #  writes the data member int QIpPacketHeader::streamNumber
    self.uglySide.call('ritual_set_15QIpPacketHeader12streamNumber', value)

  @senderPort.SET
  def _setSenderPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QIpPacketHeader::senderPort'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('senderPort', value, int)
    #  writes the data member quint16 QIpPacketHeader::senderPort
    self.uglySide.call('ritual_set_15QIpPacketHeader10senderPort', value)

  @destinationPort.SET
  def _setDestinationPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QIpPacketHeader::destinationPort'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('destinationPort', value, int)
    #  writes the data member quint16 QIpPacketHeader::destinationPort
    self.uglySide.call(
        'ritual_set_15QIpPacketHeader15destinationPort', value,
    )

  @endOfRecord.SET
  def _setEndOfRecord(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QIpPacketHeader::endOfRecord'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('endOfRecord', value, bool)
    #  writes the data member bool QIpPacketHeader::endOfRecord
    self.uglySide.call('ritual_set_15QIpPacketHeader11endOfRecord', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QIpPacketHeader:
    """
    Gives a new QIpPacketHeader made by Qt's copy constructor: a C++
    QIpPacketHeader of its own, which Python owns, holding what this one
    holds.
    """
    return QIpPacketHeader(self)

  def __deepcopy__(self, memo: dict) -> QIpPacketHeader:
    """As '__copy__': C++ copies a QIpPacketHeader whole."""
    return QIpPacketHeader(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(QHostAddress)
  @overload(QHostAddress, int)
  def __init__(
      self,
      dstAddr: Optional[QHostAddress] = None,
      port: int = 0,
  ) -> None:
    """
    Notes what was given, for Qt's 'QIpPacketHeader::QIpPacketHeader(const
    QHostAddress &dstAddr, quint16 port)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qippacketheader.html#QIpPacketHeader

    Parameters
    ----------

    dstAddr : Optional[QHostAddress]
      Passed on as a value: Qt reads the C++ QHostAddress, which stays
      Python's own. May be left out, as in Qt: a new 'QHostAddress()' is then
      passed on.

    port : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QIpPacketHeader::QIpPacketHeader(const QHostAddress &dstAddr, quint16
    #      port)
    if dstAddr is None:
      from . import QHostAddress
      dstAddr = QHostAddress()
    self._noteCreation(QIpPacketHeader, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN15QIpPacketHeaderC1ERK12QHostAddresst',
        self._valueOf(dstAddr), port,
    ))

  @overload(THIS)
  def __init__(self, other: QIpPacketHeader) -> None:
    """
    Notes what was given, for Qt's 'QIpPacketHeader::QIpPacketHeader(const
    QIpPacketHeader &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qippacketheader.html#QIpPacketHeader

    Parameters
    ----------

    other : QIpPacketHeader
      Passed on as a value: Qt reads the C++ QIpPacketHeader, which stays
      Python's own.
    """
    #  QIpPacketHeader::QIpPacketHeader(const QIpPacketHeader &other)
    self._noteCreation(QIpPacketHeader, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN15QIpPacketHeaderC1ERKS_',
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

  def clear(self) -> None:
    """
    Calls Qt's 'void QIpPacketHeader::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qippacketheader.html#clear
    """
    #  void QIpPacketHeader::clear()
    self.uglySide.call('ritual_ZN15QIpPacketHeader5clearEv')
