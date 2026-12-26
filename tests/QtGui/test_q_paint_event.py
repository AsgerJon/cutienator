"""
TestQPaintEvent asks each function of QPaintEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRect
from cutienator.QtGui import QGuiApplication, QPaintEvent, QRegion

from tests.charon_test import CharonTest


class TestQPaintEvent(CharonTest):
  """The functions of QPaintEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPaintEvent(QRect(1, 2, 30, 20))
    self.other = QPaintEvent(QRect(0, 0, 5, 4))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QPaintEvent *QPaintEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  const QRect &QPaintEvent::rect() const
    self.assertAnswer(one.rect(), QRect(1, 2, 30, 20))
    self.assertAnswer(other.rect(), QRect(0, 0, 5, 4))

  def test_region(self) -> None:
    """What 'region' answers."""
    one, other = self.one, self.other
    #  const QRegion &QPaintEvent::region() const
    self.assertAnswer(one.region(), QRegion(QRect(1, 2, 30, 20)))
    self.assertAnswer(other.region(), QRegion(QRect(0, 0, 5, 4)))

  def test_made(self) -> None:
    """What a new QPaintEvent answers."""
    one, other = self.one, self.other
    #  QPaintEvent::QPaintEvent(const QPaintEvent &a0)
    made = QPaintEvent(other)
    self.assertAnswer(made.rect(), QRect(0, 0, 5, 4))
    self.assertAnswer(made.region(), QRegion(QRect(0, 0, 5, 4)))
    made = QPaintEvent(one)
    #  QPaintEvent::QPaintEvent(const QRegion &paintRegion)
    made = QPaintEvent(QRegion(QRect(2, 3, 40, 30)))
    self.assertAnswer(made.rect(), QRect(2, 3, 40, 30))
    self.assertAnswer(made.region(), QRegion(QRect(2, 3, 40, 30)))
    made = QPaintEvent(QRegion(QRect(-5, 10, 25, 15)))
    self.assertAnswer(made.rect(), QRect(-5, 10, 25, 15))
    self.assertAnswer(made.region(), QRegion(QRect(-5, 10, 25, 15)))
    #  QPaintEvent::QPaintEvent(const QRect &paintRect)
    made = QPaintEvent(QRect(2, 3, 40, 30))
    self.assertAnswer(made.rect(), QRect(2, 3, 40, 30))
    self.assertAnswer(made.region(), QRegion(QRect(2, 3, 40, 30)))
    made = QPaintEvent(QRect(-5, 10, 25, 15))
    self.assertAnswer(made.rect(), QRect(-5, 10, 25, 15))
    self.assertAnswer(made.region(), QRegion(QRect(-5, 10, 25, 15)))

class TestQPaintEventOfQt(TestQPaintEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
