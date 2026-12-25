"""
TestQSGSimpleRectNode asks each function of QSGSimpleRectNode what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRectF
from cutienator.QtGui import QColor, QGuiApplication
from cutienator.QtQuick import QSGSimpleRectNode

from tests.charon_test import CharonTest


class TestQSGSimpleRectNode(CharonTest):
  """The functions of QSGSimpleRectNode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGSimpleRectNode()
    self.other = QSGSimpleRectNode()

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  QRectF QSGSimpleRectNode::rect() const
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QSGSimpleRectNode::color() const
    self.assertAnswer(one.color(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.color(), QColor(255, 255, 255, 255))

  def test_set_rect(self) -> None:
    """What 'setRect' answers."""
    one, other = self.one, self.other
    #  void QSGSimpleRectNode::setRect(const QRectF &rect)
    one.setRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.rect(), QRectF(1.5, 2.0, 40.0, 30.5))
    other.setRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.rect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    #  void QSGSimpleRectNode::setRect(qreal x, qreal y, qreal w, qreal h)
    one.setRect(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.rect(), QRectF(1.5, 0.25, 3.0, -2.5))
    other.setRect(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.rect(), QRectF(0.25, 3.0, -2.5, 1.5))

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QSGSimpleRectNode::setColor(const QColor &color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))

  def test_made(self) -> None:
    """What a new QSGSimpleRectNode answers."""
    #  QSGSimpleRectNode::QSGSimpleRectNode(const QRectF &rect, const QColor
    #      &color)
    made = QSGSimpleRectNode(
        QRectF(1.5, 2.0, 40.0, 30.5), QColor(12, 34, 56))
    self.assertAnswer(made.rect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(made.color(), QColor(12, 34, 56, 255))
    made = QSGSimpleRectNode(
        QRectF(-5.25, 10.0, 25.0, 15.0), QColor(200, 100, 50, 128))
    self.assertAnswer(made.rect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(made.color(), QColor(200, 100, 50, 128))
    #  QSGSimpleRectNode::QSGSimpleRectNode()
    made = QSGSimpleRectNode()
