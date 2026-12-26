"""
TestKeyTriedAgain has a page want a key to sign with that is not there yet,
and has it tried again once it is. By hand: the key is one Chromium plays
itself. It is asked for one by the door Chromium has for its own tools, on
this machine alone, and nobody has to plug one in.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import base64
import json
import os
import socket
import struct
import sys
from typing import Any, Dict
from unittest import SkipTest

from cutienator.QtCore import QCoreApplication, QUrl, Qt
from cutienator.QtWidgets import QApplication
from cutienator.occult import Rituals

from tests.kept_test import KeptTest

HOME = QUrl('https://charon.test/a')
#  The page names the key it wants, and that it is one for a USB port: with
#  every way left open no wish came to the program where this was written.
WANT = '''navigator.credentials.get({publicKey: {
  challenge: new Uint8Array(16), rpId: "charon.test", timeout: 60000,
  userVerification: "discouraged", allowCredentials: [{type: "public-key",
  id: new TextEncoder().encode("needle"), transports: ["usb"]}]}}).then(
  key => { document.title = "got " + String.fromCharCode(
    ...new Uint8Array(key.rawId)); },
  wrong => { document.title = "no " + wrong.name; }); 1'''
#  A key for tests, of no worth: PKCS 8 on the curve P-256.
SECRET = (
    'MIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQg8/zMDQDYAxlU+Q'
    'hk1Dwkf0v18GZca1DMF3SaJ9HPdmShRANCAASNYX5lyVCOZLzFZzrIKmeZ2jwU'
    'RmgsJYxGP//fWN/S+j5sN4tT15XEpN/7QZnt14YvI6uvAgO0uJEboFaZlOEB')


class TestKeyTriedAgain(KeptTest):
  """QWebEngineWebAuthUxRequest.retry."""

  @classmethod
  def setUpClass(cls) -> None:
    """The door has to be named before the web engine begins."""
    super().setUpClass()
    for name in ('QtWebEngineWidgets', 'QtWebEngineCore'):
      if name not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % name)
    if 'cutienator.QtWebEngineCore' in sys.modules:
      raise SkipTest('another test had the web engine begin')
    with socket.socket() as free:
      free.bind(('127.0.0.1', 0))
      cls.port = free.getsockname()[1]
    name = 'QTWEBENGINE_REMOTE_DEBUGGING'
    os.environ[name] = '127.0.0.1:%d' % cls.port
    cls.addClassCleanup(os.environ.pop, name, None)
    os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      QCoreApplication.setAttribute(
          Qt.ApplicationAttribute.AA_ShareOpenGLContexts)
      cls.app = QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('a web page needs a QApplication')
    from cutienator.QtWebEngineCore import QWebEngineProfile
    cls.profile = QWebEngineProfile()

  def more(self) -> bytes:
    """Gives what has come by the door."""
    try:
      self.came += self.door.recv(1 << 16)
    except BlockingIOError:
      pass
    return self.came

  def enter(self, one: Any) -> None:
    """Goes to the page by the door, which is a WebSocket."""
    self.door = socket.create_connection(('127.0.0.1', self.port), 30.0)
    self.addCleanup(self.door.close)
    self.came, self.count = b'', 0
    self.door.sendall('\r\n'.join((
        'GET /devtools/page/%s HTTP/1.1' % one.devToolsId(),
        'Host: 127.0.0.1:%d' % self.port, 'Upgrade: websocket',
        'Connection: Upgrade', 'Sec-WebSocket-Version: 13',
        'Sec-WebSocket-Key: %s' % base64.b64encode(b'n' * 16).decode(),
        '', '')).encode())
    self.door.setblocking(False)
    self.until(lambda: b'\r\n\r\n' in self.more())
    head, self.came = self.came.split(b'\r\n\r\n', 1)
    self.assertIn(b' 101 ', head.split(b'\r\n')[0])

  def ask(self, method: str, **params: Any) -> Dict[str, Any]:
    """Asks Chromium for something, and gives its answer."""
    self.count += 1
    text = json.dumps({
        'id': self.count, 'method': method, 'params': params}).encode()
    #  Whole, a text, and hidden by a mask, as all that a client says; one
    #  of noughts leaves it as it is.
    self.door.sendall(
        b'\x81\xfe' + struct.pack('>H', len(text)) + bytes(4) + text)
    got = []

    def isThere() -> bool:
      """Reads what came, up to the answer."""
      came = self.more()
      while len(came) > 9:
        size, at = came[1], 2
        if size > 125:
          kind, at = ('>H', 4) if size == 126 else ('>Q', 10)
          size, = struct.unpack(kind, came[2:at])
        if len(came) < at + size:
          break
        said, came = json.loads(came[at:at + size]), came[at + size:]
        self.came = came
        if said.get('id') == self.count:
          got.append(said)
      return bool(got)

    self.until(isThere)
    self.assertNotIn('error', got[0])
    return got[0]['result']

  def test_tried_again(self) -> None:
    """The key is not there; it comes, and nothing happens until the
    program has it tried again."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEngineWebAuthUxRequest as Ux
    one, done, asked, told = QWebEnginePage(self.profile), [], [], []
    one.loadFinished.connect(done.append)
    one.setHtml('<!doctype html><title>hay</title>', HOME)
    self.until(lambda: done, 60.0)
    one.setVisible(True)

    def hear(wish: Any) -> None:
      """Notes the wish, and all that comes of it."""
      asked.append(wish)
      wish.stateChanged.connect(told.append)

    one.webAuthUxRequested.connect(hear)
    self.enter(one)
    self.ask('WebAuthn.enable', enableUI=True)
    number = self.ask('WebAuthn.addVirtualAuthenticator', options={
        'protocol': 'ctap2', 'transport': 'usb', 'hasResidentKey': True,
        'hasUserVerification': True, 'isUserVerified': True,
        'automaticPresenceSimulation': True})['authenticatorId']
    one.runJavaScript(WANT)
    states = Ux.WebAuthUxState
    self.until(lambda: told, 60.0)
    self.assertEqual(told, [states.RequestFailed])
    wish, = asked
    self.assertEqual(wish.state(), states.RequestFailed)
    self.assertEqual(wish.requestFailureReason(),
                     Ux.RequestFailureReason.KeyNotRegistered)
    self.ask('WebAuthn.addCredential', authenticatorId=number, credential={
        'credentialId': base64.b64encode(b'needle').decode(),
        'isResidentCredential': False, 'rpId': 'charon.test',
        'privateKey': SECRET, 'signCount': 1})
    self.assertEqual((one.title(), len(told)), ('hay', 1))
    wish.retry()
    self.until(lambda: one.title() != 'hay' and len(told) > 1, 60.0)
    self.assertEqual(one.title(), 'got needle')
    self.assertEqual(told, [states.RequestFailed, states.Completed])
