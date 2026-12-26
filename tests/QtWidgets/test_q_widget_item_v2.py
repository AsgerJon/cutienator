"""
TestQWidgetItemV2 asks each function of QWidgetItemV2 what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSize
from cutienator.QtWidgets import QApplication, QWidget, QWidgetItemV2

from tests.charon_test import CharonTest


class TestQWidgetItemV2(CharonTest):
  """The functions of QWidgetItemV2."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWidgetItemV2(QWidget())
    self.other = QWidgetItemV2(QWidget())

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QWidgetItemV2::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(0, 0))
    self.assertAnswer(other.sizeHint(), QSize(0, 0))

  def test_minimum_size(self) -> None:
    """What 'minimumSize' answers."""
    one, other = self.one, self.other
    #  QSize QWidgetItemV2::minimumSize() const
    self.assertAnswer(one.minimumSize(), QSize(0, 0))
    self.assertAnswer(other.minimumSize(), QSize(0, 0))

  def test_maximum_size(self) -> None:
    """What 'maximumSize' answers."""
    one, other = self.one, self.other
    #  QSize QWidgetItemV2::maximumSize() const
    self.assertAnswer(one.maximumSize(), QSize(0, 0))
    self.assertAnswer(other.maximumSize(), QSize(0, 0))

  def test_height_for_width(self) -> None:
    """What 'heightForWidth' answers."""
    one, other = self.one, self.other
    #  int QWidgetItemV2::heightForWidth(int width) const
    self.assertAnswer(one.heightForWidth(2), -1)
    self.assertAnswer(other.heightForWidth(3), -1)

  def test_made(self) -> None:
    """What a new QWidgetItemV2 answers."""
    #  QWidgetItemV2::QWidgetItemV2(QWidget *widget)
    widget3 = QWidget()
    made = QWidgetItemV2(widget3)
    widget4 = QWidget()
    made = QWidgetItemV2(widget4)

class TestQWidgetItemV2OfQt(TestQWidgetItemV2):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
