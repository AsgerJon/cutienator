"""
TestQScrollPrepareEvent asks each function of QScrollPrepareEvent what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF, QRectF, QSizeF
from cutienator.QtGui import QGuiApplication, QScrollPrepareEvent

from tests.charon_test import CharonTest


class TestQScrollPrepareEvent(CharonTest):
  """The functions of QScrollPrepareEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScrollPrepareEvent(QPointF(1.5, -2.0))
    self.other = QScrollPrepareEvent(QPointF(-0.75, 3.25))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QScrollPrepareEvent *QScrollPrepareEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_start_pos(self) -> None:
    """What 'startPos' answers."""
    one, other = self.one, self.other
    #  QPointF QScrollPrepareEvent::startPos() const
    self.assertAnswer(one.startPos(), QPointF(1.5, -2.0))
    self.assertAnswer(other.startPos(), QPointF(-0.75, 3.25))

  def test_viewport_size(self) -> None:
    """What 'viewportSize' answers."""
    one, other = self.one, self.other
    #  QSizeF QScrollPrepareEvent::viewportSize() const
    self.assertAnswer(one.viewportSize(), QSizeF(-1.0, -1.0))
    self.assertAnswer(other.viewportSize(), QSizeF(-1.0, -1.0))

  def test_content_pos_range(self) -> None:
    """What 'contentPosRange' answers."""
    one, other = self.one, self.other
    #  QRectF QScrollPrepareEvent::contentPosRange() const
    self.assertAnswer(one.contentPosRange(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.contentPosRange(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_content_pos(self) -> None:
    """What 'contentPos' answers."""
    one, other = self.one, self.other
    #  QPointF QScrollPrepareEvent::contentPos() const
    self.assertAnswer(one.contentPos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.contentPos(), QPointF(0.0, 0.0))

  def test_set_viewport_size(self) -> None:
    """What 'setViewportSize' answers."""
    one, other = self.one, self.other
    #  void QScrollPrepareEvent::setViewportSize(const QSizeF &size)
    one.setViewportSize(QSizeF(2.5, 4.0))
    self.assertAnswer(one.viewportSize(), QSizeF(2.5, 4.0))
    other.setViewportSize(QSizeF(6.25, 1.5))
    self.assertAnswer(other.viewportSize(), QSizeF(6.25, 1.5))

  def test_set_content_pos_range(self) -> None:
    """What 'setContentPosRange' answers."""
    one, other = self.one, self.other
    #  void QScrollPrepareEvent::setContentPosRange(const QRectF &rect)
    one.setContentPosRange(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.contentPosRange(), QRectF(1.5, 2.0, 40.0, 30.5))
    other.setContentPosRange(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(
        other.contentPosRange(), QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_set_content_pos(self) -> None:
    """What 'setContentPos' answers."""
    one, other = self.one, self.other
    #  void QScrollPrepareEvent::setContentPos(const QPointF &pos)
    one.setContentPos(QPointF(1.5, -2.0))
    self.assertAnswer(one.contentPos(), QPointF(1.5, -2.0))
    other.setContentPos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.contentPos(), QPointF(-0.75, 3.25))

  def test_made(self) -> None:
    """What a new QScrollPrepareEvent answers."""
    one, other = self.one, self.other
    #  QScrollPrepareEvent::QScrollPrepareEvent(const QScrollPrepareEvent
    #      &a0)
    made = QScrollPrepareEvent(other)
    self.assertAnswer(made.startPos(), QPointF(-0.75, 3.25))
    made = QScrollPrepareEvent(one)
    #  QScrollPrepareEvent::QScrollPrepareEvent(const QPointF &startPos)
    made = QScrollPrepareEvent(QPointF(1.5, -2.0))
    made = QScrollPrepareEvent(QPointF(-0.75, 3.25))
    self.assertAnswer(made.startPos(), QPointF(-0.75, 3.25))

class TestQScrollPrepareEventOfQt(TestQScrollPrepareEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
