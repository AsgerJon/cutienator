"""
QModbusServerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/6.12.0/QtSerialBus/private/qmodbusserver_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QModbusServerPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QMap
from . import QModbusDataUnit, QModbusDevicePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QModbusCommEvent, QModbusPdu, QModbusRequest, QModbusResponse
  from . import QModbusServer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModbusCommEvent = WAIT['QModbusCommEvent']
  QModbusPdu = WAIT['QModbusPdu']
  QModbusRequest = WAIT['QModbusRequest']


class QModbusServerPrivate(QModbusDevicePrivate):
  """
  The cute side of Qt's QModbusServerPrivate: a plain Python object standing
  in front of one C++ QModbusServerPrivate.

  It is built on the cute 'QModbusDevicePrivate', as Qt's
  QModbusServerPrivate is built on Qt's QModbusDevicePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QModbusServerPrivate that has a ritual and that
  Python can call so far, 24 names in all: 'q_func', 'setMap',
  'resetCommunicationCounters', 'incrementCounter',
  'processReadCoilsRequest', 'processReadDiscreteInputsRequest', 'readBits',
  'processReadHoldingRegistersRequest', 'processReadInputRegistersRequest',
  'readBytes', 'processWriteSingleCoilRequest',
  'processWriteSingleRegisterRequest', 'writeSingle',
  'processReadExceptionStatusRequest', 'processGetCommEventCounterRequest',
  'processGetCommEventLogRequest', 'processWriteMultipleCoilsRequest',
  'processWriteMultipleRegistersRequest', 'processReportServerIdRequest',
  'processMaskWriteRegisterRequest',
  'processReadWriteMultipleRegistersRequest', 'processReadFifoQueueRequest',
  'processEncapsulatedInterfaceTransportRequest', 'storeModbusCommEvent'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QModbusServerPrivate that Python can read are attributes, 3 in all:
  'm_serverAddress', 'm_serverOptions', 'm_modbusDataUnitMap'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QModbusServer *QModbusServerPrivate::q_func() const': takes
    in Python what 'QModbusServer *QModbusServerPrivate::q_func()' takes.

  What has no ritual
  ------------------

  2 of the 28 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QModbusServerPrivate.

  What to expect
  --------------

  - The C++ QModbusServerPrivate is created at the first use, not by
    'QModbusServerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QModbusServerPrivate.
  - Each name of Qt's QModbusServerPrivate that has no cute function yet,
    'processDiagnosticsRequest', 'processRequest', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QModbusServerPrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Counter(CuteNum):
    """
    The enum 'QModbusServerPrivate::Counter' of Qt, with the 9 names Qt gives
    in it.
    """

    CommEvent = Kee[int](1)
    BusMessage = Kee[int](11)
    BusCommunicationError = Kee[int](12)
    BusExceptionError = Kee[int](13)
    ServerMessage = Kee[int](14)
    ServerNoResponse = Kee[int](15)
    ServerNAK = Kee[int](16)
    ServerBusy = Kee[int](17)
    BusCharacterOverrun = Kee[int](18)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QModbusServerPrivate'

  #  A C++ QModbusServerPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QModbusServerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QModbusServerPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_serverAddress = Field()
  m_serverOptions = Field()
  m_modbusDataUnitMap = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_serverAddress.GET
  def _getM_serverAddress(self) -> int:
    """
    Reads Qt's data member 'int QModbusServerPrivate::m_serverAddress'.
    """
    #  reads the data member int QModbusServerPrivate::m_serverAddress
    return self.uglySide.call(
        'ritual_get_20QModbusServerPrivate15m_serverAddress',
    )

  @m_serverOptions.GET
  def _getM_serverOptions(self) -> QHash[int, QVariant]:
    """
    Reads Qt's data member 'QHash<int, QVariant>
    QModbusServerPrivate::m_serverOptions' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QModbusServerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<int, QVariant>
    #      QModbusServerPrivate::m_serverOptions
    address = self.uglySide.call(
        'ritual_get_20QModbusServerPrivate15m_serverOptions',
    )
    from ..QtCore import QVariant
    return QHash[int, QVariant]._cuteInside(address, self)

  @m_modbusDataUnitMap.GET
  def _getM_modbusDataUnitMap(
      self,
  ) -> QMap[QModbusDataUnit.RegisterType, QModbusDataUnit]:
    """
    Reads Qt's data member 'QModbusDataUnitMap
    QModbusServerPrivate::m_modbusDataUnitMap' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QModbusServerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QModbusDataUnitMap
    #      QModbusServerPrivate::m_modbusDataUnitMap
    address = self.uglySide.call(
        'ritual_get_20QModbusServerPrivate19m_modbusDataUnitMap',
    )
    return QMap[QModbusDataUnit.RegisterType, QModbusDataUnit]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_serverAddress.SET
  def _setM_serverAddress(self, value: int) -> None:
    """
    Writes Qt's data member 'int QModbusServerPrivate::m_serverAddress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_serverAddress', value, int)
    #  writes the data member int QModbusServerPrivate::m_serverAddress
    self.uglySide.call(
        'ritual_set_20QModbusServerPrivate15m_serverAddress', value,
    )

  @m_serverOptions.SET
  def _setM_serverOptions(self, value: QHash[int, QVariant]) -> None:
    """
    Writes Qt's data member 'QHash<int, QVariant>
    QModbusServerPrivate::m_serverOptions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QHash[int, QVariant](value)
    if not isinstance(value, QHash[int, QVariant]):
      raise TypeException('m_serverOptions', value, QHash[int, QVariant])
    #  writes the data member QHash<int, QVariant>
    #      QModbusServerPrivate::m_serverOptions
    self.uglySide.call(
        'ritual_set_20QModbusServerPrivate15m_serverOptions',
        self._valueOf(value),
    )

  @m_modbusDataUnitMap.SET
  def _setM_modbusDataUnitMap(
      self,
      value: QMap[QModbusDataUnit.RegisterType, QModbusDataUnit],
  ) -> None:
    """
    Writes Qt's data member 'QModbusDataUnitMap
    QModbusServerPrivate::m_modbusDataUnitMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QMap[QModbusDataUnit.RegisterType, QModbusDataUnit](value)
    if not isinstance(value, QMap[QModbusDataUnit.RegisterType, QModbusDataUnit]):
      raise TypeException(
          'm_modbusDataUnitMap', value, QMap[QModbusDataUnit.RegisterType, QModbusDataUnit])
    #  writes the data member QModbusDataUnitMap
    #      QModbusServerPrivate::m_modbusDataUnitMap
    self.uglySide.call(
        'ritual_set_20QModbusServerPrivate19m_modbusDataUnitMap',
        self._valueOf(value),
    )

  @overload(QMap[QModbusDataUnit.RegisterType, QModbusDataUnit])
  def setMap(
      self,
      map: QMap[QModbusDataUnit.RegisterType, QModbusDataUnit],
  ) -> bool:
    """
    Calls Qt's 'bool QModbusServerPrivate::setMap(const QModbusDataUnitMap
    &map)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusserverprivate.html#setMap

    Parameters
    ----------

    map : QMap[QModbusDataUnit.RegisterType, QModbusDataUnit]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  bool QModbusServerPrivate::setMap(const QModbusDataUnitMap &map)
    return self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate6setMapERK4QMapIN15QModbusDataUnit1'
        '2RegisterTypeES1_E',
        self._valueOf(map),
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
    'QModbusServerPrivate::QModbusServerPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html#QModbusServerPrivate
    """
    #  QModbusServerPrivate::QModbusServerPrivate()
    self._noteCreation(QModbusServerPrivate, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN20QModbusServerPrivateC1Ev',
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

  def q_func(self) -> Optional[QModbusServer]:
    """
    Calls Qt's 'QModbusServer *QModbusServerPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusserverprivate.html#q_func

    Returns
    -------

    Optional[QModbusServer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QModbusServer *QModbusServerPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QModbusServerPrivate6q_funcEv')
    from . import QModbusServer
    return QModbusServer._cuteAt(address)

  def resetCommunicationCounters(self) -> None:
    """
    Calls Qt's 'void QModbusServerPrivate::resetCommunicationCounters()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html
    """
    #  void QModbusServerPrivate::resetCommunicationCounters()
    self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate26resetCommunicationCountersEv',
    )

  @overload(Counter)
  def incrementCounter(self, counter: Counter) -> None:
    """
    Calls Qt's 'void
    QModbusServerPrivate::incrementCounter(QModbusServerPrivate::Counter
    counter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html#incrementCounter

    Parameters
    ----------

    counter : Counter
      Passed on as its number.
    """
    #  void QModbusServerPrivate::incrementCounter(QModbusServerPrivate::
    #      Counter counter)
    self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate16incrementCounterENS_7CounterE',
        counter.value,
    )

  @overload(QModbusRequest)
  def processReadCoilsRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processReadCoilsRequest(const QModbusRequest
    &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html#processReadCoilsRequest

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse QModbusServerPrivate::processReadCoilsRequest(const
    #      QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate23processReadCoilsRequestERK14QModb'
        'usRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processReadDiscreteInputsRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processReadDiscreteInputsRequest(const
    QModbusRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse
    #      QModbusServerPrivate::processReadDiscreteInputsRequest(const
    #      QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate32processReadDiscreteInputsRequestE'
        'RK14QModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusPdu, QModbusDataUnit.RegisterType)
  def readBits(
      self,
      request: QModbusPdu,
      unitType: QModbusDataUnit.RegisterType,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse QModbusServerPrivate::readBits(const
    QModbusPdu &request, QModbusDataUnit::RegisterType unitType)'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusserverprivate.html#readBits

    Parameters
    ----------

    request : QModbusPdu
      Passed on as a value: Qt reads the C++ QModbusPdu, which stays Python's
      own.

    unitType : QModbusDataUnit.RegisterType
      Passed on as its number.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse QModbusServerPrivate::readBits(const QModbusPdu
    #      &request, QModbusDataUnit::RegisterType unitType)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate8readBitsERK10QModbusPduN15QModbusD'
        'ataUnit12RegisterTypeE',
        self._valueOf(request), unitType.value,
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processReadHoldingRegistersRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processReadHoldingRegistersRequest(const
    QModbusRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse
    #      QModbusServerPrivate::processReadHoldingRegistersRequest(const
    #      QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate34processReadHoldingRegistersReques'
        'tERK14QModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processReadInputRegistersRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processReadInputRegistersRequest(const
    QModbusRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse
    #      QModbusServerPrivate::processReadInputRegistersRequest(const
    #      QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate32processReadInputRegistersRequestE'
        'RK14QModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusPdu, QModbusDataUnit.RegisterType)
  def readBytes(
      self,
      request: QModbusPdu,
      unitType: QModbusDataUnit.RegisterType,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse QModbusServerPrivate::readBytes(const
    QModbusPdu &request, QModbusDataUnit::RegisterType unitType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html#readBytes

    Parameters
    ----------

    request : QModbusPdu
      Passed on as a value: Qt reads the C++ QModbusPdu, which stays Python's
      own.

    unitType : QModbusDataUnit.RegisterType
      Passed on as its number.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse QModbusServerPrivate::readBytes(const QModbusPdu
    #      &request, QModbusDataUnit::RegisterType unitType)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate9readBytesERK10QModbusPduN15QModbus'
        'DataUnit12RegisterTypeE',
        self._valueOf(request), unitType.value,
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processWriteSingleCoilRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processWriteSingleCoilRequest(const QModbusRequest
    &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse
    #      QModbusServerPrivate::processWriteSingleCoilRequest(const
    #      QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate29processWriteSingleCoilRequestERK1'
        '4QModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processWriteSingleRegisterRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processWriteSingleRegisterRequest(const
    QModbusRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse
    #      QModbusServerPrivate::processWriteSingleRegisterRequest(const
    #      QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate33processWriteSingleRegisterRequest'
        'ERK14QModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusPdu, QModbusDataUnit.RegisterType)
  def writeSingle(
      self,
      request: QModbusPdu,
      unitType: QModbusDataUnit.RegisterType,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse QModbusServerPrivate::writeSingle(const
    QModbusPdu &request, QModbusDataUnit::RegisterType unitType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html#writeSingle

    Parameters
    ----------

    request : QModbusPdu
      Passed on as a value: Qt reads the C++ QModbusPdu, which stays Python's
      own.

    unitType : QModbusDataUnit.RegisterType
      Passed on as its number.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse QModbusServerPrivate::writeSingle(const QModbusPdu
    #      &request, QModbusDataUnit::RegisterType unitType)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate11writeSingleERK10QModbusPduN15QMod'
        'busDataUnit12RegisterTypeE',
        self._valueOf(request), unitType.value,
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processReadExceptionStatusRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processReadExceptionStatusRequest(const
    QModbusRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse
    #      QModbusServerPrivate::processReadExceptionStatusRequest(const
    #      QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate33processReadExceptionStatusRequest'
        'ERK14QModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processGetCommEventCounterRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processGetCommEventCounterRequest(const
    QModbusRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse
    #      QModbusServerPrivate::processGetCommEventCounterRequest(const
    #      QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate33processGetCommEventCounterRequest'
        'ERK14QModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processGetCommEventLogRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processGetCommEventLogRequest(const QModbusRequest
    &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse
    #      QModbusServerPrivate::processGetCommEventLogRequest(const
    #      QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate29processGetCommEventLogRequestERK1'
        '4QModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processWriteMultipleCoilsRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processWriteMultipleCoilsRequest(const
    QModbusRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse
    #      QModbusServerPrivate::processWriteMultipleCoilsRequest(const
    #      QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate32processWriteMultipleCoilsRequestE'
        'RK14QModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processWriteMultipleRegistersRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processWriteMultipleRegistersRequest(const
    QModbusRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse
    #      QModbusServerPrivate::processWriteMultipleRegistersRequest(const
    #      QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate36processWriteMultipleRegistersRequ'
        'estERK14QModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processReportServerIdRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processReportServerIdRequest(const QModbusRequest
    &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse
    #      QModbusServerPrivate::processReportServerIdRequest(const
    #      QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate28processReportServerIdRequestERK14'
        'QModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processMaskWriteRegisterRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processMaskWriteRegisterRequest(const
    QModbusRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse
    #      QModbusServerPrivate::processMaskWriteRegisterRequest(const
    #      QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate31processMaskWriteRegisterRequestER'
        'K14QModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processReadWriteMultipleRegistersRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processReadWriteMultipleRegistersRequest(const
    QModbusRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse
    #      QModbusServerPrivate::processReadWriteMultipleRegistersRequest(
    #      const QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate40processReadWriteMultipleRegisters'
        'RequestERK14QModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processReadFifoQueueRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processReadFifoQueueRequest(const QModbusRequest
    &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse
    #      QModbusServerPrivate::processReadFifoQueueRequest(const
    #      QModbusRequest &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate27processReadFifoQueueRequestERK14Q'
        'ModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusRequest)
  def processEncapsulatedInterfaceTransportRequest(
      self,
      request: QModbusRequest,
  ) -> QModbusResponse:
    """
    Calls Qt's 'QModbusResponse
    QModbusServerPrivate::processEncapsulatedInterfaceTransportRequest(const
    QModbusRequest &request)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html

    Parameters
    ----------

    request : QModbusRequest
      Passed on as a value: Qt reads the C++ QModbusRequest, which stays
      Python's own.

    Returns
    -------

    QModbusResponse
      A new cute QModbusResponse around the copy Qt gave back. Python owns
      it.
    """
    #  QModbusResponse QModbusServerPrivate::
    #      processEncapsulatedInterfaceTransportRequest(const QModbusRequest
    #      &request)
    address = self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate44processEncapsulatedInterfaceTrans'
        'portRequestERK14QModbusRequest',
        self._valueOf(request),
    )
    from . import QModbusResponse
    return QModbusResponse._cuteOwning(address)

  @overload(QModbusCommEvent)
  def storeModbusCommEvent(self, eventByte: QModbusCommEvent) -> None:
    """
    Calls Qt's 'void QModbusServerPrivate::storeModbusCommEvent(const
    QModbusCommEvent &eventByte)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusserverprivate.html#storeModbusCommEvent

    Parameters
    ----------

    eventByte : QModbusCommEvent
      Passed on as a value: Qt reads the C++ QModbusCommEvent, which stays
      Python's own.
    """
    #  void QModbusServerPrivate::storeModbusCommEvent(const QModbusCommEvent
    #      &eventByte)
    self.uglySide.call(
        'ritual_ZN20QModbusServerPrivate20storeModbusCommEventERK16QModbusC'
        'ommEvent',
        self._valueOf(eventByte),
    )

  @staticmethod
  def processDiagnosticsRequest(*__, **_) -> Never:
    """
    Qt's 'QModbusResponse
    QModbusServerPrivate::processDiagnosticsRequest(const QModbusRequest
    &request)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'QT_MODBUS'.
    """
    raise NotImplementedError(
        "'QModbusServerPrivate.processDiagnosticsRequest' has no cute "
        "function yet. Qt's 'QModbusResponse "
        "QModbusServerPrivate::processDiagnosticsRequest(const "
        "QModbusRequest &request)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'QT_MODBUS'.")

  @staticmethod
  def processRequest(*__, **_) -> Never:
    """
    Qt's 'QModbusResponse QModbusServerPrivate::processRequest(const
    QModbusPdu &request)': leans on
    'QModbusServerPrivate::processDiagnosticsRequest(QModbusRequest const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QModbusServerPrivate.processRequest' has no cute function yet. "
        "Qt's 'QModbusResponse QModbusServerPrivate::processRequest(const "
        "QModbusPdu &request)': leans on "
        "'QModbusServerPrivate::processDiagnosticsRequest(QModbusRequest "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
