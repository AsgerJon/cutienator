"""
TestOverALine speaks through a serial port whose other end this program
holds: a line that Linux makes in memory. By hand: Charon opens no device.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from copy import copy
from typing import Any, List, Tuple
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QCoreApplication, QIODevice

from tests.kept_test import KeptTest

if 'QtSerialPort' not in Rituals.getInstalledParts():
  raise SkipTest('QtSerialPort is not installed here')

from cutienator.QtSerialPort import QSerialPort  # noqa: E402
from cutienator.QtSerialPort import QSerialPortInfo  # noqa: E402

BOTH = QIODevice.OpenModeFlag.ReadWrite
ERROR = QSerialPort.SerialPortError


class TestOverALine(KeptTest):
  """QSerialPort and QSerialPortInfo."""

  @classmethod
  def setUpClass(cls) -> None:
    """A port listens beside the program, which needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def line(self) -> Tuple[int, str]:
    """Gives the end of a line that is the program's, and the name of the
    other one."""
    if not sys.platform.startswith('linux'):
      raise SkipTest('only on Linux is such a line a port to Qt')
    mine, other = os.openpty()
    self.addCleanup(os.close, mine)
    self.addCleanup(os.close, other)
    os.set_blocking(mine, False)
    return mine, os.ttyname(other)

  def heard(self, mine: int, count: int) -> bytes:
    """Gives what has come out at the program's end."""
    found = bytearray()

    def look() -> bool:
      """Reads what is there."""
      try:
        found.extend(os.read(mine, 100))
      except BlockingIOError:
        pass
      return len(found) >= count

    self.until(look)
    return bytes(found)

  def test_own_port(self) -> None:
    """What Qt asks of a port comes to the class of the program, and goes
    on to Qt."""

    class Own(QSerialPort):
      """Notes all, and hands it on."""

      def waitForReadyRead(self, msecs: int = 30000) -> bool:
        """Waits."""
        notes.append(('wait', msecs))
        return super().waitForReadyRead(msecs)

      def readData(self, place: Any, count: int) -> int:
        """Reads."""
        notes.append(('read',))
        return super().readData(place, count)

      def readLineData(self, place: Any, count: int) -> int:
        """Reads a line."""
        notes.append(('line',))
        return super().readLineData(place, count)

      def writeData(self, data: Any) -> int:
        """Writes."""
        notes.append(('write', bytes(data)))
        return super().writeData(data)

    notes = []  # type: List[Any]
    mine, name = self.line()
    one = Own(name)
    self.assertEqual('/dev/%s' % one.portName(), name)
    self.assertTrue(one.open(BOTH), one.errorString())
    self.addCleanup(one.close)
    self.assertFalse(one.waitForReadyRead(10))
    self.assertEqual(one.error(), ERROR.TimeoutError)
    os.write(mine, b'needle\nhay')
    self.assertTrue(one.waitForReadyRead(20000))
    self.until(lambda: one.bytesAvailable() == 10)
    self.assertEqual(bytes(one.readLine()), b'needle\n')
    #  Of a line that has not ended Qt asks the port for more.
    self.assertNotIn(('line',), notes)
    self.assertEqual(bytes(one.readLine()), b'hay')
    self.assertIn(('line',), notes)
    self.assertEqual(one.write(QByteArray(b'straw')), 5)
    self.assertEqual(self.heard(mine, 5), b'straw')
    self.assertEqual(notes[:2], [('wait', 10), ('wait', 20000)])
    self.assertIn(('write', b'straw'), notes)
    self.assertIn(('read',), notes)

  def test_port_of_qt(self) -> None:
    """The same, asked of a port that Qt has made: that of a Modbus."""
    if 'QtSerialBus' not in Rituals.getInstalledParts():
      raise SkipTest('QtSerialBus is not installed here')
    from cutienator.QtSerialBus import QModbusRtuSerialServer
    mine, name = self.line()
    server = QModbusRtuSerialServer()
    one = server.device()
    self.assertIsInstance(one, QSerialPort)
    one.setPortName(name)
    self.assertTrue(one.open(BOTH), one.errorString())
    self.addCleanup(one.close)
    #  The server takes what comes as soon as it hears of it.
    one.blockSignals(True)
    self.assertFalse(one.waitForReadyRead(10))
    os.write(mine, b'needle\nhay')
    self.assertTrue(one.waitForReadyRead(20000))
    self.until(lambda: one.bytesAvailable() == 10)
    place = bytearray(20)
    #  All that is there Qt has read already: there may be more later.
    self.assertEqual(one.readData(place, 20), 0)
    self.assertEqual(one.readLineData(place, 20), 7)
    self.assertEqual(bytes(place[:8]), b'needle\n\0')
    self.assertEqual(bytes(one.readAll()), b'hay')
    self.assertEqual(one.writeData(b'straw'), 5)
    self.assertEqual(self.heard(mine, 5), b'straw')

  def test_no_port(self) -> None:
    """What is said of a port that is not there."""
    lonely = QSerialPort()
    for one in (QSerialPortInfo(), QSerialPortInfo('no such port'),
                QSerialPortInfo(lonely), copy(QSerialPortInfo()),
                QSerialPortInfo(QSerialPortInfo())):
      self.assertTrue(one.isNull())
      self.assertEqual(
          (one.portName(), one.systemLocation(), one.description(),
           one.manufacturer(), one.serialNumber()), ('',) * 5)
      self.assertFalse(one.hasVendorIdentifier())
      self.assertFalse(one.hasProductIdentifier())
      self.assertEqual(
          (one.vendorIdentifier(), one.productIdentifier()), (0, 0))

  def test_speeds(self) -> None:
    """The speeds every serial port knows, the slowest first."""
    found = [*QSerialPortInfo.standardBaudRates()]
    self.assertEqual(found, sorted({*found}))
    self.assertLessEqual({1200, 9600, 19200, 38400}, {*found})

  def test_ports_there_are(self) -> None:
    """Each port of the machine is found again by its name, and a port of
    the program may be that one."""
    found = [*QSerialPortInfo.availablePorts()]
    names = [each.portName() for each in found]
    self.assertEqual(len({*names}), len(names))
    if not found:
      raise SkipTest('this machine has no serial port')
    for each in found[:20]:
      same = QSerialPortInfo(each.portName())
      self.assertFalse(same.isNull())
      self.assertEqual(
          (same.systemLocation(), same.description(), same.manufacturer(),
           same.serialNumber(), same.vendorIdentifier(),
           same.productIdentifier()),
          (each.systemLocation(), each.description(), each.manufacturer(),
           each.serialNumber(), each.vendorIdentifier(),
           each.productIdentifier()))
      self.assertIn(each.portName(), each.systemLocation())
    first, none = QSerialPortInfo(found[0]), QSerialPortInfo()
    made, told = QSerialPort(first), QSerialPort()
    told.setPort(first)
    for one in (made, told):
      self.assertFalse(one.isOpen())
      self.assertEqual(one.portName(), names[0])
      self.assertEqual(
          QSerialPortInfo(one).systemLocation(), first.systemLocation())
    first.swap(none)
    self.assertTrue(first.isNull())
    self.assertEqual(none.portName(), names[0])
