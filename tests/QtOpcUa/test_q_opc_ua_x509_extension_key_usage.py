"""
TestQOpcUaX509ExtensionKeyUsage asks each function of
QOpcUaX509ExtensionKeyUsage what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaX509ExtensionKeyUsage

from tests.charon_test import CharonTest


class TestQOpcUaX509ExtensionKeyUsage(CharonTest):
  """The functions of QOpcUaX509ExtensionKeyUsage."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaX509ExtensionKeyUsage()
    self.other = QOpcUaX509ExtensionKeyUsage()

  def test_key_usage(self) -> None:
    """What 'keyUsage' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaX509ExtensionKeyUsage::keyUsage(KeyUsage a0) const
    self.assertAnswer(
        one.keyUsage(QOpcUaX509ExtensionKeyUsage.KeyUsage.NonRepudiation),
        False)
    self.assertAnswer(
        other.keyUsage(QOpcUaX509ExtensionKeyUsage.KeyUsage.DecipherOnly),
        False)
    self.assertAnswer(
        one.keyUsage(
            QOpcUaX509ExtensionKeyUsage.KeyUsage.CertificateSigning),
        False)
    self.assertAnswer(
        other.keyUsage(
            QOpcUaX509ExtensionKeyUsage.KeyUsage.DataEncipherment),
        False)

  def test_set_key_usage(self) -> None:
    """What 'setKeyUsage' answers."""
    one, other = self.one, self.other
    #  void QOpcUaX509ExtensionKeyUsage::setKeyUsage(KeyUsage keyUsage, bool
    #      enable)
    one.setKeyUsage(
        QOpcUaX509ExtensionKeyUsage.KeyUsage.NonRepudiation, True)
    other.setKeyUsage(
        QOpcUaX509ExtensionKeyUsage.KeyUsage.DecipherOnly, False)
    one.setKeyUsage(QOpcUaX509ExtensionKeyUsage.KeyUsage.NonRepudiation)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaX509ExtensionKeyUsage::operator==(const
    #      QOpcUaX509ExtensionKeyUsage &rhs) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaX509ExtensionKeyUsage(), True)

  def test_made(self) -> None:
    """What a new QOpcUaX509ExtensionKeyUsage answers."""
    one, other = self.one, self.other
    #  QOpcUaX509ExtensionKeyUsage::QOpcUaX509ExtensionKeyUsage()
    made = QOpcUaX509ExtensionKeyUsage()
    #  QOpcUaX509ExtensionKeyUsage::QOpcUaX509ExtensionKeyUsage(const
    #      QOpcUaX509ExtensionKeyUsage &a0)
    made = QOpcUaX509ExtensionKeyUsage(other)
    made = QOpcUaX509ExtensionKeyUsage(one)
