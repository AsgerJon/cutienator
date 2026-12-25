"""
TestQRandomGenerator64 asks each function of QRandomGenerator64 what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRandomGenerator, QRandomGenerator64

from tests.charon_test import CharonTest


class TestQRandomGenerator64(CharonTest):
  """The functions of QRandomGenerator64."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRandomGenerator64(2)
    self.other = QRandomGenerator64()

  def test_min(self) -> None:
    """What 'min' answers."""
    #  result_type QRandomGenerator64::min()
    self.assertAnswer(QRandomGenerator64.min(), 0)

  def test_max(self) -> None:
    """What 'max' answers."""
    #  result_type QRandomGenerator64::max()
    self.assertAnswer(QRandomGenerator64.max(), 18446744073709551615)

  def test_system(self) -> None:
    """What 'system' answers."""
    #  QRandomGenerator64 *QRandomGenerator64::system()
    self.assertIsNotNone(QRandomGenerator64.system())

  def test_global(self) -> None:
    """What 'global_' answers."""
    #  QRandomGenerator64 *QRandomGenerator64::global()
    self.assertIsNotNone(QRandomGenerator64.global_())

  def test_securely_seeded(self) -> None:
    """What 'securelySeeded' answers."""
    #  QRandomGenerator64 QRandomGenerator64::securelySeeded()
    given = QRandomGenerator64.securelySeeded()
    self.assertIs(type(given), QRandomGenerator64)

  def test_call(self) -> None:
    """What 'operator()' answers."""
    one, other = self.one, self.other
    #  result_type QRandomGenerator64::operator()()
    self.assertAnswer(one(), 12851515426225454840)
    self.assertAnswer(other(), 10292256597293707235)

  def test_made(self) -> None:
    """What a new QRandomGenerator64 answers."""
    one, other = self.one, self.other
    #  QRandomGenerator64::QRandomGenerator64(quint32 seedValue)
    made = QRandomGenerator64(2)
    made = QRandomGenerator64(3)
    made = QRandomGenerator64()
    #  QRandomGenerator64::QRandomGenerator64(const QRandomGenerator64
    #      &other)
    made = QRandomGenerator64(other)
    made = QRandomGenerator64(one)
    #  QRandomGenerator64::QRandomGenerator64(const QRandomGenerator &other)
    made = QRandomGenerator64(QRandomGenerator(2))
    made = QRandomGenerator64(QRandomGenerator())

  def test_generate(self) -> None:
    """What 'generate' answers."""
    one, other = self.one, self.other
    #  quint64 QRandomGenerator64::generate()
    self.assertAnswer(one.generate(), 12851515426225454840)
    self.assertAnswer(other.generate(), 10292256597293707235)

  def test_discard(self) -> None:
    """What 'discard' answers."""
    one, other = self.one, self.other
    #  void QRandomGenerator64::discard(unsigned long long z)
    one.discard(2)
    other.discard(3)
