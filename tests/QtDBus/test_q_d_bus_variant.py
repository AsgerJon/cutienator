"""
TestQDBusVariant asks each function of QDBusVariant what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtDBus import QDBusVariant

from tests.charon_test import CharonTest


class TestQDBusVariant(CharonTest):
  """The functions of QDBusVariant."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDBusVariant(QVariant(5))
    self.other = QDBusVariant()

  def test_variant(self) -> None:
    """What 'variant' answers."""
    one, other = self.one, self.other
    #  QVariant QDBusVariant::variant() const
    self.assertAnswer(one.variant(), QVariant(5))
    self.assertAnswer(other.variant(), QVariant())

  def test_set_variant(self) -> None:
    """What 'setVariant' answers."""
    one, other = self.one, self.other
    #  void QDBusVariant::setVariant(const QVariant &variant)
    one.setVariant(QVariant(5))
    other.setVariant(QVariant('12'))
    self.assertAnswer(other.variant(), QVariant('12'))

  def test_made(self) -> None:
    """What a new QDBusVariant answers."""
    one, other = self.one, self.other
    #  QDBusVariant::QDBusVariant()
    made = QDBusVariant()
    self.assertAnswer(made.variant(), QVariant())
    #  QDBusVariant::QDBusVariant(const QVariant &variant)
    made = QDBusVariant(QVariant(5))
    made = QDBusVariant(QVariant('12'))
    self.assertAnswer(made.variant(), QVariant('12'))
    #  QDBusVariant::QDBusVariant(const QDBusVariant &other)
    made = QDBusVariant(other)
    self.assertAnswer(made.variant(), QVariant())
    made = QDBusVariant(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QDBusVariant::swap(QDBusVariant &other)
    one.swap(other)
    self.assertAnswer(one.variant(), QVariant())
    other.swap(one)
