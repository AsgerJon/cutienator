"""
TestQLightReading asks each function of QLightReading what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSensors import QLightReading

from tests.charon_test import CharonTest


class TestQLightReading(CharonTest):
  """The functions of QLightReading."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLightReading()
    self.other = QLightReading()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QLightReading::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QLightReading.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QLightReading.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLightReading.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QLightReading.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QLightReading::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_lux(self) -> None:
    """What 'lux' answers."""
    one, other = self.one, self.other
    #  qreal QLightReading::lux() const
    self.assertAnswer(one.lux(), 0.0)
    self.assertAnswer(other.lux(), 0.0)

  def test_set_lux(self) -> None:
    """What 'setLux' answers."""
    one, other = self.one, self.other
    #  void QLightReading::setLux(qreal lux)
    one.setLux(1.5)
    self.assertAnswer(one.lux(), 1.5)
    other.setLux(0.25)
    self.assertAnswer(other.lux(), 0.25)

  def test_made(self) -> None:
    """What a new QLightReading answers."""
    #  QLightReading::QLightReading(QObject *parent)
    parent = QObject()
    made = QLightReading(parent)
    parent2 = QObject()
    made = QLightReading(parent2)
    made = QLightReading()

class TestQLightReadingOfQt(TestQLightReading):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
