"""
TestQOpcUaX509CertificateSigningRequest asks each function of
QOpcUaX509CertificateSigningRequest what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaX509CertificateSigningRequest
from cutienator.QtOpcUa import QOpcUaX509DistinguishedName

from tests.charon_test import CharonTest


class TestQOpcUaX509CertificateSigningRequest(CharonTest):
  """The functions of QOpcUaX509CertificateSigningRequest."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaX509CertificateSigningRequest()
    self.other = QOpcUaX509CertificateSigningRequest()

  def test_message_digest(self) -> None:
    """What 'messageDigest' answers."""
    one, other = self.one, self.other
    #  MessageDigest QOpcUaX509CertificateSigningRequest::messageDigest()
    #      const
    self.assertAnswer(
        one.messageDigest(),
        QOpcUaX509CertificateSigningRequest.MessageDigest.SHA256)
    self.assertAnswer(
        other.messageDigest(),
        QOpcUaX509CertificateSigningRequest.MessageDigest.SHA256)

  def test_encoding(self) -> None:
    """What 'encoding' answers."""
    one, other = self.one, self.other
    #  Encoding QOpcUaX509CertificateSigningRequest::encoding() const
    self.assertAnswer(
        one.encoding(), QOpcUaX509CertificateSigningRequest.Encoding.PEM)
    self.assertAnswer(
        other.encoding(), QOpcUaX509CertificateSigningRequest.Encoding.PEM)

  def test_subject(self) -> None:
    """What 'subject' answers."""
    one, other = self.one, self.other
    #  const QOpcUaX509DistinguishedName
    #      &QOpcUaX509CertificateSigningRequest::subject() const
    given = one.subject()
    self.assertIs(type(given), QOpcUaX509DistinguishedName)
    given = other.subject()
    self.assertIs(type(given), QOpcUaX509DistinguishedName)

  def test_set_message_digest(self) -> None:
    """What 'setMessageDigest' answers."""
    one, other = self.one, self.other
    #  void QOpcUaX509CertificateSigningRequest::setMessageDigest(
    #      MessageDigest digest)
    one.setMessageDigest(
        QOpcUaX509CertificateSigningRequest.MessageDigest(3))
    self.assertAnswer(
        one.messageDigest(),
        QOpcUaX509CertificateSigningRequest.MessageDigest(3))
    other.setMessageDigest(
        QOpcUaX509CertificateSigningRequest.MessageDigest(5))
    self.assertAnswer(
        other.messageDigest(),
        QOpcUaX509CertificateSigningRequest.MessageDigest(5))

  def test_set_encoding(self) -> None:
    """What 'setEncoding' answers."""
    one, other = self.one, self.other
    #  void QOpcUaX509CertificateSigningRequest::setEncoding(Encoding
    #      encoding)
    one.setEncoding(QOpcUaX509CertificateSigningRequest.Encoding.DER)
    self.assertAnswer(
        one.encoding(), QOpcUaX509CertificateSigningRequest.Encoding.DER)
    other.setEncoding(QOpcUaX509CertificateSigningRequest.Encoding.DER)
    self.assertAnswer(
        other.encoding(), QOpcUaX509CertificateSigningRequest.Encoding.DER)

  def test_set_subject(self) -> None:
    """What 'setSubject' answers."""
    one, other = self.one, self.other
    #  void QOpcUaX509CertificateSigningRequest::setSubject(const
    #      QOpcUaX509DistinguishedName &subject)
    one.setSubject(QOpcUaX509DistinguishedName())
    other.setSubject(QOpcUaX509DistinguishedName())

  def test_made(self) -> None:
    """What a new QOpcUaX509CertificateSigningRequest answers."""
    #  QOpcUaX509CertificateSigningRequest::QOpcUaX509CertificateSigningReque
    #      st()
    made = QOpcUaX509CertificateSigningRequest()
