"""
TestEndsAsked asks the ends of a Modbus and what a program may write for a
CAN bus what Qt asks of them, on objects that pass for such as Qt made. By
hand: Charon opens no device and no port, and has no object of a class that
leaves something open. What goes over the wire is that of the Modbus
Application Protocol Specification V1.1b3.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QCoreApplication, QMap, QObject
from cutienator.QtCore import QString, QVariant

from tests.asked_through_qt import AskedThroughQt
from tests.called_by_name import asQts, written
from tests.charon_test import CharonTest

if 'QtSerialBus' not in Rituals.getInstalledParts():
  raise SkipTest('QtSerialBus is not installed here')

from cutienator.QtNetwork import QTcpServer, QTcpSocket
from cutienator.QtSerialBus import QCanBusDevice, QCanBusDeviceInfo
from cutienator.QtSerialBus import QCanBusFactory, QModbusClient
from cutienator.QtSerialBus import QModbusDataUnit, QModbusDevice
from cutienator.QtSerialBus import QModbusPdu, QModbusRequest
from cutienator.QtSerialBus import QModbusResponse, QModbusRtuSerialServer
from cutienator.QtSerialBus import QModbusServer, QModbusTcpClient
from cutienator.QtSerialBus import QModbusTcpConnectionObserver
from cutienator.QtSerialBus import QModbusTcpServer

STATE, GIVEN = QModbusDevice.State, QModbusDevice.ConnectionParameter
TABLE, CODE = QModbusDataUnit.RegisterType, QModbusPdu.FunctionCode
WRONG, OPTION = QModbusPdu.ExceptionCode, QModbusServer.Option
HELD, COILS = TABLE.HoldingRegisters, TABLE.Coils
#  A function that no specification has.
OWN = QModbusPdu.FunctionCode(65)


def same(one: Any) -> Any:
  """Gives what is compared of a thing: a text by its words, the devices of
  a list by their names, and all else as it is."""
  if isinstance(one, QString):
    return str(one)
  if isinstance(one, QCanBusDeviceInfo):
    return one.name(), one.description()
  if type(one).__name__.startswith('QList') or isinstance(one, list):
    return [same(each) for each in one]
  return one


class TestEndsAsked(AskedThroughQt, CharonTest):
  """QModbusServer, QModbusClient, the ends over TCP, and QCanBusFactory."""

  @classmethod
  def setUpClass(cls) -> None:
    """Signals and sockets need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  @staticmethod
  def tables() -> QMap:
    """Gives ten registers, 100 to 109, and sixteen coils."""
    tables = QMap[QModbusDataUnit.RegisterType, QModbusDataUnit]()
    tables.insert(HELD, QModbusDataUnit(HELD, 0, [*range(100, 110)]))
    tables.insert(COILS, QModbusDataUnit(COILS, 0, [1, 0] * 8))
    return tables

  def server(self, kind: type = QModbusTcpServer) -> Any:
    """Gives a server that has the tables."""
    one = kind()
    self.takeForQts(one)
    self.assertTrue(QModbusServer.setMap(one, self.tables()))
    return one

  def ask(self, one: Any, base: type, code: Any, data: str) -> Any:
    """Hands a server a request, and gives whether it says no, and why, or
    what it answers."""
    given = base.processRequest(
        one, QModbusRequest(code, QByteArray(bytes.fromhex(data))))
    self.assertEqual(given.functionCode(), code)
    if given.isException():
      return given.exceptionCode()
    return bytes(given.data()).hex()

  def test_registers(self) -> None:
    """The tables are set, read and written by the name of the class all
    servers are built on."""
    one, told = self.server(), []
    one.dataWritten.connect(lambda *args: told.append(args))
    unit = QModbusDataUnit(HELD, 3, 2)
    self.assertTrue(QModbusServer.readData(one, unit))
    self.assertEqual([*unit.values()], [103, 104])
    self.assertFalse(QModbusServer.readData(
        one, QModbusDataUnit(HELD, 9, 2)))
    self.assertFalse(QModbusServer.readData(
        one, QModbusDataUnit(TABLE.InputRegisters, 0, 1)))
    self.assertTrue(QModbusServer.writeData(
        one, QModbusDataUnit(HELD, 4, [7, 8])))
    self.assertFalse(QModbusServer.writeData(
        one, QModbusDataUnit(HELD, 9, [7, 8])))
    self.assertEqual(told, [(HELD, 4, 2)])
    self.assertTrue(QModbusServer.readData(one, unit))
    self.assertEqual([*unit.values()], [103, 7])
    self.assertTrue(QModbusServer.setMap(
        one, QMap[QModbusDataUnit.RegisterType, QModbusDataUnit]()))
    self.assertFalse(QModbusServer.readData(one, unit))
    self.assertIs(QModbusServer.processesBroadcast(one), False)

  def test_options(self) -> None:
    """What a server says of itself, each apart from the others."""
    one = self.server()
    ask, put = QModbusServer.value, QModbusServer.setValue
    self.assertEqual(bytes(
        ask(one, OPTION.AdditionalData).toByteArray()), b'Qt Modbus Server')
    self.assertTrue(put(one, OPTION.DiagnosticRegister, QVariant(0x0101)))
    self.assertTrue(put(one, OPTION.DeviceBusy, QVariant(0xFFFF)))
    self.assertFalse(put(one, OPTION.DeviceBusy, QVariant(0x1234)))
    self.assertTrue(put(one, OPTION.UserOption, QVariant('needle')))
    self.assertEqual(
        ask(one, OPTION.DiagnosticRegister).toInt()[0], 0x0101)
    self.assertEqual(ask(one, OPTION.DeviceBusy).toInt()[0], 0xFFFF)
    self.assertEqual(ask(one, OPTION.UserOption).value(), 'needle')
    self.assertFalse(ask(one, OPTION.UserOption.value + 1).isValid())

  def test_requests(self) -> None:
    """A request is answered as the specification has it. Some only a
    serial line has: a server over TCP says no to them."""
    tcp, line = self.server(), self.server(QModbusRtuSerialServer)
    for one, bases in ((tcp, (QModbusTcpServer, QModbusServer)),
                       (line, (QModbusRtuSerialServer, QModbusServer))):
      for base in bases:
        with self.subTest(one=type(one).__name__, base=base.__name__):
          self.assertEqual(
              self.ask(one, base, CODE.ReadHoldingRegisters, '00010002'),
              '0400650066')
          self.assertEqual(
              self.ask(one, base, CODE.ReadCoils, '00000008'), '0155')
          self.assertEqual(
              self.ask(one, base, CODE.ReadCoils, '00100001'),
              WRONG.IllegalDataAddress)
          self.assertEqual(
              self.ask(one, base, OWN, ''), WRONG.IllegalFunction)
          self.assertEqual(
              self.ask(one, base, CODE.ReportServerId, ''),
              WRONG.IllegalFunction if one is tcp else
              '%02x0aff%s' % (18, b'Qt Modbus Server'.hex()))
          #  CANopen has none of the two. On the line that is said before
          #  the length of it is looked at.
          for data, why in (('0d', WRONG.IllegalFunction if one is line
                             else WRONG.IllegalDataValue),
                            ('0d00', WRONG.IllegalFunction)):
            self.assertEqual(
                self.ask(one, base, CODE.EncapsulatedInterfaceTransport,
                         data), why)

  def test_private_requests(self) -> None:
    """What no specification knows Qt answers with a no of its own."""
    one = self.server()
    for code in (OWN, CODE.ReadCoils):
      given = QModbusServer.processPrivateRequest(
          one, QModbusRequest(code, QByteArray(b'hay')))
      self.assertTrue(given.isException())
      self.assertEqual((given.functionCode(), given.exceptionCode()),
                       (code, WRONG.IllegalFunction))

  def test_answers(self) -> None:
    """A client makes registers of an answer, and nothing of one that no
    specification knows."""
    one, unit = QModbusTcpClient(), QModbusDataUnit()
    self.takeForQts(one)
    good = QModbusResponse(
        CODE.ReadHoldingRegisters, QByteArray(bytes.fromhex('0400650066')))
    self.assertTrue(QModbusClient.processResponse(one, good, unit))
    self.assertEqual(
        (unit.registerType(), [*unit.values()]), (HELD, [101, 102]))
    self.assertFalse(QModbusClient.processResponse(
        one, QModbusResponse(
            CODE.ReadHoldingRegisters, QByteArray(b'\x04\x00')), unit))
    self.assertFalse(QModbusClient.processResponse(
        one, QModbusResponse(OWN, QByteArray(b'hay')), unit))
    other = QModbusDataUnit()
    self.assertIs(
        QModbusClient.processPrivateResponse(one, good, other), False)
    self.assertEqual(other.registerType(), TABLE.Invalid)
    #  A program that knows of one says so, and what is in it.
    self.assertAsked(
        QModbusClient, ('processPrivateResponse', (good, unit), True),
        ('processPrivateResponse', (good, unit), False),
        look=lambda each: (
            (each.functionCode(), bytes(each.data()))
            if isinstance(each, QModbusPdu) else
            (each.registerType(), [*each.values()])
            if isinstance(each, QModbusDataUnit) else each))

  def test_over_tcp(self) -> None:
    """Both ends are opened and closed by hand."""
    one, client, states = self.server(), QModbusTcpClient(), []
    self.takeForQts(client)
    one.stateChanged.connect(states.append)
    one.setConnectionParameter(
        GIVEN.NetworkAddressParameter, QVariant('127.0.0.1'))
    one.setConnectionParameter(GIVEN.NetworkPortParameter, QVariant(0))
    self.addCleanup(one.disconnectDevice)
    self.assertTrue(one.open(), one.errorString())
    self.assertEqual(states, [STATE.ConnectedState])
    listening, = [each for each in one.children()
                  if isinstance(each, QTcpServer)]
    self.assertTrue(listening.isListening())
    #  It is open already, and says so.
    self.assertTrue(QModbusDevice.open(one))
    self.assertEqual(states, [STATE.ConnectedState])
    client.setConnectionParameter(
        GIVEN.NetworkAddressParameter, QVariant('127.0.0.1'))
    client.setConnectionParameter(
        GIVEN.NetworkPortParameter, QVariant(listening.serverPort()))
    self.addCleanup(client.disconnectDevice)
    self.assertTrue(client.open())
    self.until(lambda: client.state() == STATE.ConnectedState)
    client.close()
    self.until(lambda: client.state() == STATE.UnconnectedState)
    one.close()
    self.assertFalse(listening.isListening())
    self.assertEqual(
        states, [STATE.ConnectedState, STATE.UnconnectedState])

  def test_devices_of_a_program(self) -> None:
    """A device of a program has the parent it is given, and is asked to
    open and to close through Qt."""
    for base in (QModbusDevice, QCanBusDevice):
      self.assertAsked(base, ('open', (), True), ('open', (), False),
                       ('close', (), None))
    parent = QObject()
    one = written(QModbusDevice, open=True)(parent)
    self.assertIs(one.parent(), parent)
    self.assertEqual(one.state(), STATE.UnconnectedState)
    self.assertTrue(one.connectDevice())
    self.assertEqual(one.state(), STATE.ConnectingState)
    self.assertEqual(type(one).heard, [('open', ())])

  def test_factory_of_a_program(self) -> None:
    """Who makes the devices of a bus is handed the name and where to write
    what is wrong, and gives the very device of the program."""

    class Own(QCanBusFactory):
      """Has one device, and writes what is wrong with others."""

      def createDevice(self, name: str, wrong: Any) -> Any:
        """Gives it."""
        if name == 'hay0':
          return device
        if wrong is not None:
          wrong.append('no ' + name)
        return None

      def availableDevices(self, wrong: Any) -> Any:
        """Tells of it."""
        if wrong is not None:
          wrong.append('all there')
        return [QCanBusDevice.createDeviceInfo('mine', 'hay0', True, False)]

    device, wrong = written(QCanBusDevice)(), QString('')
    with asQts(Own()) as one:
      self.assertIs(
          QCanBusFactory.createDevice(one, 'hay0', wrong), device)
      self.assertEqual(str(wrong), '')
      self.assertIsNone(QCanBusFactory.createDevice(one, 'hay1', wrong))
      self.assertEqual(str(wrong), 'no hay1')
      self.assertIsNone(QCanBusFactory.createDevice(one, 'hay1', None))
      found = QCanBusFactory.availableDevices(one, wrong)
      self.assertEqual(str(wrong), 'no hay1all there')
      self.assertEqual(
          [(each.name(), each.plugin(), each.isVirtual())
           for each in found], [('hay0', 'mine', True)])
      self.assertEqual(
          len(QCanBusFactory.availableDevices(one, None)), 1)

  def test_who_may_come(self) -> None:
    """Who watches a server is handed the very socket, and says yes or
    no."""
    socket = QTcpSocket()
    self.assertAsked(
        QModbusTcpConnectionObserver,
        ('acceptNewConnection', (socket,), True),
        ('acceptNewConnection', (socket,), False),
        ('acceptNewConnection', (None,), False), look=same)
