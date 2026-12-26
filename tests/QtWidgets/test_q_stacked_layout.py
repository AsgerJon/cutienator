"""
TestQStackedLayout asks each function of QStackedLayout what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMargins, QRect, QSize
from cutienator.QtWidgets import QApplication, QHBoxLayout, QSpacerItem
from cutienator.QtWidgets import QStackedLayout, QWidget

from tests.charon_test import CharonTest


class TestQStackedLayout(CharonTest):
  """The functions of QStackedLayout."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStackedLayout()
    self.other = QStackedLayout()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QStackedLayout::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QStackedLayout.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QStackedLayout.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QStackedLayout.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QStackedLayout.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QStackedLayout::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_current_widget(self) -> None:
    """What 'currentWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QStackedLayout::currentWidget() const
    self.assertIsNone(one.currentWidget())
    self.assertIsNone(other.currentWidget())

  def test_current_index(self) -> None:
    """What 'currentIndex' answers."""
    one, other = self.one, self.other
    #  int QStackedLayout::currentIndex() const
    self.assertAnswer(one.currentIndex(), -1)
    self.assertAnswer(other.currentIndex(), -1)

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QStackedLayout::widget(int a0) const
    self.assertIsNone(one.widget(2))
    self.assertIsNone(other.widget(3))
    #  QWidget *QLayoutItem::widget() const
    self.assertIsNone(one.widget())
    self.assertIsNone(other.widget())

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QStackedLayout::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_stacking_mode(self) -> None:
    """What 'stackingMode' answers."""
    one, other = self.one, self.other
    #  StackingMode QStackedLayout::stackingMode() const
    self.assertAnswer(
        one.stackingMode(), QStackedLayout.StackingMode.StackOne)
    self.assertAnswer(
        other.stackingMode(), QStackedLayout.StackingMode.StackOne)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QStackedLayout::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(0, 0))
    self.assertAnswer(other.sizeHint(), QSize(0, 0))

  def test_minimum_size(self) -> None:
    """What 'minimumSize' answers."""
    one, other = self.one, self.other
    #  QSize QStackedLayout::minimumSize() const
    self.assertAnswer(one.minimumSize(), QSize(0, 0))
    self.assertAnswer(other.minimumSize(), QSize(0, 0))

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QLayoutItem *QStackedLayout::itemAt(int a0) const
    self.assertIsNone(one.itemAt(2))
    self.assertIsNone(other.itemAt(3))

  def test_has_height_for_width(self) -> None:
    """What 'hasHeightForWidth' answers."""
    one, other = self.one, self.other
    #  bool QStackedLayout::hasHeightForWidth() const
    self.assertAnswer(one.hasHeightForWidth(), False)
    self.assertAnswer(other.hasHeightForWidth(), False)

  def test_height_for_width(self) -> None:
    """What 'heightForWidth' answers."""
    one, other = self.one, self.other
    #  int QStackedLayout::heightForWidth(int width) const
    self.assertAnswer(one.heightForWidth(2), 0)
    self.assertAnswer(other.heightForWidth(3), 0)

  def test_set_stacking_mode(self) -> None:
    """What 'setStackingMode' answers."""
    one, other = self.one, self.other
    #  void QStackedLayout::setStackingMode(StackingMode stackingMode)
    one.setStackingMode(QStackedLayout.StackingMode.StackAll)
    self.assertAnswer(
        one.stackingMode(), QStackedLayout.StackingMode.StackAll)
    other.setStackingMode(QStackedLayout.StackingMode.StackAll)
    self.assertAnswer(
        other.stackingMode(), QStackedLayout.StackingMode.StackAll)

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QStackedLayout::setGeometry(const QRect &rect)
    one.setGeometry(QRect(2, 3, 40, 30))
    other.setGeometry(QRect(-5, 10, 25, 15))

  def test_set_current_index(self) -> None:
    """What 'setCurrentIndex' answers."""
    one, other = self.one, self.other
    #  void QStackedLayout::setCurrentIndex(int index)
    one.setCurrentIndex(2)
    other.setCurrentIndex(3)

  def test_set_current_widget(self) -> None:
    """What 'setCurrentWidget' answers."""
    one, other = self.one, self.other
    #  void QStackedLayout::setCurrentWidget(QWidget *w)
    w = QWidget()
    one.setCurrentWidget(w)
    w2 = QWidget()
    other.setCurrentWidget(w2)

  def test_made(self) -> None:
    """What a new QStackedLayout answers."""
    #  QStackedLayout::QStackedLayout()
    made = QStackedLayout()
    #  QStackedLayout::QStackedLayout(QWidget *parent)
    parent3 = QWidget()
    made = QStackedLayout(parent3)
    self.assertAnswer(made.spacing(), 6)
    self.assertAnswer(made.contentsMargins(), QMargins(11, 11, 11, 11))
    self.assertAnswer(made.contentsRect(), QRect(11, 11, -22, -22))
    parent4 = QWidget()
    made = QStackedLayout(parent4)
    self.assertAnswer(made.spacing(), 6)
    self.assertAnswer(made.contentsMargins(), QMargins(11, 11, 11, 11))
    self.assertAnswer(made.contentsRect(), QRect(11, 11, -22, -22))
    #  QStackedLayout::QStackedLayout(QLayout *parentLayout)
    parentLayout3 = QHBoxLayout()
    made = QStackedLayout(parentLayout3)
    parentLayout4 = QHBoxLayout()
    made = QStackedLayout(parentLayout4)

  def test_add_widget(self) -> None:
    """What 'addWidget' answers."""
    one, other = self.one, self.other
    #  int QStackedLayout::addWidget(QWidget *w)
    w = QWidget()
    self.assertAnswer(one.addWidget(w), 0)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.count(), 1)
    w2 = QWidget()
    self.assertAnswer(other.addWidget(w2), 0)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.count(), 1)

  def test_insert_widget(self) -> None:
    """What 'insertWidget' answers."""
    one, other = self.one, self.other
    #  int QStackedLayout::insertWidget(int index, QWidget *w)
    w = QWidget()
    self.assertAnswer(one.insertWidget(2, w), 0)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.count(), 1)
    w2 = QWidget()
    self.assertAnswer(other.insertWidget(3, w2), 0)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.count(), 1)

  def test_add_item(self) -> None:
    """What 'addItem' answers."""
    one, other = self.one, self.other
    #  void QStackedLayout::addItem(QLayoutItem *item)
    item = QSpacerItem(40, 30)
    one.addItem(item)
    item2 = QSpacerItem(25, 15)
    other.addItem(item2)

  def test_take_at(self) -> None:
    """What 'takeAt' answers."""
    one, other = self.one, self.other
    #  QLayoutItem *QStackedLayout::takeAt(int a0)
    self.assertIsNone(one.takeAt(2))
    self.assertIsNone(other.takeAt(3))

  def test_widget_removed(self) -> None:
    """What 'widgetRemoved' answers."""
    one, other = self.one, self.other
    #  void QStackedLayout::widgetRemoved(int index)
    self.assertEmits(one.widgetRemoved, (2,), (2,))
    self.assertEmits(other.widgetRemoved, (3,), (3,))

  def test_current_changed(self) -> None:
    """What 'currentChanged' answers."""
    one, other = self.one, self.other
    #  void QStackedLayout::currentChanged(int index)
    self.assertEmits(one.currentChanged, (2,), (2,))
    self.assertEmits(other.currentChanged, (3,), (3,))

  def test_widget_added(self) -> None:
    """What 'widgetAdded' answers."""
    one, other = self.one, self.other
    #  void QStackedLayout::widgetAdded(int index)
    self.assertEmits(one.widgetAdded, (2,), (2,))
    self.assertEmits(other.widgetAdded, (3,), (3,))

class TestQStackedLayoutOfQt(TestQStackedLayout):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
