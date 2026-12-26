"""
TestToldToTheDesktop has a program ask the desktop for a number on its icon,
and hears it as a desktop does: on a session bus of the test's own. By hand,
as a program joins the session bus once, so it has to be another program; and
only on a screen of X11, or of Wayland, Qt asks a bus.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.cute import Slot
from cutienator.occult import Rituals

if 'QtDBus' not in Rituals.getInstalledParts():
  raise SkipTest('QtDBus is not installed here')

from cutienator.QtCore import QObject

from tests.bus_test import BusTest

#  Asks for the numbers it is handed, and stays until it is told to go: Qt
#  sends what it says to the bus by a thread of its own.
PROGRAM = """
import sys
from cutienator.QtGui import QGuiApplication
app = QGuiApplication(sys.argv[:1])
app.setApplicationName('trial')
app.setDesktopFileName('org.charon.trial')
print('PLATFORM', app.platformName())
sys.stdout.flush()
for number in sys.argv[1:]:
  app.setBadgeNumber(int(number))
sys.stdin.read()
"""


class Desktop(QObject):
  """Hears what programs ask for."""

  def __init__(self) -> None:
    """Has heard nothing yet."""
    super().__init__()
    self.heard = []  # type: List[Any]

  @Slot
  def update(self, program: str, wanted: dict) -> None:
    """Notes who asks for what."""
    self.heard.append((program, wanted))


class TestToldToTheDesktop(BusTest):
  """The number on the icon of a program."""

  def test_a_number_on_the_icon(self) -> None:
    """Asks for numbers: none is shown for zero and less, and no more than
    four digits are."""
    desktop = Desktop()
    #  Qt says at which place the one is that asks: the program by its name.
    self.assertTrue(self.one.connect(
        '', '/com/canonical/unity/launcherentry/trial',
        'com.canonical.Unity.LauncherEntry', 'Update', desktop.update))
    surroundings = dict(
        os.environ, DBUS_SESSION_BUS_ADDRESS=self.address,
        PYTHONPATH=os.pathsep.join(filter(None, sys.path)))
    program = subprocess.Popen(
        [sys.executable, '-c', PROGRAM, '3', '0', '-5', '10000'],
        env=surroundings, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL)
    try:
      platform = b''
      for line in program.stdout:
        if line.startswith(b'PLATFORM'):
          platform = line.split()[1]
          break
      self.assertNotEqual(platform, b'', 'the program has ended')
      if platform not in (b'xcb', b'wayland'):
        self.skipTest('Qt tells no desktop of it here')
      self.until(lambda: len(desktop.heard) >= 4)
    finally:
      program.stdin.close()
      program.wait(60)
      program.stdout.close()
    none = {'count-visible': False}
    self.assertEqual(desktop.heard, [
        ('application://org.charon.trial.desktop', wanted) for wanted in (
            {'count': 3, 'count-visible': True}, none, none,
            {'count': 9999, 'count-visible': True})])
    self.assertEqual(program.returncode, 0)
