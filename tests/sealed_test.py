"""
SealedTest is what the tests of sealed talk are built on: it has a
certificate that signs itself, made for each test.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import shutil
import subprocess
import time
import unittest
from typing import Any, Callable

from cutienator.QtCore import QCoreApplication, QEventLoop
from cutienator.QtNetwork import QHostAddress, QSsl, QSslCertificate
from cutienator.QtNetwork import QSslConfiguration, QSslKey, QSslSocket

from tests.in_folder import InFolder

HERE = QHostAddress(QHostAddress.SpecialAddress.LocalHost)
NAME = 'charon.test'


class SealedTest(InFolder):
  """A test with a certificate, and one that waits."""

  @classmethod
  def setUpClass(cls) -> None:
    """Sockets need an application, and the certificate a program."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    if not QSslSocket.supportsSsl():
      raise unittest.SkipTest('this machine has no library Qt seals with')
    if shutil.which('openssl') is None:
      raise unittest.SkipTest("the program 'openssl' is not there")

  def until(self, isDone: Callable[[], Any]) -> None:
    """Lets Qt work until something is so."""
    end = time.monotonic() + 30
    while not isDone():
      self.assertLess(time.monotonic(), end, 'it took too long')
      QCoreApplication.processEvents(
          QEventLoop.ProcessEventsFlag.AllEvents, 10)

  def setUp(self) -> None:
    """A certificate that signs itself, and its key."""
    super().setUp()
    made = subprocess.run(
        ['openssl', 'req', '-x509', '-newkey', 'rsa:2048', '-nodes',
         '-keyout', 'key.pem', '-out', 'cert.pem', '-days', '2',
         '-subj', '/CN=' + NAME, '-addext',
         'subjectAltName=DNS:' + NAME], stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT)
    if made.returncode:
      self.skipTest(made.stdout.decode(errors='replace'))
    self.certificate = QSslCertificate(self.read('cert.pem'))
    self.assertFalse(self.certificate.isNull())
    self.key = key = QSslKey(self.read('key.pem'), QSsl.KeyAlgorithm.Rsa)
    self.assertFalse(key.isNull())
    self.assertEqual(key.length(), 2048)

  def shown(self) -> QSslConfiguration:
    """Gives the settings of the end that shows the certificate."""
    out = QSslConfiguration.defaultConfiguration()
    out.setLocalCertificate(self.certificate)
    out.setPrivateKey(self.key)
    return out

  def trusting(self) -> QSslConfiguration:
    """Gives the settings of the end that trusts it."""
    out = QSslConfiguration.defaultConfiguration()
    out.setCaCertificates([self.certificate])
    return out
