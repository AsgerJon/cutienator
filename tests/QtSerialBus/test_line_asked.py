"""
TestLineAsked opens and closes the two ends of a serial Modbus by hand, on
objects that pass for such as Qt made, over a line that Linux makes in
memory. By hand: Charon opens no device.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QMap, QVariant

from tests.charon_test import CharonTest
from tests.kept_test import KeptTest

for part in ('QtSerialBus', 'QtSerialPort'):
  if part not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % part)

from cutienator.QtSerialBus import QModbusDataUnit, QModbusDevice
from cutienator.QtSerialBus import QModbusRtuSerialClient
from cutienator.QtSerialBus import QModbusRtuSerialServer, QModbusServer

from tests.QtSerialBus.test_modbus_over_a_line import whole

STATE, ERROR = QModbusDevice.State, QModbusDevice.Error
PLACE = QModbusDevice.ConnectionParameter.SerialPortNameParameter
HELD = QModbusDataUnit.RegisterType.HoldingRegisters


class TestLineAsked(KeptTest, CharonTest):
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
    self.name = os.ttyname(other)

  def end(self, kind: type, name: str) -> Any:
    """Gives an end of a Modbus for a port."""
    one = kind()
    self.takeForQts(one)
    one.setConnectionParameter(PLACE, QVariant(name))
    self.addCleanup(one.disconnectDevice)
    return one

  def test_opened_and_closed(self) -> None:
    """By its own name, and by that of the class all devices have."""
    for kind in (QModbusRtuSerialServer, QModbusRtuSerialClient):
      for base in (kind, QModbusDevice):
        with self.subTest(kind=kind.__name__, base=base.__name__):
          one, states = self.end(kind, self.name), []
          one.stateChanged.connect(states.append)
          self.assertIs(base.open(one), True)
          self.assertEqual(one.state(), STATE.ConnectedState)
          self.assertTrue(one.device().isOpen())
          #  It is open, and says so again.
          self.assertIs(base.open(one), True)
          base.close(one)
          self.assertFalse(one.device().isOpen())
          self.assertEqual(
              [each for each in states if each != STATE.ClosingState],
              [STATE.ConnectedState, STATE.UnconnectedState])

  def test_no_line(self) -> None:
    """Where there is no such port it is not opened, and says why."""
    for kind in (QModbusRtuSerialServer, QModbusRtuSerialClient):
      with self.subTest(kind=kind.__name__):
        one, errors = self.end(kind, self.name + 'none'), []
        one.errorOccurred.connect(errors.append)
        self.assertIs(one.open(), False)
        self.assertEqual(one.state(), STATE.UnconnectedState)
        self.assertEqual(errors[-1], ERROR.ConnectionError)
        self.assertNotEqual(one.errorString(), '')

  def test_to_all(self) -> None:
    """It knows whether the last that came was to all."""
    one = self.end(QModbusRtuSerialServer, self.name)
    tables = QMap[QModbusDataUnit.RegisterType, QModbusDataUnit]()
    tables.insert(HELD, QModbusDataUnit(HELD, 0, [1, 2, 3]))
    one.setMap(tables)
    one.setServerAddress(17)
    self.assertTrue(one.open(), one.errorString())
    self.assertIs(one.processesBroadcast(), False)
    #  To 0 is to all.
    for message, value, isToAll in (
        ('000600010063', 0x63, True), ('110600010064', 0x64, False),
        ('000600010065', 0x65, True)):
      with self.subTest(message=message):
        os.write(self.mine, whole(message))
        self.until(lambda: one.data(HELD, 1) == (True, value))
        self.assertIs(one.processesBroadcast(), isToAll)
        self.assertIs(QModbusServer.processesBroadcast(one), isToAll)
