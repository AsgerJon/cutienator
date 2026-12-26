"""
TestOpenToADebugger has a program of its own let itself be looked into while
it runs, by who comes to a door of this machine. By hand: it changes what a
whole program shares, so each test starts one more program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import socket
import subprocess
import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals

from tests.kept_test import KeptTest

BEGIN = """import socket, sys, time
from cutienator.QtCore import QCoreApplication, QHash, QVariant
from cutienator.QtQml import QQmlDebuggingEnabler as Door, QQmlEngine
port = int(sys.argv[1])
app = QCoreApplication(sys.argv[:1])
def isOpen(seconds):
  end = time.monotonic() + seconds
  while True:
    try:
      socket.create_connection(('127.0.0.1', port), 5.).close()
      return True
    except OSError:
      if time.monotonic() >= end:
        return False
      app.processEvents()
print(isOpen(0.))
"""
PLAIN = BEGIN + """
Door.enableDebugging(False)
Door.setServices(Door.debuggerServices())
engine = QQmlEngine()
print(Door.startTcpDebugServer(
    port, Door.StartMode.DoNotWaitForClient, '127.0.0.1'))
print(isOpen(20.))
"""
NAMED = BEGIN + """
Door.enableDebugging(True)
engine = QQmlEngine()
print(Door.startDebugConnector('QQmlDebugServer', QHash[str, QVariant]({
    'portFrom': QVariant(port), 'portTo': QVariant(port),
    'block': QVariant(False), 'hostAddress': QVariant('127.0.0.1')})))
print(isOpen(20.))
"""


class TestOpenToADebugger(KeptTest):
  """QQmlDebuggingEnabler."""

  @classmethod
  def setUpClass(cls) -> None:
    """The package has to be there."""
    super().setUpClass()
    if 'QtQml' not in Rituals.getInstalledParts():
      raise SkipTest('QtQml is not installed here')

  def ran(self, code: str) -> List[Any]:
    """Gives the lines a program says, which is told of a free door; what
    it writes as a warning, and the number it ends with, come last."""
    with socket.socket() as one:
      one.bind(('127.0.0.1', 0))
      port = one.getsockname()[1]
    made = subprocess.run(
        [sys.executable, '-c', code, str(port)], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, timeout=60)
    return [*made.stdout.decode().split(), made.stderr.decode(),
            made.returncode]

  def assertEnded(self, code: int, words: str) -> None:
    """The program ended well, as in C++, or by Qt, which says why: Python
    never removes a QCoreApplication, and with that Qt shuts the door (the
    rest of the ledger's P65)."""
    if code:
      self.assertEqual(code, -6, words)
      self.assertIn('QML debugging framework was not cleaned up', words)

  def test_by_its_door(self) -> None:
    """The door is closed at first, and open then."""
    said = self.ran(PLAIN)
    if said[1] == 'False':
      self.skipTest('this Qt has no part that opens a door: %s' % said[3])
    self.assertEqual(said[:3], ['False', 'True', 'True'])
    self.assertNotIn('Only use this in a safe environment', said[3])
    self.assertEnded(said[4], said[3])

  def test_by_a_name(self) -> None:
    """The same by the name of the part that opens it, and with a word of
    warning."""
    said = self.ran(NAMED)
    if said[1] == 'False':
      self.skipTest('this Qt has no part that opens a door: %s' % said[3])
    self.assertEqual(said[:3], ['False', 'True', 'True'])
    self.assertIn('Only use this in a safe environment', said[3])
    self.assertEnded(said[4], said[3])
