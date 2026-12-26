"""
TestQWidgetItem asks each function of QWidgetItem what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRect, QSize, Qt
from cutienator.QtWidgets import QApplication, QSizePolicy, QWidget
from cutienator.QtWidgets import QWidgetItem

from tests.charon_test import CharonTest


class TestQWidgetItem(CharonTest):
  """The functions of QWidgetItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWidgetItem(QWidget())
    self.other = QWidgetItem(QWidget())

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QWidgetItem::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(0, 0))
    self.assertAnswer(other.sizeHint(), QSize(0, 0))

  def test_minimum_size(self) -> None:
    """What 'minimumSize' answers."""
    one, other = self.one, self.other
    #  QSize QWidgetItem::minimumSize() const
    self.assertAnswer(one.minimumSize(), QSize(0, 0))
    self.assertAnswer(other.minimumSize(), QSize(0, 0))

  def test_maximum_size(self) -> None:
    """What 'maximumSize' answers."""
    one, other = self.one, self.other
    #  QSize QWidgetItem::maximumSize() const
    self.assertAnswer(one.maximumSize(), QSize(0, 0))
    self.assertAnswer(other.maximumSize(), QSize(0, 0))

  def test_expanding_directions(self) -> None:
    """What 'expandingDirections' answers."""
    one, other = self.one, self.other
    #  Qt::Orientations QWidgetItem::expandingDirections() const
    self.assertAnswer(one.expandingDirections(), Qt.Orientations(0))
    self.assertAnswer(other.expandingDirections(), Qt.Orientations(0))

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QWidgetItem::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_geometry(self) -> None:
    """What 'geometry' answers."""
    one, other = self.one, self.other
    #  QRect QWidgetItem::geometry() const
    self.assertAnswer(one.geometry(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.geometry(), QRect(0, 0, 640, 480))

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QWidgetItem::widget() const
    self.assertIs(type(one.widget()), QWidget)
    self.assertIs(type(other.widget()), QWidget)

  def test_has_height_for_width(self) -> None:
    """What 'hasHeightForWidth' answers."""
    one, other = self.one, self.other
    #  bool QWidgetItem::hasHeightForWidth() const
    self.assertAnswer(one.hasHeightForWidth(), False)
    self.assertAnswer(other.hasHeightForWidth(), False)

  def test_height_for_width(self) -> None:
    """What 'heightForWidth' answers."""
    one, other = self.one, self.other
    #  int QWidgetItem::heightForWidth(int a0) const
    self.assertAnswer(one.heightForWidth(2), -1)
    self.assertAnswer(other.heightForWidth(3), -1)

  def test_minimum_height_for_width(self) -> None:
    """What 'minimumHeightForWidth' answers."""
    one, other = self.one, self.other
    #  int QWidgetItem::minimumHeightForWidth(int a0) const
    self.assertAnswer(one.minimumHeightForWidth(2), -1)
    self.assertAnswer(other.minimumHeightForWidth(3), -1)

  def test_control_types(self) -> None:
    """What 'controlTypes' answers."""
    one, other = self.one, self.other
    #  QSizePolicy::ControlTypes QWidgetItem::controlTypes() const
    self.assertAnswer(
        one.controlTypes(), QSizePolicy.ControlTypes.DefaultType)
    self.assertAnswer(
        other.controlTypes(), QSizePolicy.ControlTypes.DefaultType)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QWidgetItem::setGeometry(const QRect &a0)
    one.setGeometry(QRect(2, 3, 40, 30))
    other.setGeometry(QRect(-5, 10, 25, 15))

  def test_made(self) -> None:
    """What a new QWidgetItem answers."""
    #  QWidgetItem::QWidgetItem(QWidget *w)
    w3 = QWidget()
    made = QWidgetItem(w3)
    w4 = QWidget()
    made = QWidgetItem(w4)

class TestQWidgetItemOfQt(TestQWidgetItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
