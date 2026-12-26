"""
OpcUaTest is what the tests of QtOpcUa with another end are built on: a
QOpcUaClient joined to the small server Qt tests its own QtOpcUa with. The
server is a program, 'open62541-testserver', which lies with Qt's source and
not with Qt: where it is not on the path, nothing is tested.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import shutil
import socket
import subprocess
import sys
import time
from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QCoreApplication, QUrl
from cutienator.occult import Rituals

from tests.kept_test import KeptTest

if 'QtOpcUa' not in Rituals.getInstalledParts():
  raise SkipTest('QtOpcUa is not installed here')

from cutienator.QtOpcUa import QOpcUa, QOpcUaClient, QOpcUaProvider

SERVER, PORT = 'open62541-testserver', 43344
WHERE = 'opc.tcp://127.0.0.1:%d' % PORT
STATE, GOOD = QOpcUaClient.ClientState, QOpcUa.UaStatusCode.Good


def isThere() -> bool:
  """Whether somebody listens at the port of the server."""
  with socket.socket() as link:
    link.settimeout(1.)
    return link.connect_ex(('127.0.0.1', PORT)) == 0


class OpcUaTest(KeptTest):
  """A test with a client that is joined to the server."""

  @classmethod
  def setUpClass(cls) -> None:
    """Starts the server, unless one runs, and joins it."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])
    if 'open62541' not in [*QOpcUaProvider.availableBackends()]:
      raise SkipTest('QtOpcUa has no backend here')
    cls.waitForTurn()
    if not isThere():
      path = shutil.which(SERVER)
      if path is None:
        raise SkipTest('%s is not on the path' % SERVER)
      server = subprocess.Popen(
          [path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
      cls.addClassCleanup(server.wait, 20)
      cls.addClassCleanup(server.terminate)
      end = time.monotonic() + 30
      while not isThere():
        if server.poll() is not None or time.monotonic() > end:
          raise SkipTest('%s does not run here' % SERVER)
        time.sleep(0.05)

  @classmethod
  def waitForTurn(cls) -> None:
    """Waits until no other program tests with the server: it has one port
    and no other, and who started it ends it. The port beside it says whose
    turn it is, and is let go of after the server."""
    door, end = socket.socket(), time.monotonic() + 200
    cls.addClassCleanup(door.close)
    while True:
      try:
        door.bind(('127.0.0.1', PORT + 1))
        return
      except OSError:
        if time.monotonic() > end:
          raise
      time.sleep(0.1)

  def setUp(self) -> None:
    """A client that is joined to it."""
    super().setUp()
    self.provider = QOpcUaProvider()
    self.client = self.provider.createClient('open62541')
    self.assertEqual(self.client.backend(), 'open62541')
    self.points = self.asked()
    plain = [each for each in self.points
             if each.securityPolicy().endswith('#None')]
    self.client.connectToEndpoint(plain[0])
    self.until(lambda: self.client.state() == STATE.Connected)

  def tearDown(self) -> None:
    """Leaves it."""
    self.client.disconnectFromEndpoint()
    self.until(lambda: self.client.state() == STATE.Disconnected)

  def told(self, signal: Any, ask: Any) -> Any:
    """Asks for something, and gives what a signal says of it."""
    heard = []  # type: List[Any]

    def hear(*args: Any) -> None:
      """Notes it."""
      heard.append(args)

    signal.connect(hear)
    self.assertTrue(ask())
    self.until(lambda: heard)
    signal.disconnect(hear)
    return heard[0]

  def asked(self) -> Any:
    """The ways into the server."""
    points, status, url = self.told(
        self.client.endpointsRequestFinished,
        lambda: self.client.requestEndpoints(QUrl(WHERE)))
    self.assertEqual((status, url), (GOOD, QUrl(WHERE)))
    return [*points]
