"""
TestQOpcUaX509ExtensionExtendedKeyUsage asks each function of
QOpcUaX509ExtensionExtendedKeyUsage what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaX509ExtensionExtendedKeyUsage

from tests.charon_test import CharonTest


class TestQOpcUaX509ExtensionExtendedKeyUsage(CharonTest):
  """The functions of QOpcUaX509ExtensionExtendedKeyUsage."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaX509ExtensionExtendedKeyUsage()
    self.other = QOpcUaX509ExtensionExtendedKeyUsage()

  def test_key_usage(self) -> None:
    """What 'keyUsage' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaX509ExtensionExtendedKeyUsage::keyUsage(KeyUsage a0) const
    self.assertAnswer(
        one.keyUsage(
            QOpcUaX509ExtensionExtendedKeyUsage.KeyUsage
            .TlsWebClientAuthentication),
        False)
    self.assertAnswer(
        other.keyUsage(
            QOpcUaX509ExtensionExtendedKeyUsage.KeyUsage.EmailProtection),
        False)
    self.assertAnswer(
        one.keyUsage(
            QOpcUaX509ExtensionExtendedKeyUsage.KeyUsage.SignExecutableCode),
        False)
    self.assertAnswer(
        other.keyUsage(
            QOpcUaX509ExtensionExtendedKeyUsage.KeyUsage
            .TlsWebClientAuthentication),
        False)

  def test_set_key_usage(self) -> None:
    """What 'setKeyUsage' answers."""
    one, other = self.one, self.other
    #  void QOpcUaX509ExtensionExtendedKeyUsage::setKeyUsage(KeyUsage
    #      keyUsage, bool enable)
    one.setKeyUsage(
        QOpcUaX509ExtensionExtendedKeyUsage.KeyUsage
        .TlsWebClientAuthentication,
        True)
    other.setKeyUsage(
        QOpcUaX509ExtensionExtendedKeyUsage.KeyUsage.EmailProtection, False)
    one.setKeyUsage(
        QOpcUaX509ExtensionExtendedKeyUsage.KeyUsage
        .TlsWebClientAuthentication)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaX509ExtensionExtendedKeyUsage::operator==(const
    #      QOpcUaX509ExtensionExtendedKeyUsage &rhs) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaX509ExtensionExtendedKeyUsage(), True)

  def test_made(self) -> None:
    """What a new QOpcUaX509ExtensionExtendedKeyUsage answers."""
    one, other = self.one, self.other
    #  QOpcUaX509ExtensionExtendedKeyUsage::QOpcUaX509ExtensionExtendedKeyUsa
    #      ge()
    made = QOpcUaX509ExtensionExtendedKeyUsage()
    #  QOpcUaX509ExtensionExtendedKeyUsage::QOpcUaX509ExtensionExtendedKeyUsa
    #      ge(const QOpcUaX509ExtensionExtendedKeyUsage &a0)
    made = QOpcUaX509ExtensionExtendedKeyUsage(other)
    made = QOpcUaX509ExtensionExtendedKeyUsage(one)
