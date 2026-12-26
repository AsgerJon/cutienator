"""
TestQStyleOptionGraphicsItem asks each function of QStyleOptionGraphicsItem
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QTransform
from cutienator.QtWidgets import QApplication, QStyleOptionGraphicsItem

from tests.charon_test import CharonTest


class TestQStyleOptionGraphicsItem(CharonTest):
  """The functions of QStyleOptionGraphicsItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionGraphicsItem()
    self.other = QStyleOptionGraphicsItem()

  def test_level_of_detail_from_transform(self) -> None:
    """What 'levelOfDetailFromTransform' answers."""
    #  qreal QStyleOptionGraphicsItem::levelOfDetailFromTransform(const
    #      QTransform &worldTransform)
    self.assertAnswer(
        QStyleOptionGraphicsItem.levelOfDetailFromTransform(
            QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)),
        1.5011560702222115)
    self.assertAnswer(
        QStyleOptionGraphicsItem.levelOfDetailFromTransform(
            QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)),
        1.4142135623730951)

  def test_made(self) -> None:
    """What a new QStyleOptionGraphicsItem answers."""
    one, other = self.one, self.other
    #  QStyleOptionGraphicsItem::QStyleOptionGraphicsItem()
    made = QStyleOptionGraphicsItem()
    #  QStyleOptionGraphicsItem::QStyleOptionGraphicsItem(const
    #      QStyleOptionGraphicsItem &other)
    made = QStyleOptionGraphicsItem(other)
    made = QStyleOptionGraphicsItem(one)
    #  QStyleOptionGraphicsItem::QStyleOptionGraphicsItem(int version)
    made = QStyleOptionGraphicsItem(2)
    made = QStyleOptionGraphicsItem(3)
