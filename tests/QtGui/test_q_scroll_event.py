"""
TestQScrollEvent asks each function of QScrollEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF
from cutienator.QtGui import QGuiApplication, QScrollEvent

from tests.charon_test import CharonTest


class TestQScrollEvent(CharonTest):
  """The functions of QScrollEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScrollEvent(
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QScrollEvent.ScrollState.ScrollUpdated)
    self.other = QScrollEvent(
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QScrollEvent.ScrollState.ScrollFinished)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QScrollEvent *QScrollEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_content_pos(self) -> None:
    """What 'contentPos' answers."""
    one, other = self.one, self.other
    #  QPointF QScrollEvent::contentPos() const
    self.assertAnswer(one.contentPos(), QPointF(1.5, -2.0))
    self.assertAnswer(other.contentPos(), QPointF(-0.75, 3.25))

  def test_overshoot_distance(self) -> None:
    """What 'overshootDistance' answers."""
    one, other = self.one, self.other
    #  QPointF QScrollEvent::overshootDistance() const
    self.assertAnswer(one.overshootDistance(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.overshootDistance(), QPointF(4.0, 0.5))

  def test_scroll_state(self) -> None:
    """What 'scrollState' answers."""
    one, other = self.one, self.other
    #  ScrollState QScrollEvent::scrollState() const
    self.assertAnswer(
        one.scrollState(), QScrollEvent.ScrollState.ScrollUpdated)
    self.assertAnswer(
        other.scrollState(), QScrollEvent.ScrollState.ScrollFinished)

  def test_made(self) -> None:
    """What a new QScrollEvent answers."""
    one, other = self.one, self.other
    #  QScrollEvent::QScrollEvent(const QScrollEvent &a0)
    made = QScrollEvent(other)
    self.assertAnswer(made.contentPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.overshootDistance(), QPointF(4.0, 0.5))
    self.assertAnswer(
        made.scrollState(), QScrollEvent.ScrollState.ScrollFinished)
    made = QScrollEvent(one)
    #  QScrollEvent::QScrollEvent(const QPointF &contentPos, const QPointF
    #      &overshoot, ScrollState scrollState)
    made = QScrollEvent(
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QScrollEvent.ScrollState.ScrollUpdated)
    made = QScrollEvent(
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QScrollEvent.ScrollState.ScrollFinished)
    self.assertAnswer(made.contentPos(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.overshootDistance(), QPointF(4.0, 0.5))
    self.assertAnswer(
        made.scrollState(), QScrollEvent.ScrollState.ScrollFinished)

class TestQScrollEventOfQt(TestQScrollEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
