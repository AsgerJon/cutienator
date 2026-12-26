"""
TestQSslCertificateExtension asks each function of QSslCertificateExtension
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtNetwork import QSslCertificateExtension

from tests.charon_test import CharonTest


class TestQSslCertificateExtension(CharonTest):
  """The functions of QSslCertificateExtension."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSslCertificateExtension()
    self.other = QSslCertificateExtension()

  def test_oid(self) -> None:
    """What 'oid' answers."""
    one, other = self.one, self.other
    #  QString QSslCertificateExtension::oid() const
    self.assertAnswer(one.oid(), '')
    self.assertAnswer(other.oid(), '')

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QSslCertificateExtension::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QSslCertificateExtension::value() const
    self.assertAnswer(one.value(), QVariant())
    self.assertAnswer(other.value(), QVariant())

  def test_is_critical(self) -> None:
    """What 'isCritical' answers."""
    one, other = self.one, self.other
    #  bool QSslCertificateExtension::isCritical() const
    self.assertAnswer(one.isCritical(), False)
    self.assertAnswer(other.isCritical(), False)

  def test_is_supported(self) -> None:
    """What 'isSupported' answers."""
    one, other = self.one, self.other
    #  bool QSslCertificateExtension::isSupported() const
    self.assertAnswer(one.isSupported(), False)
    self.assertAnswer(other.isSupported(), False)

  def test_made(self) -> None:
    """What a new QSslCertificateExtension answers."""
    one, other = self.one, self.other
    #  QSslCertificateExtension::QSslCertificateExtension()
    made = QSslCertificateExtension()
    #  QSslCertificateExtension::QSslCertificateExtension(const
    #      QSslCertificateExtension &other)
    made = QSslCertificateExtension(other)
    made = QSslCertificateExtension(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QSslCertificateExtension::swap(QSslCertificateExtension &other)
    one.swap(other)
    other.swap(one)
