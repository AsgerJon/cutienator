"""
TestWhoIsThere has a page meet a server of this very test, which shows a
certificate nobody knows and asks for one: the program is asked both times.
By hand: Qt alone makes what it asks with. The server ends the talk as soon
as both have shown who they are.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import shutil
import socket
import ssl
import subprocess
import sys
import threading
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QUrl, Qt
from cutienator.QtNetwork import QSsl, QSslCertificate, QSslKey
from cutienator.QtWidgets import QApplication

from tests.in_folder import InFolder
from tests.kept_test import KeptTest


class TestWhoIsThere(KeptTest, InFolder):
  """QWebEngineCertificateError and QWebEngineClientCertificateSelection."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application; see 'test_pages'."""
    super().setUpClass()
    for name in ('QtWebEngineWidgets', 'QtWebEngineCore'):
      if name not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % name)
    if shutil.which('openssl') is None:
      raise SkipTest("the program 'openssl' is not there")
    os.environ.setdefault('QTWEBENGINE_DISABLE_SANDBOX', '1')
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu')
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      QCoreApplication.setAttribute(
          Qt.ApplicationAttribute.AA_ShareOpenGLContexts)
      cls.app = QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('a web view needs a QApplication')

  def setUp(self) -> None:
    """Two certificates that sign themselves, and the server."""
    super().setUp()
    for name in ('server', 'client'):
      subprocess.run(
          ['openssl', 'req', '-x509', '-newkey', 'rsa:2048', '-nodes',
           '-keyout', name + '.key', '-out', name + '.pem', '-days', '2',
           '-subj', '/CN=%s.test' % name], stdout=subprocess.PIPE,
          stderr=subprocess.STDOUT, check=True)
    self.met = []  # type: List[Any]
    self.context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    self.context.load_cert_chain('server.pem', 'server.key')
    self.context.load_verify_locations('client.pem')
    self.context.verify_mode = ssl.CERT_OPTIONAL
    self.gate = socket.socket()
    self.gate.bind(('127.0.0.1', 0))
    self.gate.listen(8)
    self.gate.settimeout(.2)
    self.address = QUrl(
        'https://127.0.0.1:%d/' % self.gate.getsockname()[1])
    self.isOver = threading.Event()
    self.keeper = threading.Thread(target=self.keep)
    self.keeper.start()
    self.addCleanup(self.end)

  def keep(self) -> None:
    """Meets all that come, notes whom they show, and lets them go."""
    while not self.isOver.is_set():
      try:
        one, _ = self.gate.accept()
      except socket.timeout:
        continue
      one.settimeout(20.)
      try:
        with self.context.wrap_socket(one, server_side=True) as sealed:
          #  The other end has shown itself once it says something.
          sealed.recv(1)
          self.met.append(sealed.getpeercert())
      except (OSError, ssl.SSLError):
        one.close()

  def end(self) -> None:
    """Closes the server."""
    self.isOver.set()
    self.keeper.join(30.)
    self.gate.close()

  def page(self) -> Any:
    """Gives a page with a profile of its own, whose end is noted."""
    from cutienator.QtWebEngineCore import QWebEnginePage
    from cutienator.QtWebEngineCore import QWebEngineProfile
    self.profile = QWebEngineProfile()
    self.own = QSslCertificate(self.read('client.pem'))
    self.profile.clientCertificateStore().add(self.own, QSslKey(
        self.read('client.key'), QSsl.KeyAlgorithm.Rsa))
    one, self.done = QWebEnginePage(self.profile), []
    one.loadFinished.connect(self.done.append)
    return one

  def test_not_known(self) -> None:
    """The program does not trust the server, and nobody is met."""
    from cutienator.QtWebEngineCore import QWebEngineCertificateError
    one, asked = self.page(), []

    def refuse(error: Any) -> None:
      """Notes what is wrong, and says no."""
      asked.append((error.url(), error.type(), error.isOverridable(),
                    [*error.certificateChain()]))
      if len(asked) == 1:
        #  A program may tell of it once more.
        one.certificateError.emit(error)
        error.rejectCertificate()

    one.certificateError.connect(refuse)
    one.load(self.address)
    self.until(lambda: self.done, 60.0)
    self.assertEqual(self.done, [False])
    self.assertEqual(len(asked), 2)
    self.assertEqual(asked[0], asked[1])
    self.assertEqual(asked[0][0], self.address)
    #  Of all that is wrong with it Chromium names the worst.
    self.assertEqual(
        asked[0][1],
        QWebEngineCertificateError.Type.CertificateAuthorityInvalid)
    self.assertTrue(asked[0][2])
    self.assertEqual(
        asked[0][3], [QSslCertificate(self.read('server.pem'))])
    self.assertEqual(self.met, [])

  def chosen(self, choose: Any) -> Any:
    """Has the program trust the server and choose whom to show, and gives
    whom the server met and what was chosen from."""
    from cutienator.QtWebEngineCore import (
        QWebEngineClientCertificateSelection)
    one, asked = self.page(), []
    one.certificateError.connect(lambda error: error.acceptCertificate())

    def look(them: Any) -> None:
      """Notes who may be shown, and chooses."""
      copy = QWebEngineClientCertificateSelection(them)
      asked.append((copy.host(), [*copy.certificates()]))
      if len(asked) == 1:
        one.selectClientCertificate.emit(them)
        choose(them)

    one.selectClientCertificate.connect(look)
    one.load(self.address)
    self.until(lambda: self.met and asked, 60.0)
    self.assertEqual(asked[0], asked[1])
    self.assertEqual(asked[0][0].host(), '127.0.0.1')
    self.assertEqual(asked[0][0].port(), self.address.port())
    self.assertEqual(asked[0][1], [self.own])
    return self.met[-1]

  def test_shown(self) -> None:
    """The server meets the one that was chosen."""
    met = self.chosen(lambda them: them.select(them.certificates()[0]))
    self.assertEqual(met['subject'], ((('commonName', 'client.test'),),))

  def test_none_shown(self) -> None:
    """The server is told of nobody. As long as a program holds what it
    chooses from the page waits, and so it is the choice that ends it."""
    from cutienator.QtWebEngineCore import (
        QWebEngineClientCertificateSelection)
    held = []  # type: List[Any]

    def choose(them: Any) -> None:
      """Chooses nobody, and holds it."""
      held.append(QWebEngineClientCertificateSelection(them))
      them.selectNone()

    self.assertFalse(self.chosen(choose))
    self.assertEqual(len(held), 1)
