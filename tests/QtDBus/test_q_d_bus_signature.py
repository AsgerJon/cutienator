"""
TestQDBusSignature asks each function of QDBusSignature what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLatin1String
from cutienator.QtDBus import QDBusSignature

from tests.charon_test import CharonTest


class TestQDBusSignature(CharonTest):
  """The functions of QDBusSignature."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDBusSignature('Hello World')
    self.other = QDBusSignature()

  def test_signature(self) -> None:
    """What 'signature' answers."""
    one, other = self.one, self.other
    #  QString QDBusSignature::signature() const
    self.assertAnswer(one.signature(), '')
    self.assertAnswer(other.signature(), '')

  def test_set_signature(self) -> None:
    """What 'setSignature' answers."""
    one, other = self.one, self.other
    #  void QDBusSignature::setSignature(const QString &signature)
    one.setSignature('Hello World')
    other.setSignature('abcdefgh')

  def test_made(self) -> None:
    """What a new QDBusSignature answers."""
    one, other = self.one, self.other
    #  QDBusSignature::QDBusSignature()
    made = QDBusSignature()
    #  QDBusSignature::QDBusSignature(const char *signature)
    made = QDBusSignature('Hello World')
    made = QDBusSignature('abcdefgh')
    #  QDBusSignature::QDBusSignature(QLatin1StringView signature)
    made = QDBusSignature(QLatin1String('Hello World'))
    made = QDBusSignature(QLatin1String('abcdefgh'))
    #  QDBusSignature::QDBusSignature(const QDBusSignature &other)
    made = QDBusSignature(other)
    made = QDBusSignature(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QDBusSignature::swap(QDBusSignature &other)
    one.swap(other)
    other.swap(one)
