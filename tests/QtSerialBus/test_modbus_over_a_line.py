"""
TestModbusOverALine has Qt's two ends of a serial Modbus speak with this
program, over a line that Linux makes in memory. By hand: Charon opens no
device. What goes over the line is that of the 'MODBUS over Serial Line
Specification and Implementation Guide V1.02'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QMap, QVariant

from tests.kept_test import KeptTest

for part in ('QtSerialBus', 'QtSerialPort'):
  if part not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % part)

from cutienator.QtSerialBus import QModbusDataUnit  # noqa: E402
from cutienator.QtSerialBus import QModbusDevice, QModbusPdu  # noqa: E402
from cutienator.QtSerialBus import QModbusRtuSerialClient  # noqa: E402
from cutienator.QtSerialBus import QModbusRtuSerialServer  # noqa: E402

STATE, ERROR = QModbusDevice.State, QModbusDevice.Error
CODE, HELD = QModbusPdu.FunctionCode, (
    QModbusDataUnit.RegisterType.HoldingRegisters)


def whole(data: str) -> bytes:
  """Gives a message with the two bytes at its end that prove it."""
  message, proof = bytes.fromhex(data), 0xFFFF
  for byte in message:
    proof ^= byte
    for _ in range(8):
      proof = (proof >> 1) ^ (0xA001 if proof & 1 else 0)
  return message + bytes((proof & 0xFF, proof >> 8))


class TestModbusOverALine(KeptTest):
  """QModbusRtuSerialServer and QModbusRtuSerialClient."""

  @classmethod
  def setUpClass(cls) -> None:
    """A port listens beside the program, which needs an application."""
    super().setUpClass()
    if not sys.platform.startswith('linux'):
      raise SkipTest('only on Linux is such a line a port to Qt')
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def setUp(self) -> None:
    """A line, of which the program holds one end."""
    super().setUp()
    self.mine, other = os.openpty()
    self.addCleanup(os.close, self.mine)
    self.addCleanup(os.close, other)
    os.set_blocking(self.mine, False)
    self.name = os.ttyname(other)
    self.notes = []  # type: List[Any]

  def heard(self, count: int) -> bytes:
    """Gives what has come over the line."""
    found = bytearray()

    def look() -> bool:
      """Reads what is there."""
      try:
        found.extend(os.read(self.mine, 300))
      except BlockingIOError:
        pass
      return len(found) >= count

    self.until(look)
    return bytes(found)

  def connect_(self, one: Any) -> Any:
    """Opens an end of a Modbus at the other end of the line."""
    one.setConnectionParameter(
        QModbusDevice.ConnectionParameter.SerialPortNameParameter,
        QVariant(self.name))
    self.addCleanup(one.disconnectDevice)
    self.assertTrue(one.connectDevice(), one.errorString())
    self.assertEqual(one.state(), STATE.ConnectedState)
    self.assertTrue(one.device().isOpen())
    return one

  def test_proof(self) -> None:
    """The proof is that of the specification's own example."""
    self.assertEqual(whole('0207'), b'\x02\x07\x41\x12')

  def test_server(self) -> None:
    """It answers what is for it, and does what is for all without a
    word."""

    class Own(QModbusRtuSerialServer):
      """Notes what Qt asks, and hands it on."""

      def open(self) -> bool:
        """Opens."""
        notes.append('open')
        return super().open()

      def close(self) -> None:
        """Closes."""
        notes.append('close')
        super().close()

      def processesBroadcast(self) -> bool:
        """Whether what it works on is for all."""
        given = super().processesBroadcast()
        notes.append(given)
        return given

      def processRequest(self, request: Any) -> Any:
        """Works on it."""
        notes.append(request.functionCode())
        return super().processRequest(request)

    notes, one, written = self.notes, Own(), []
    tables = QMap[QModbusDataUnit.RegisterType, QModbusDataUnit]()
    tables.insert(HELD, QModbusDataUnit(HELD, 0, [1, 2, 0x022B, 4]))
    one.setMap(tables)
    one.setServerAddress(17)
    one.dataWritten.connect(lambda *args: written.append(args))
    self.connect_(one)
    os.write(self.mine, whole('110300020002'))
    self.assertEqual(self.heard(9), whole('110304022b0004'))
    self.assertEqual(notes[0], 'open')
    self.assertIn(CODE.ReadHoldingRegisters, notes)
    self.assertIn(False, notes)
    self.assertNotIn(True, notes)
    #  A register that is not there: the reason is the second one.
    os.write(self.mine, whole('110300630001'))
    self.assertEqual(self.heard(5), whole('118302'))
    del notes[:]
    #  To 0 is to all: nobody answers that.
    os.write(self.mine, whole('000600010063'))
    self.until(lambda: written)
    self.assertEqual(written, [(HELD, 1, 1)])
    self.assertEqual(one.data(HELD, 1), (True, 0x63))
    self.assertIn(True, notes)
    self.assertTrue(one.processesBroadcast())
    os.write(self.mine, whole('110300010001'))
    #  The first that comes is the answer to this one.
    self.assertEqual(self.heard(7), whole('1103020063'))
    self.assertFalse(one.processesBroadcast())
    one.disconnectDevice()
    self.assertEqual(notes[-1], 'close')
    self.assertEqual(one.state(), STATE.UnconnectedState)
    self.assertFalse(one.device().isOpen())

  def test_client(self) -> None:
    """It asks as it is told, and reads the answer."""

    class Own(QModbusRtuSerialClient):
      """Notes what Qt asks, and hands it on."""

      def open(self) -> bool:
        """Opens."""
        notes.append('open')
        return super().open()

      def close(self) -> None:
        """Closes."""
        notes.append('close')
        super().close()

    notes, one = self.notes, Own()
    #  A slow computer is no fault.
    one.setTimeout(20000)
    self.connect_(one)
    reply = one.sendReadRequest(QModbusDataUnit(HELD, 0x6B, 2), 17)
    self.assertEqual(self.heard(8), whole('1103006b0002'))
    self.assertFalse(reply.isFinished())
    os.write(self.mine, whole('110304022b0064'))
    self.until(reply.isFinished)
    self.assertEqual(reply.error(), ERROR.NoError)
    self.assertEqual([*reply.result().values()], [0x022B, 0x64])
    self.assertEqual(reply.result().startAddress(), 0x6B)
    self.assertEqual(notes, ['open'])
    one.disconnectDevice()
    self.assertEqual(notes, ['open', 'close'])
    self.assertEqual(one.state(), STATE.UnconnectedState)
