"""
TestQGraphicsItemGroup asks each function of QGraphicsItemGroup what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRectF
from cutienator.QtGui import QPainterPath
from cutienator.QtWidgets import QApplication, QGraphicsItemGroup
from cutienator.QtWidgets import QGraphicsRectItem

from tests.charon_test import CharonTest


class TestQGraphicsItemGroup(CharonTest):
  """The functions of QGraphicsItemGroup."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsItemGroup()
    self.other = QGraphicsItemGroup()

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsItemGroup::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_is_obscured_by(self) -> None:
    """What 'isObscuredBy' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItemGroup::isObscuredBy(const QGraphicsItem *item) const
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    self.assertAnswer(one.isObscuredBy(item), False)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    self.assertAnswer(other.isObscuredBy(item2), False)
    item3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    self.assertAnswer(one.isObscuredBy(item3), False)
    item4 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    self.assertAnswer(other.isObscuredBy(item4), False)

  def test_opaque_area(self) -> None:
    """What 'opaqueArea' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsItemGroup::opaqueArea() const
    given = one.opaqueArea()
    self.assertIs(type(given), QPainterPath)
    given = other.opaqueArea()
    self.assertIs(type(given), QPainterPath)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QGraphicsItemGroup::type() const
    self.assertAnswer(one.type(), 10)
    self.assertAnswer(other.type(), 10)

  def test_made(self) -> None:
    """What a new QGraphicsItemGroup answers."""
    #  QGraphicsItemGroup::QGraphicsItemGroup(QGraphicsItem *parent)
    parent = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsItemGroup(parent)
    parent2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsItemGroup(parent2)
    made = QGraphicsItemGroup()

  def test_remove_from_group(self) -> None:
    """What 'removeFromGroup' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemGroup::removeFromGroup(QGraphicsItem *item)
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.removeFromGroup(item)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.removeFromGroup(item2)
