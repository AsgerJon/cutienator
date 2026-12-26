"""
TestQOcspResponse asks each function of QOcspResponse what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QOcspCertificateStatus, QOcspResponse
from cutienator.QtNetwork import QOcspRevocationReason, QSslCertificate

from tests.charon_test import CharonTest


class TestQOcspResponse(CharonTest):
  """The functions of QOcspResponse."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOcspResponse()
    self.other = QOcspResponse()

  def test_certificate_status(self) -> None:
    """What 'certificateStatus' answers."""
    one, other = self.one, self.other
    #  QOcspCertificateStatus QOcspResponse::certificateStatus() const
    self.assertAnswer(
        one.certificateStatus(), QOcspCertificateStatus.Unknown)
    self.assertAnswer(
        other.certificateStatus(), QOcspCertificateStatus.Unknown)

  def test_revocation_reason(self) -> None:
    """What 'revocationReason' answers."""
    one, other = self.one, self.other
    #  QOcspRevocationReason QOcspResponse::revocationReason() const
    self.assertAnswer(one.revocationReason(), QOcspRevocationReason.NULL)
    self.assertAnswer(other.revocationReason(), QOcspRevocationReason.NULL)

  def test_subject(self) -> None:
    """What 'subject' answers."""
    one, other = self.one, self.other
    #  QSslCertificate QOcspResponse::subject() const
    given = one.subject()
    self.assertIs(type(given), QSslCertificate)
    given = other.subject()
    self.assertIs(type(given), QSslCertificate)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOcspResponse &lhs, const QOcspResponse &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOcspResponse(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOcspResponse &lhs, const QOcspResponse &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOcspResponse(), False)

  def test_made(self) -> None:
    """What a new QOcspResponse answers."""
    one, other = self.one, self.other
    #  QOcspResponse::QOcspResponse()
    made = QOcspResponse()
    #  QOcspResponse::QOcspResponse(const QOcspResponse &other)
    made = QOcspResponse(other)
    made = QOcspResponse(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOcspResponse::swap(QOcspResponse &other)
    one.swap(other)
    other.swap(one)
