"""
TestQStackedWidget asks each function of QStackedWidget what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QRect, QSize, Qt
from cutienator.QtGui import QRegion
from cutienator.QtWidgets import QApplication, QStackedWidget, QWidget

from tests.charon_test import CharonTest


class TestQStackedWidget(CharonTest):
  """The functions of QStackedWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStackedWidget()
    self.other = QStackedWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QStackedWidget::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QStackedWidget.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QStackedWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QStackedWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QStackedWidget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QStackedWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_current_widget(self) -> None:
    """What 'currentWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QStackedWidget::currentWidget() const
    self.assertIsNone(one.currentWidget())
    self.assertIsNone(other.currentWidget())

  def test_current_index(self) -> None:
    """What 'currentIndex' answers."""
    one, other = self.one, self.other
    #  int QStackedWidget::currentIndex() const
    self.assertAnswer(one.currentIndex(), -1)
    self.assertAnswer(other.currentIndex(), -1)

  def test_index_of(self) -> None:
    """What 'indexOf' answers."""
    one, other = self.one, self.other
    #  int QStackedWidget::indexOf(const QWidget *a0) const
    a0 = QWidget()
    self.assertAnswer(one.indexOf(a0), -1)
    a02 = QWidget()
    self.assertAnswer(other.indexOf(a02), -1)

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QStackedWidget::widget(int a0) const
    self.assertIsNone(one.widget(2))
    self.assertIsNone(other.widget(3))

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QStackedWidget::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_set_current_index(self) -> None:
    """What 'setCurrentIndex' answers."""
    one, other = self.one, self.other
    #  void QStackedWidget::setCurrentIndex(int index)
    one.setCurrentIndex(2)
    other.setCurrentIndex(3)

  def test_set_current_widget(self) -> None:
    """What 'setCurrentWidget' answers."""
    one, other = self.one, self.other
    #  void QStackedWidget::setCurrentWidget(QWidget *w)
    w = QWidget()
    one.setCurrentWidget(w)
    w2 = QWidget()
    other.setCurrentWidget(w2)

  def test_made(self) -> None:
    """What a new QStackedWidget answers."""
    #  QStackedWidget::QStackedWidget(QWidget *parent)
    parent = QWidget()
    made = QStackedWidget(parent)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QStackedWidget(parent2)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QStackedWidget()

  def test_add_widget(self) -> None:
    """What 'addWidget' answers."""
    one, other = self.one, self.other
    #  int QStackedWidget::addWidget(QWidget *w)
    w = QWidget()
    self.assertAnswer(one.addWidget(w), 0)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 2)
    w2 = QWidget()
    self.assertAnswer(other.addWidget(w2), 0)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 2)

  def test_insert_widget(self) -> None:
    """What 'insertWidget' answers."""
    one, other = self.one, self.other
    #  int QStackedWidget::insertWidget(int index, QWidget *w)
    w = QWidget()
    self.assertAnswer(one.insertWidget(2, w), 0)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(one.children()), 2)
    w2 = QWidget()
    self.assertAnswer(other.insertWidget(3, w2), 0)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 640, 480))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 640, 480)))
    self.assertEqual(len(other.children()), 2)

  def test_remove_widget(self) -> None:
    """What 'removeWidget' answers."""
    one, other = self.one, self.other
    #  void QStackedWidget::removeWidget(QWidget *w)
    w = QWidget()
    one.removeWidget(w)
    w2 = QWidget()
    other.removeWidget(w2)

  def test_current_changed(self) -> None:
    """What 'currentChanged' answers."""
    one, other = self.one, self.other
    #  void QStackedWidget::currentChanged(int a0)
    self.assertEmits(one.currentChanged, (2,), (2,))
    self.assertEmits(other.currentChanged, (3,), (3,))

  def test_widget_removed(self) -> None:
    """What 'widgetRemoved' answers."""
    one, other = self.one, self.other
    #  void QStackedWidget::widgetRemoved(int index)
    self.assertEmits(one.widgetRemoved, (2,), (2,))
    self.assertEmits(other.widgetRemoved, (3,), (3,))

  def test_widget_added(self) -> None:
    """What 'widgetAdded' answers."""
    one, other = self.one, self.other
    #  void QStackedWidget::widgetAdded(int index)
    self.assertEmits(one.widgetAdded, (2,), (2,))
    self.assertEmits(other.widgetAdded, (3,), (3,))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QStackedWidget::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

class TestQStackedWidgetOfQt(TestQStackedWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
