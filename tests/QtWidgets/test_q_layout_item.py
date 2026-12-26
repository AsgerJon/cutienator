"""
TestQLayoutItem asks each function of QLayoutItem what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRect, QSize, Qt
from cutienator.QtWidgets import QApplication, QLayoutItem, QSizePolicy
from cutienator.QtWidgets import QSpacerItem

from tests.charon_test import CharonTest


class TestQLayoutItem(CharonTest):
  """The functions of QLayoutItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSpacerItem(40, 30)
    self.other = QSpacerItem(25, 15)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QLayoutItem::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(40, 30))
    self.assertAnswer(other.sizeHint(), QSize(25, 15))

  def test_minimum_size(self) -> None:
    """What 'minimumSize' answers."""
    one, other = self.one, self.other
    #  QSize QLayoutItem::minimumSize() const
    self.assertAnswer(one.minimumSize(), QSize(40, 30))
    self.assertAnswer(other.minimumSize(), QSize(25, 15))

  def test_maximum_size(self) -> None:
    """What 'maximumSize' answers."""
    one, other = self.one, self.other
    #  QSize QLayoutItem::maximumSize() const
    self.assertAnswer(one.maximumSize(), QSize(524287, 524287))
    self.assertAnswer(other.maximumSize(), QSize(524287, 524287))

  def test_expanding_directions(self) -> None:
    """What 'expandingDirections' answers."""
    one, other = self.one, self.other
    #  Qt::Orientations QLayoutItem::expandingDirections() const
    self.assertAnswer(one.expandingDirections(), Qt.Orientations(0))
    self.assertAnswer(other.expandingDirections(), Qt.Orientations(0))

  def test_geometry(self) -> None:
    """What 'geometry' answers."""
    one, other = self.one, self.other
    #  QRect QLayoutItem::geometry() const
    self.assertAnswer(one.geometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.geometry(), QRect(0, 0, 0, 0))

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QLayoutItem::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_has_height_for_width(self) -> None:
    """What 'hasHeightForWidth' answers."""
    one, other = self.one, self.other
    #  bool QLayoutItem::hasHeightForWidth() const
    self.assertAnswer(one.hasHeightForWidth(), False)
    self.assertAnswer(other.hasHeightForWidth(), False)

  def test_height_for_width(self) -> None:
    """What 'heightForWidth' answers."""
    one, other = self.one, self.other
    #  int QLayoutItem::heightForWidth(int a0) const
    self.assertAnswer(one.heightForWidth(2), -1)
    self.assertAnswer(other.heightForWidth(3), -1)

  def test_minimum_height_for_width(self) -> None:
    """What 'minimumHeightForWidth' answers."""
    one, other = self.one, self.other
    #  int QLayoutItem::minimumHeightForWidth(int a0) const
    self.assertAnswer(one.minimumHeightForWidth(2), -1)
    self.assertAnswer(other.minimumHeightForWidth(3), -1)

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QLayoutItem::widget() const
    self.assertIsNone(one.widget())
    self.assertIsNone(other.widget())

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QLayoutItem::alignment() const
    self.assertAnswer(one.alignment(), Qt.Alignment(0))
    self.assertAnswer(other.alignment(), Qt.Alignment(0))

  def test_control_types(self) -> None:
    """What 'controlTypes' answers."""
    one, other = self.one, self.other
    #  QSizePolicy::ControlTypes QLayoutItem::controlTypes() const
    self.assertAnswer(
        one.controlTypes(), QSizePolicy.ControlTypes.DefaultType)
    self.assertAnswer(
        other.controlTypes(), QSizePolicy.ControlTypes.DefaultType)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QLayoutItem::setGeometry(const QRect &a0)
    one.setGeometry(QRect(2, 3, 40, 30))
    self.assertAnswer(one.geometry(), QRect(2, 3, 40, 30))
    other.setGeometry(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.geometry(), QRect(-5, 10, 25, 15))

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QLayoutItem::setAlignment(Qt::Alignment a)
    one.setAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    other.setAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignCenter)

  def test_invalidate(self) -> None:
    """What 'invalidate' answers."""
    one, other = self.one, self.other
    #  void QLayoutItem::invalidate()
    one.invalidate()
    other.invalidate()

  def test_layout(self) -> None:
    """What 'layout' answers."""
    one, other = self.one, self.other
    #  QLayout *QLayoutItem::layout()
    self.assertIsNone(one.layout())
    self.assertIsNone(other.layout())

  def test_spacer_item(self) -> None:
    """What 'spacerItem' answers."""
    one, other = self.one, self.other
    #  QSpacerItem *QLayoutItem::spacerItem()
    self.assertIsNotNone(one.spacerItem())
    self.assertIsNotNone(other.spacerItem())

class TestQLayoutItemOfQt(TestQLayoutItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
