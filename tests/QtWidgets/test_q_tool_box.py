"""
TestQToolBox asks each function of QToolBox what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QRect, QSize, Qt
from cutienator.QtGui import QIcon, QRegion, QShowEvent
from cutienator.QtWidgets import QApplication, QToolBox, QWidget

from tests.charon_test import CharonTest


class TestQToolBox(CharonTest):
  """The functions of QToolBox."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QToolBox()
    self.other = QToolBox()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QToolBox::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QToolBox.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QToolBox.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QToolBox.tr('Hello World'), 'Hello World')
    self.assertAnswer(QToolBox.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QToolBox::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_item_enabled(self) -> None:
    """What 'isItemEnabled' answers."""
    one, other = self.one, self.other
    #  bool QToolBox::isItemEnabled(int index) const
    self.assertAnswer(one.isItemEnabled(2), False)
    self.assertAnswer(other.isItemEnabled(3), False)
    self.assertAnswer(one.isItemEnabled(5), False)
    self.assertAnswer(other.isItemEnabled(7), False)

  def test_item_text(self) -> None:
    """What 'itemText' answers."""
    one, other = self.one, self.other
    #  QString QToolBox::itemText(int index) const
    self.assertAnswer(one.itemText(2), '')
    self.assertAnswer(other.itemText(3), '')

  def test_item_icon(self) -> None:
    """What 'itemIcon' answers."""
    one, other = self.one, self.other
    #  QIcon QToolBox::itemIcon(int index) const
    given = one.itemIcon(2)
    self.assertIs(type(given), QIcon)
    given = other.itemIcon(3)
    self.assertIs(type(given), QIcon)

  def test_item_tool_tip(self) -> None:
    """What 'itemToolTip' answers."""
    one, other = self.one, self.other
    #  QString QToolBox::itemToolTip(int index) const
    self.assertAnswer(one.itemToolTip(2), '')
    self.assertAnswer(other.itemToolTip(3), '')

  def test_current_index(self) -> None:
    """What 'currentIndex' answers."""
    one, other = self.one, self.other
    #  int QToolBox::currentIndex() const
    self.assertAnswer(one.currentIndex(), -1)
    self.assertAnswer(other.currentIndex(), -1)

  def test_current_widget(self) -> None:
    """What 'currentWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QToolBox::currentWidget() const
    self.assertIsNone(one.currentWidget())
    self.assertIsNone(other.currentWidget())

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QToolBox::widget(int index) const
    self.assertIsNone(one.widget(2))
    self.assertIsNone(other.widget(3))

  def test_index_of(self) -> None:
    """What 'indexOf' answers."""
    one, other = self.one, self.other
    #  int QToolBox::indexOf(const QWidget *widget) const
    widget = QWidget()
    self.assertAnswer(one.indexOf(widget), -1)
    widget2 = QWidget()
    self.assertAnswer(other.indexOf(widget2), -1)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QToolBox::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_set_item_enabled(self) -> None:
    """What 'setItemEnabled' answers."""
    one, other = self.one, self.other
    #  void QToolBox::setItemEnabled(int index, bool enabled)
    one.setItemEnabled(2, True)
    other.setItemEnabled(3, False)

  def test_set_item_text(self) -> None:
    """What 'setItemText' answers."""
    one, other = self.one, self.other
    #  void QToolBox::setItemText(int index, const QString &text)
    one.setItemText(2, 'Hello World')
    other.setItemText(3, 'abcdefgh')

  def test_set_item_icon(self) -> None:
    """What 'setItemIcon' answers."""
    one, other = self.one, self.other
    #  void QToolBox::setItemIcon(int index, const QIcon &icon)
    one.setItemIcon(2, QIcon())
    other.setItemIcon(3, QIcon())

  def test_set_item_tool_tip(self) -> None:
    """What 'setItemToolTip' answers."""
    one, other = self.one, self.other
    #  void QToolBox::setItemToolTip(int index, const QString &toolTip)
    one.setItemToolTip(2, 'Hello World')
    other.setItemToolTip(3, 'abcdefgh')

  def test_set_current_index(self) -> None:
    """What 'setCurrentIndex' answers."""
    one, other = self.one, self.other
    #  void QToolBox::setCurrentIndex(int index)
    one.setCurrentIndex(2)
    other.setCurrentIndex(3)

  def test_set_current_widget(self) -> None:
    """What 'setCurrentWidget' answers."""
    one, other = self.one, self.other
    #  void QToolBox::setCurrentWidget(QWidget *widget)
    widget = QWidget()
    one.setCurrentWidget(widget)
    widget2 = QWidget()
    other.setCurrentWidget(widget2)

  def test_made(self) -> None:
    """What a new QToolBox answers."""
    #  QToolBox::QToolBox(QWidget *parent, Qt::WindowFlags f)
    parent = QWidget()
    made = QToolBox(parent, Qt.WindowFlags.Window)
    self.assertAnswer(made.frameRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    parent2 = QWidget()
    made = QToolBox(parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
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
    made = QToolBox()
    parent3 = QWidget()
    made = QToolBox(parent3)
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

  def test_add_item(self) -> None:
    """What 'addItem' answers."""
    one, other = self.one, self.other
    #  int QToolBox::addItem(QWidget *widget, const QString &text)
    widget = QWidget()
    self.assertAnswer(one.addItem(widget, 'Hello World'), 0)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(one.children()), 3)
    widget2 = QWidget()
    self.assertAnswer(other.addItem(widget2, 'abcdefgh'), 0)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(other.children()), 3)
    #  int QToolBox::addItem(QWidget *widget, const QIcon &icon, const
    #      QString &text)
    widget3 = QWidget()
    self.assertAnswer(one.addItem(widget3, QIcon(), 'Hello World'), 1)
    self.assertAnswer(one.count(), 2)
    self.assertEqual(len(one.children()), 5)
    widget4 = QWidget()
    self.assertAnswer(other.addItem(widget4, QIcon(), 'abcdefgh'), 1)
    self.assertAnswer(other.count(), 2)
    self.assertEqual(len(other.children()), 5)

  def test_insert_item(self) -> None:
    """What 'insertItem' answers."""
    one, other = self.one, self.other
    #  int QToolBox::insertItem(int index, QWidget *widget, const QString
    #      &text)
    widget = QWidget()
    self.assertAnswer(one.insertItem(2, widget, 'Hello World'), 0)
    self.assertAnswer(one.currentIndex(), 0)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(one.children()), 3)
    widget2 = QWidget()
    self.assertAnswer(other.insertItem(3, widget2, 'abcdefgh'), 0)
    self.assertAnswer(other.currentIndex(), 0)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    self.assertEqual(len(other.children()), 3)
    #  int QToolBox::insertItem(int index, QWidget *widget, const QIcon
    #      &icon, const QString &text)
    widget3 = QWidget()
    self.assertAnswer(one.insertItem(2, widget3, QIcon(), 'Hello World'), 1)
    self.assertAnswer(one.count(), 2)
    self.assertEqual(len(one.children()), 5)
    widget4 = QWidget()
    self.assertAnswer(other.insertItem(3, widget4, QIcon(), 'abcdefgh'), 1)
    self.assertAnswer(other.count(), 2)
    self.assertEqual(len(other.children()), 5)

  def test_remove_item(self) -> None:
    """What 'removeItem' answers."""
    one, other = self.one, self.other
    #  void QToolBox::removeItem(int index)
    one.removeItem(2)
    other.removeItem(3)

  def test_current_changed(self) -> None:
    """What 'currentChanged' answers."""
    one, other = self.one, self.other
    #  void QToolBox::currentChanged(int index)
    self.assertEmits(one.currentChanged, (2,), (2,))
    self.assertEmits(other.currentChanged, (3,), (3,))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QToolBox::event(QEvent *e)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)
    e = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(e), True)
    e = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(e), True)

  def test_item_inserted(self) -> None:
    """What 'itemInserted' answers."""
    one, other = self.one, self.other
    #  void QToolBox::itemInserted(int index)
    one.itemInserted(2)
    other.itemInserted(3)

  def test_item_removed(self) -> None:
    """What 'itemRemoved' answers."""
    one, other = self.one, self.other
    #  void QToolBox::itemRemoved(int index)
    one.itemRemoved(2)
    other.itemRemoved(3)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QToolBox::showEvent(QShowEvent *e)
    e = QShowEvent()
    one.showEvent(e)
    e = QShowEvent()
    other.showEvent(e)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QToolBox::changeEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(a0)
    a0 = QEvent(QEvent.Type.Leave)
    other.changeEvent(a0)

class TestQToolBoxOfQt(TestQToolBox):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
