"""
TestQRandomGenerator asks each function of QRandomGenerator what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRandomGenerator

from tests.charon_test import CharonTest


class TestQRandomGenerator(CharonTest):
  """The functions of QRandomGenerator."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRandomGenerator(2)
    self.other = QRandomGenerator()

  def test_min(self) -> None:
    """What 'min' answers."""
    #  result_type QRandomGenerator::min()
    self.assertAnswer(QRandomGenerator.min(), 0)

  def test_max(self) -> None:
    """What 'max' answers."""
    #  result_type QRandomGenerator::max()
    self.assertAnswer(QRandomGenerator.max(), 4294967295)

  def test_system(self) -> None:
    """What 'system' answers."""
    #  QRandomGenerator *QRandomGenerator::system()
    self.assertIsNotNone(QRandomGenerator.system())

  def test_global(self) -> None:
    """What 'global_' answers."""
    #  QRandomGenerator *QRandomGenerator::global()
    self.assertIsNotNone(QRandomGenerator.global_())

  def test_securely_seeded(self) -> None:
    """What 'securelySeeded' answers."""
    #  QRandomGenerator QRandomGenerator::securelySeeded()
    given = QRandomGenerator.securelySeeded()
    self.assertIs(type(given), QRandomGenerator)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QRandomGenerator &rng1, const QRandomGenerator
    #      &rng2)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QRandomGenerator(2), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QRandomGenerator &rng1, const QRandomGenerator
    #      &rng2)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QRandomGenerator(2), True)

  def test_call(self) -> None:
    """What 'operator()' answers."""
    one, other = self.one, self.other
    #  result_type QRandomGenerator::operator()()
    self.assertAnswer(one(), 2644442872)
    self.assertAnswer(other(), 853323747)

  def test_made(self) -> None:
    """What a new QRandomGenerator answers."""
    one, other = self.one, self.other
    #  QRandomGenerator::QRandomGenerator(quint32 seedValue)
    made = QRandomGenerator(2)
    made = QRandomGenerator(3)
    made = QRandomGenerator()
    #  QRandomGenerator::QRandomGenerator(const QRandomGenerator &other)
    made = QRandomGenerator(other)
    made = QRandomGenerator(one)

  def test_generate(self) -> None:
    """What 'generate' answers."""
    one, other = self.one, self.other
    #  quint32 QRandomGenerator::generate()
    self.assertAnswer(one.generate(), 2644442872)
    self.assertAnswer(other.generate(), 853323747)

  def test_generate64(self) -> None:
    """What 'generate64' answers."""
    one, other = self.one, self.other
    #  quint64 QRandomGenerator::generate64()
    self.assertAnswer(one.generate64(), 12851515426225454840)
    self.assertAnswer(other.generate64(), 10292256597293707235)

  def test_generate_double(self) -> None:
    """What 'generateDouble' answers."""
    one, other = self.one, self.other
    #  double QRandomGenerator::generateDouble()
    self.assertAnswer(one.generateDouble(), 0.6966820472422305)
    self.assertAnswer(other.generateDouble(), 0.557944348128205)

  def test_bounded(self) -> None:
    """What 'bounded' answers."""
    one, other = self.one, self.other
    #  double QRandomGenerator::bounded(double highest)
    self.assertAnswer(one.bounded(1.5), 1.0450230708633457)
    self.assertAnswer(other.bounded(0.25), 0.13948608703205126)
    #  quint32 QRandomGenerator::bounded(quint32 highest)
    self.assertAnswer(one.bounded(2), 1)
    self.assertAnswer(other.bounded(3), 2)
    #  quint32 QRandomGenerator::bounded(quint32 lowest, quint32 highest)
    self.assertAnswer(one.bounded(2, 3), 2)
    self.assertAnswer(other.bounded(3, 5), 4)

  def test_seed(self) -> None:
    """What 'seed' answers."""
    one, other = self.one, self.other
    #  void QRandomGenerator::seed(quint32 s)
    one.seed(2)
    other.seed(3)
    one.seed()

  def test_discard(self) -> None:
    """What 'discard' answers."""
    one, other = self.one, self.other
    #  void QRandomGenerator::discard(unsigned long long z)
    one.discard(2)
    other.discard(3)
