"""
TestQWebEngineCertificateError asks each function of
QWebEngineCertificateError what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineCertificateError

from tests.charon_test import CharonTest


class TestQWebEngineCertificateError(CharonTest):
  """The functions of QWebEngineCertificateError."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineCertificateError()
    self.other = QWebEngineCertificateError()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QWebEngineCertificateError::type() const
    self.assertAnswer(one.type(), QWebEngineCertificateError.Type.Ok)
    self.assertAnswer(other.type(), QWebEngineCertificateError.Type.Ok)

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEngineCertificateError::url() const
    self.assertAnswer(one.url(), QUrl())
    self.assertAnswer(other.url(), QUrl())

  def test_is_overridable(self) -> None:
    """What 'isOverridable' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineCertificateError::isOverridable() const
    self.assertAnswer(one.isOverridable(), False)
    self.assertAnswer(other.isOverridable(), False)

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineCertificateError::description() const
    self.assertAnswer(one.description(), '')
    self.assertAnswer(other.description(), '')

  def test_is_main_frame(self) -> None:
    """What 'isMainFrame' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineCertificateError::isMainFrame() const
    self.assertAnswer(one.isMainFrame(), False)
    self.assertAnswer(other.isMainFrame(), False)

  def test_certificate_chain(self) -> None:
    """What 'certificateChain' answers."""
    one, other = self.one, self.other
    #  QList<QSslCertificate> QWebEngineCertificateError::certificateChain()
    #      const
    self.assertEqual(len(one.certificateChain()), 0)
    self.assertEqual(len(other.certificateChain()), 0)

  def test_made(self) -> None:
    """What a new QWebEngineCertificateError answers."""
    one, other = self.one, self.other
    #  QWebEngineCertificateError::QWebEngineCertificateError()
    made = QWebEngineCertificateError()
    #  QWebEngineCertificateError::QWebEngineCertificateError(const
    #      QWebEngineCertificateError &other)
    made = QWebEngineCertificateError(other)
    made = QWebEngineCertificateError(one)

  def test_defer(self) -> None:
    """What 'defer' answers."""
    one, other = self.one, self.other
    #  void QWebEngineCertificateError::defer()
    one.defer()
    other.defer()

  def test_reject_certificate(self) -> None:
    """What 'rejectCertificate' answers."""
    one, other = self.one, self.other
    #  void QWebEngineCertificateError::rejectCertificate()
    one.rejectCertificate()
    other.rejectCertificate()

  def test_accept_certificate(self) -> None:
    """What 'acceptCertificate' answers."""
    one, other = self.one, self.other
    #  void QWebEngineCertificateError::acceptCertificate()
    one.acceptCertificate()
    other.acceptCertificate()
