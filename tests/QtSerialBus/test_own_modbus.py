"""
TestOwnModbus has a program write both ends of a Modbus: a server that keeps
the registers and a client that reads the answers, first by hand and then
over a socket of this machine. By hand: Charon makes no class of a program.
What goes over the wire is that of the Modbus Application Protocol
Specification V1.1b3, mostly its own examples.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from ctypes import CFUNCTYPE, c_int, c_void_p, cast
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QCoreApplication, QMap, QVariant

from tests.kept_test import KeptTest

if 'QtSerialBus' not in Rituals.getInstalledParts():
  raise SkipTest('QtSerialBus is not installed here')

from cutienator.QtNetwork import QTcpServer, QTcpSocket  # noqa: E402
from cutienator.QtSerialBus import QModbusClient  # noqa: E402
from cutienator.QtSerialBus import QModbusDataUnit  # noqa: E402
from cutienator.QtSerialBus import QModbusDevice, QModbusPdu  # noqa: E402
from cutienator.QtSerialBus import QModbusRequest  # noqa: E402
from cutienator.QtSerialBus import QModbusResponse  # noqa: E402
from cutienator.QtSerialBus import QModbusServer  # noqa: E402
from cutienator.QtSerialBus import QModbusTcpClient  # noqa: E402
from cutienator.QtSerialBus import QModbusTcpServer  # noqa: E402
from cutienator.QtSerialBus import QModbusTcpConnectionObserver  # noqa: E402

STATE, ERROR = QModbusDevice.State, QModbusDevice.Error
TABLE, CODE = QModbusDataUnit.RegisterType, QModbusPdu.FunctionCode
WRONG, OPTION = QModbusPdu.ExceptionCode, QModbusServer.Option
GIVEN = QModbusDevice.ConnectionParameter
#  A function that no specification has.
OWN = QModbusPdu.FunctionCode(65)


class Noting:
  """Notes what Qt asks of it."""

  def note(self, *words: Any) -> None:
    """Keeps it."""
    self.__dict__.setdefault('notes', []).append(words)


class Server(QModbusServer, Noting):
  """A server on no line at all: it notes what Qt asks, and hands it on."""

  def __init__(self) -> None:
    """It can be opened."""
    super().__init__()
    self.canOpen = True

  def open(self) -> bool:
    """Opens, or says why not."""
    if not self.canOpen:
      self.setError('no line', ERROR.ConfigurationError)
      return False
    self.setState(STATE.ConnectedState)
    return True

  def close(self) -> None:
    """Closes."""
    self.setState(STATE.UnconnectedState)

  def setMap(self, map: Any) -> bool:
    """Notes how many tables."""
    self.note('setMap', len([*map.keys()]))
    return super().setMap(map)

  def readData(self, unit: Any) -> bool:
    """Notes from where."""
    self.note('readData', unit.startAddress(), unit.valueCount())
    return super().readData(unit)

  def writeData(self, unit: Any) -> bool:
    """Notes where to."""
    self.note('writeData', unit.startAddress(), [*unit.values()])
    return super().writeData(unit)

  def value(self, option: int) -> QVariant:
    """Notes which."""
    self.note('value', int(option))
    return super().value(option)

  def setValue(self, option: int, value: QVariant) -> bool:
    """Notes which."""
    self.note('setValue', int(option))
    return super().setValue(option, value)

  def processesBroadcast(self) -> bool:
    """Notes it."""
    self.note('processesBroadcast')
    return super().processesBroadcast()

  def processRequest(self, request: Any) -> Any:
    """Notes which."""
    self.note('processRequest', request.functionCode())
    return super().processRequest(request)

  def processPrivateRequest(self, request: Any) -> Any:
    """Answers one of its own, and hands on the others."""
    self.note('processPrivateRequest', request.functionCode())
    if request.functionCode() == OWN and request.dataSize():
      return QModbusResponse(OWN, QByteArray(b'needle'))
    return super().processPrivateRequest(request)


class Client(QModbusClient, Noting):
  """A client on no line at all."""

  def open(self) -> bool:
    """Opens."""
    self.setState(STATE.ConnectedState)
    return True

  def close(self) -> None:
    """Closes."""
    self.setState(STATE.UnconnectedState)

  def processResponse(self, answer: Any, unit: Any) -> bool:
    """Notes it, and hands it on."""
    self.note('processResponse', answer.functionCode())
    return super().processResponse(answer, unit)

  def processPrivateResponse(self, answer: Any, unit: Any) -> bool:
    """Reads one of its own, and hands on the others."""
    self.note('processPrivateResponse', bytes(answer.data()))
    if bytes(answer.data()) == b'needle':
      unit.setValues([7])
      return True
    return super().processPrivateResponse(answer, unit)


class TestOwnModbus(KeptTest):
  """QModbusServer, QModbusClient, QModbusDevice and those over TCP."""

  @classmethod
  def setUpClass(cls) -> None:
    """Signals need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  @staticmethod
  def tables() -> QMap:
    """Gives registers as the examples of the specification have them."""
    tables = QMap[QModbusDataUnit.RegisterType, QModbusDataUnit]()
    #  The answer to 'read coils 20 to 38' is CD 6B 05.
    coils = [int(bit) for byte in (0xCD, 0x6B, 0x05)
             for bit in format(byte, '08b')[::-1]]
    tables.insert(TABLE.Coils, QModbusDataUnit(
        TABLE.Coils, 0, [0] * 19 + coils + [0] * 200))
    held = [0] * 107 + [0x022B, 0x0000, 0x0064] + [0] * 10
    held[4] = 0x0012
    tables.insert(TABLE.HoldingRegisters, QModbusDataUnit(
        TABLE.HoldingRegisters, 0, held))
    tables.insert(TABLE.InputRegisters, QModbusDataUnit(
        TABLE.InputRegisters, 8, [0x000A]))
    return tables

  def test_connected(self) -> None:
    """It is opened and closed, or says why not."""
    for kind in (Server, Client):
      with self.subTest(kind=kind.__name__):
        one, states = kind(), []
        one.stateChanged.connect(states.append)
        self.assertEqual(one.state(), STATE.UnconnectedState)
        self.assertIsNone(one.device())
        self.assertTrue(one.connectDevice())
        self.assertEqual(one.state(), STATE.ConnectedState)
        self.assertFalse(one.connectDevice())
        one.disconnectDevice()
        one.disconnectDevice()
        self.assertEqual(states, [
            STATE.ConnectingState, STATE.ConnectedState, STATE.ClosingState,
            STATE.UnconnectedState])
    one, errors = Server(), []
    one.errorOccurred.connect(errors.append)
    one.canOpen = False
    self.assertEqual((one.error(), one.errorString()), (ERROR.NoError, ''))
    self.assertFalse(one.connectDevice())
    self.assertEqual(one.state(), STATE.UnconnectedState)
    self.assertEqual(errors, [ERROR.ConfigurationError])
    self.assertEqual((one.error(), one.errorString()),
                     (ERROR.ConfigurationError, 'no line'))

  def test_parameters(self) -> None:
    """What it is told of the line, each apart from the others."""
    one = Client()
    self.assertEqual(
        one.connectionParameter(GIVEN.NetworkPortParameter).value(), 502)
    given = {
        GIVEN.NetworkPortParameter: 1502,
        GIVEN.NetworkAddressParameter: '127.0.0.1',
        GIVEN.SerialPortNameParameter: 'hay',
        GIVEN.SerialDataBitsParameter: 7,
        GIVEN.SerialBaudRateParameter: 9600}
    for which, value in given.items():
      one.setConnectionParameter(which, QVariant(value))
    for which, value in given.items():
      with self.subTest(which=which.name):
        found = one.connectionParameter(which)
        if isinstance(value, str):
          self.assertEqual(found.toString(), value)
        else:
          self.assertEqual(found.toInt()[0], value)

  def test_kept_by_the_client(self) -> None:
    """How long it waits and how often it asks: less than 10 ms, and less
    than no time at all, is not taken."""
    one = Client()
    self.assertEqual((one.timeout(), one.numberOfRetries()), (1000, 3))
    self.assertKept(one, 'timeout', 250, 10)
    one.setTimeout(9)
    self.assertEqual(one.timeout(), 10)
    one.setNumberOfRetries(0)
    self.assertEqual(one.numberOfRetries(), 0)
    one.setNumberOfRetries(-1)
    self.assertEqual(one.numberOfRetries(), 0)

  def test_registers(self) -> None:
    """The registers are read and written, through what the program wrote."""
    one, written = Server(), []
    one.dataWritten.connect(lambda *args: written.append(args))
    held = TABLE.HoldingRegisters
    self.assertEqual(one.data(held, 107), (False, 0))
    self.assertTrue(one.setMap(self.tables()))
    self.assertEqual(one.data(held, 107), (True, 0x022B))
    self.assertEqual(one.data(TABLE.InputRegisters, 8), (True, 10))
    #  The input registers begin at 8, and there are no discrete inputs.
    self.assertFalse(one.data(TABLE.InputRegisters, 7)[0])
    self.assertFalse(one.data(TABLE.DiscreteInputs, 0)[0])
    unit = QModbusDataUnit(held, 107, 3)
    self.assertTrue(one.data(unit))
    self.assertEqual([*unit.values()], [0x022B, 0, 0x64])
    self.assertFalse(one.data(QModbusDataUnit(held, 119, 3)))
    self.assertTrue(one.setData(held, 2, 77))
    self.assertTrue(one.setData(QModbusDataUnit(held, 5, [1, 2])))
    #  The same again: it is taken, and changes nothing.
    self.assertTrue(one.setData(held, 2, 77))
    self.assertFalse(one.setData(held, 5000, 1))
    self.assertEqual(written, [(held, 2, 1), (held, 5, 2)])
    self.assertEqual([one.data(held, at)[1] for at in (2, 5, 6)], [77, 1, 2])
    self.assertEqual(one.notes[:3], [
        ('readData', 107, 1), ('setMap', 3), ('readData', 107, 1)])
    self.assertIn(('writeData', 5, [1, 2]), one.notes)
    one.setServerAddress(17)
    self.assertEqual(one.serverAddress(), 17)
    self.assertFalse(one.processesBroadcast())

  def test_options(self) -> None:
    """What a server says of itself: some of it is only taken where it makes
    sense, as Qt's docs list it."""
    one = Server()
    self.assertEqual(
        one.value(OPTION.ServerIdentifier).toInt()[0], 0x0A)
    self.assertEqual(
        bytes(one.value(OPTION.AdditionalData).toByteArray()),
        b'Qt Modbus Server')
    for option, taken, refused in (
        (OPTION.DiagnosticRegister, 0x0101, 'no number'),
        (OPTION.DeviceBusy, 0xFFFF, 0x1234),
        (OPTION.AsciiInputDelimiter, 0x0D, 0x100),
        (OPTION.ServerIdentifier, 0x42, 'no number'),
        (OPTION.RunIndicatorStatus, 0x00, 0x01),
        (OPTION.UserOption, 5, None)):
      with self.subTest(option=option.name):
        self.assertTrue(one.setValue(option, QVariant(taken)))
        self.assertEqual(one.value(option).toInt()[0], taken)
        if refused is not None:
          self.assertFalse(one.setValue(option, QVariant(refused)))
          self.assertEqual(one.value(option).toInt()[0], taken)
    #  The eight coils of the state have to be there.
    offset = OPTION.ExceptionStatusOffset
    self.assertFalse(one.setValue(offset, QVariant(0)))
    one.setMap(self.tables())
    self.assertTrue(one.setValue(offset, QVariant(19)))
    self.assertEqual(one.value(offset).toInt()[0], 19)
    self.assertIn(('setValue', offset.value), one.notes)

  def test_answered(self) -> None:
    """Each request of the specification has the answer it gives."""
    one = Server()
    one.setMap(self.tables())
    for name, asked, wanted in (
        ('ReadCoils', '00130013', '03cd6b05'),
        ('ReadHoldingRegisters', '006b0003', '06022b00000064'),
        ('ReadInputRegisters', '00080001', '02000a'),
        ('WriteSingleCoil', '00acff00', '00acff00'),
        ('WriteSingleRegister', '00010003', '00010003'),
        ('MaskWriteRegister', '000400f20025', '000400f20025'),
        ('WriteMultipleRegisters', '0001000204000a0102', '00010002'),
        ('WriteMultipleCoils', '0013000a02cd01', '0013000a')):
      with self.subTest(name=name):
        code = getattr(CODE, name)
        given = one.processRequest(QModbusRequest(
            code, QByteArray(bytes.fromhex(asked))))
        self.assertFalse(given.isException())
        self.assertEqual(given.functionCode(), code)
        self.assertEqual(bytes(given.data()).hex(), wanted)
    held = TABLE.HoldingRegisters
    #  0x12 and 0xF2, or 0x25 and not 0xF2, is 0x17.
    self.assertEqual([one.data(held, at)[1] for at in (1, 2, 4)],
                     [0x000A, 0x0102, 0x17])
    #  Qt keeps a coil as it came over the wire, and FF00 stands for 'on'.
    self.assertEqual(one.data(TABLE.Coils, 0xAC)[1], 0xFF00)

  def test_refused(self) -> None:
    """What it has not is answered with the reason; what no specification
    knows is the program's to answer."""
    one = Server()
    one.setMap(self.tables())
    for code, asked, why in (
        (CODE.ReadCoils, '04a10001', WRONG.IllegalDataAddress),
        (CODE.ReadHoldingRegisters, '00010000', WRONG.IllegalDataValue),
        (CODE.ReadFileRecord, '00', WRONG.IllegalFunction),
        (OWN, '', WRONG.IllegalFunction)):
      with self.subTest(code=code):
        given = one.processRequest(QModbusRequest(
            code, QByteArray(bytes.fromhex(asked))))
        self.assertTrue(given.isException())
        self.assertEqual(
            (given.functionCode(), given.exceptionCode()), (code, why))
    given = one.processRequest(QModbusRequest(OWN, QByteArray(b'hay')))
    self.assertEqual(bytes(given.data()), b'needle')
    private = [each for each in one.notes
               if each[0] == 'processPrivateRequest']
    self.assertEqual(private, [('processPrivateRequest', OWN)] * 2)

  def test_answers_read(self) -> None:
    """The client makes registers of an answer."""
    one = Client()

    def read(code: Any, data: str) -> Any:
      """Gives whether it was read, and what was in it."""
      unit = QModbusDataUnit()
      done = one.processResponse(
          QModbusResponse(code, QByteArray(bytes.fromhex(data))), unit)
      return done, unit.registerType(), [*unit.values()]

    self.assertEqual(
        read(CODE.ReadHoldingRegisters, '06022b00000064'),
        (True, TABLE.HoldingRegisters, [0x022B, 0, 0x64]))
    self.assertEqual(
        read(CODE.ReadCoils, '0105'),
        (True, TABLE.Coils, [1, 0, 1, 0, 0, 0, 0, 0]))
    #  It says six bytes and has two.
    self.assertFalse(read(CODE.ReadHoldingRegisters, '06022b')[0])
    self.assertFalse(read(OWN, '00')[0])
    self.assertEqual(
        read(OWN, b'needle'.hex()), (True, TABLE.Invalid, [7]))
    self.assertEqual(one.notes[-4:], [
        ('processResponse', OWN), ('processPrivateResponse', b'\0'),
        ('processResponse', OWN), ('processPrivateResponse', b'needle')])

  def test_nothing_sent(self) -> None:
    """A client on no line sends nothing, and says so."""
    one, errors = Client(), []
    one.errorOccurred.connect(errors.append)
    unit = QModbusDataUnit(TABLE.HoldingRegisters, 0, [1])
    for ask in (lambda: one.sendReadRequest(unit, 1),
                lambda: one.sendWriteRequest(unit, 1),
                lambda: one.sendReadWriteRequest(unit, unit, 1),
                lambda: one.sendRawRequest(QModbusRequest(OWN), 1)):
      self.assertIsNone(ask())
    self.assertEqual(errors, [ERROR.ConnectionError] * 4)

  def test_how_long(self) -> None:
    """How long a message of the program's own is only the program knows,
    and tells Qt by a function of C."""
    for kind, size in ((QModbusRequest, 7), (QModbusResponse, 9)):
      with self.subTest(kind=kind.__name__):
        code = QModbusPdu.FunctionCode(100 + size)
        one = kind(code, QByteArray(b'hay'))
        known = kind(CODE.WriteSingleCoil, QByteArray(bytes(4)))
        self.assertEqual(kind.calculateDataSize(one), -1)
        count = CFUNCTYPE(c_int, c_void_p)(lambda _, size=size: size)
        kind.registerDataSizeCalculator(code, cast(count, c_void_p).value)
        self.assertEqual(kind.calculateDataSize(one), size)
        self.assertEqual(kind.calculateDataSize(known), 4)
        kind.registerDataSizeCalculator(code, None)
        self.assertEqual(kind.calculateDataSize(one), -1)

  def test_told_by_the_program(self) -> None:
    """A server that keeps its registers itself has to tell of them, so
    Qt's docs say."""
    one, client, told = QModbusTcpServer(), Client(), []
    one.dataWritten.connect(lambda *args: told.append(args))
    one.errorOccurred.connect(told.append)
    one.stateChanged.connect(told.append)
    one.modbusClientDisconnected.connect(told.append)
    client.timeoutChanged.connect(told.append)
    socket = QTcpSocket()
    one.dataWritten.emit(TABLE.Coils, 3, 2)
    one.errorOccurred.emit(ERROR.ReadError)
    one.stateChanged.emit(STATE.ClosingState)
    one.modbusClientDisconnected.emit(socket)
    client.timeoutChanged.emit(250)
    self.assertEqual(told, [
        (TABLE.Coils, 3, 2), ERROR.ReadError, STATE.ClosingState, socket,
        250])
    #  Only told: nothing has changed.
    self.assertEqual((one.state(), client.timeout()),
                     (STATE.UnconnectedState, 1000))

  def test_over_tcp(self) -> None:
    """Both ends over a socket: the server notes, and the client reads."""

    class Watching(QModbusTcpConnectionObserver):
      """Takes the first that comes, and no other."""

      def __init__(self) -> None:
        """None has come."""
        super().__init__()
        self.came = []  # type: List[Any]

      def acceptNewConnection(self, socket: Any) -> bool:
        """Notes who."""
        self.came.append(socket.peerAddress().toString())
        return len(self.came) == 1

    class Listening(QModbusTcpServer, Noting):
      """Notes what it is asked, and hands it on."""

      def open(self) -> bool:
        """Notes it."""
        self.note('open')
        return super().open()

      def close(self) -> None:
        """Notes it."""
        self.note('close')
        super().close()

      def processRequest(self, request: Any) -> Any:
        """Notes which."""
        self.note(request.functionCode())
        return super().processRequest(request)

    class Asking(QModbusTcpClient, Noting):
      """Notes that it is opened and closed, and hands it on."""

      def open(self) -> bool:
        """Notes it."""
        self.note('open')
        return super().open()

      def close(self) -> None:
        """Notes it."""
        self.note('close')
        super().close()

    server, watching, gone = Listening(), Watching(), []
    server.installConnectionObserver(watching)
    server.modbusClientDisconnected.connect(
        lambda socket: gone.append(type(socket)))
    server.setConnectionParameter(
        GIVEN.NetworkAddressParameter, QVariant('127.0.0.1'))
    server.setConnectionParameter(GIVEN.NetworkPortParameter, QVariant(0))
    server.setServerAddress(3)
    server.setMap(self.tables())
    self.addCleanup(server.disconnectDevice)
    self.assertTrue(server.connectDevice())
    listening, = [each for each in server.children()
                  if isinstance(each, QTcpServer)]
    clients = [Asking(), Asking()]
    for one in clients:
      one.setConnectionParameter(
          GIVEN.NetworkAddressParameter, QVariant('127.0.0.1'))
      one.setConnectionParameter(
          GIVEN.NetworkPortParameter, QVariant(listening.serverPort()))
      #  A slow computer is no fault.
      one.setTimeout(20000)
    one, other = clients
    self.assertTrue(one.connectDevice())
    self.until(lambda: one.state() == STATE.ConnectedState)
    self.assertIsInstance(one.device(), QTcpSocket)
    held = TABLE.HoldingRegisters

    def done(reply: Any) -> Any:
      """Waits for an answer."""
      self.assertIsNotNone(reply)
      self.until(reply.isFinished)
      self.assertEqual(reply.serverAddress(), 3)
      return reply

    found = done(one.sendReadRequest(QModbusDataUnit(held, 107, 3), 3))
    self.assertEqual(found.error(), ERROR.NoError)
    self.assertEqual([*found.result().values()], [0x022B, 0, 0x64])
    done(one.sendWriteRequest(QModbusDataUnit(held, 1, [5, 6]), 3))
    self.assertEqual([server.data(held, at)[1] for at in (1, 2)], [5, 6])
    #  It writes first and reads then: so the specification has it.
    found = done(one.sendReadWriteRequest(
        QModbusDataUnit(held, 2, 2), QModbusDataUnit(held, 3, [9]), 3))
    self.assertEqual([*found.result().values()], [6, 9])
    found = done(one.sendRawRequest(QModbusRequest(
        CODE.ReportServerId), 3))
    #  Only a serial line has that one.
    self.assertEqual(found.rawResult().exceptionCode(),
                     WRONG.IllegalFunction)
    self.assertEqual(server.notes, [
        ('open',), (CODE.ReadHoldingRegisters,),
        (CODE.WriteMultipleRegisters,), (CODE.ReadWriteMultipleRegisters,),
        (CODE.ReportServerId,)])
    #  The second is sent away by the one that watches.
    self.assertTrue(other.connectDevice())
    self.until(lambda: len(watching.came) == 2)
    self.until(lambda: other.state() == STATE.UnconnectedState)
    self.assertEqual(watching.came, ['127.0.0.1'] * 2)
    self.assertEqual(gone, [])
    one.disconnectDevice()
    self.until(lambda: len(gone) == 1)
    self.assertEqual(gone, [QTcpSocket])
    self.assertEqual(one.notes, [('open',), ('close',)])
    server.disconnectDevice()
    self.assertEqual(server.state(), STATE.UnconnectedState)
    self.assertEqual(server.notes[-1], ('close',))
    self.assertFalse(listening.isListening())
