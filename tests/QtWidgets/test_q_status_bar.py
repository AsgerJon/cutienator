"""
TestQStatusBar asks each function of QStatusBar what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QRect, QSize, Qt
from cutienator.QtGui import QPaintEvent, QRegion, QResizeEvent, QShowEvent
from cutienator.QtWidgets import QApplication, QStatusBar, QWidget

from tests.charon_test import CharonTest


class TestQStatusBar(CharonTest):
  """The functions of QStatusBar."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStatusBar()
    self.other = QStatusBar()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QStatusBar::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QStatusBar.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QStatusBar.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QStatusBar.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QStatusBar.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QStatusBar::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_is_size_grip_enabled(self) -> None:
    """What 'isSizeGripEnabled' answers."""
    one, other = self.one, self.other
    #  bool QStatusBar::isSizeGripEnabled() const
    self.assertAnswer(one.isSizeGripEnabled(), True)
    self.assertAnswer(other.isSizeGripEnabled(), True)

  def test_current_message(self) -> None:
    """What 'currentMessage' answers."""
    one, other = self.one, self.other
    #  QString QStatusBar::currentMessage() const
    self.assertAnswer(one.currentMessage(), '')
    self.assertAnswer(other.currentMessage(), '')

  def test_set_size_grip_enabled(self) -> None:
    """What 'setSizeGripEnabled' answers."""
    one, other = self.one, self.other
    #  void QStatusBar::setSizeGripEnabled(bool a0)
    one.setSizeGripEnabled(True)
    other.setSizeGripEnabled(False)
    self.assertAnswer(other.isSizeGripEnabled(), False)
    self.assertAnswer(other.minimumSize(), QSize(2, 17))
    self.assertAnswer(other.minimumWidth(), 2)
    self.assertAnswer(other.minimumHeight(), 17)
    self.assertAnswer(other.sizeHint(), QSize(2, 17))
    self.assertAnswer(other.minimumSizeHint(), QSize(2, 17))
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QStatusBar answers."""
    #  QStatusBar::QStatusBar(QWidget *parent)
    parent = QWidget()
    made = QStatusBar(parent)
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
    self.assertAnswer(made.minimumSize(), QSize(0, 0))
    self.assertAnswer(made.minimumWidth(), 0)
    self.assertAnswer(made.minimumHeight(), 0)
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QStatusBar(parent2)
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
    self.assertAnswer(made.minimumSize(), QSize(0, 0))
    self.assertAnswer(made.minimumWidth(), 0)
    self.assertAnswer(made.minimumHeight(), 0)
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QStatusBar()

  def test_add_widget(self) -> None:
    """What 'addWidget' answers."""
    one, other = self.one, self.other
    #  void QStatusBar::addWidget(QWidget *widget, int stretch)
    widget = QWidget()
    one.addWidget(widget, 2)
    self.assertAnswer(one.childrenRect(), QRect(2, 3, 637, 475))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(2, 3, 637, 475)))
    self.assertEqual(len(one.children()), 3)
    widget2 = QWidget()
    other.addWidget(widget2, 3)
    self.assertAnswer(other.childrenRect(), QRect(2, 3, 637, 475))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(2, 3, 637, 475)))
    self.assertEqual(len(other.children()), 3)
    widget3 = QWidget()
    one.addWidget(widget3)
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(2, 3, 631, 475)))
    self.assertAnswer(one.minimumWidth(), 9)
    self.assertEqual(len(one.children()), 4)

  def test_insert_widget(self) -> None:
    """What 'insertWidget' answers."""
    one, other = self.one, self.other
    #  int QStatusBar::insertWidget(int index, QWidget *widget, int stretch)
    widget = QWidget()
    self.assertAnswer(one.insertWidget(2, widget, 3), 0)
    self.assertAnswer(one.childrenRect(), QRect(2, 3, 637, 475))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(2, 3, 637, 475)))
    self.assertEqual(len(one.children()), 3)
    widget2 = QWidget()
    self.assertAnswer(other.insertWidget(3, widget2, 5), 0)
    self.assertAnswer(other.childrenRect(), QRect(2, 3, 637, 475))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(2, 3, 637, 475)))
    self.assertEqual(len(other.children()), 3)
    widget3 = QWidget()
    self.assertAnswer(one.insertWidget(2, widget3), 1)
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(2, 3, 631, 475)))
    self.assertAnswer(one.minimumWidth(), 9)
    self.assertEqual(len(one.children()), 4)

  def test_add_permanent_widget(self) -> None:
    """What 'addPermanentWidget' answers."""
    one, other = self.one, self.other
    #  void QStatusBar::addPermanentWidget(QWidget *widget, int stretch)
    widget = QWidget()
    one.addPermanentWidget(widget, 2)
    self.assertAnswer(one.childrenRect(), QRect(2, 3, 637, 475))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(2, 3, 637, 475)))
    self.assertEqual(len(one.children()), 3)
    widget2 = QWidget()
    other.addPermanentWidget(widget2, 3)
    self.assertAnswer(other.childrenRect(), QRect(2, 3, 637, 475))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(2, 3, 637, 475)))
    self.assertEqual(len(other.children()), 3)
    widget3 = QWidget()
    one.addPermanentWidget(widget3)
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(2, 3, 631, 475)))
    self.assertAnswer(one.minimumWidth(), 9)
    self.assertEqual(len(one.children()), 4)

  def test_insert_permanent_widget(self) -> None:
    """What 'insertPermanentWidget' answers."""
    one, other = self.one, self.other
    #  int QStatusBar::insertPermanentWidget(int index, QWidget *widget, int
    #      stretch)
    widget = QWidget()
    self.assertAnswer(one.insertPermanentWidget(2, widget, 3), 0)
    self.assertAnswer(one.childrenRect(), QRect(2, 3, 637, 475))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(2, 3, 637, 475)))
    self.assertEqual(len(one.children()), 3)
    widget2 = QWidget()
    self.assertAnswer(other.insertPermanentWidget(3, widget2, 5), 0)
    self.assertAnswer(other.childrenRect(), QRect(2, 3, 637, 475))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(2, 3, 637, 475)))
    self.assertEqual(len(other.children()), 3)
    widget3 = QWidget()
    self.assertAnswer(one.insertPermanentWidget(2, widget3), 1)
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(2, 3, 631, 475)))
    self.assertAnswer(one.minimumWidth(), 9)
    self.assertEqual(len(one.children()), 4)

  def test_remove_widget(self) -> None:
    """What 'removeWidget' answers."""
    one, other = self.one, self.other
    #  void QStatusBar::removeWidget(QWidget *widget)
    widget = QWidget()
    one.removeWidget(widget)
    widget2 = QWidget()
    other.removeWidget(widget2)

  def test_show_message(self) -> None:
    """What 'showMessage' answers."""
    one, other = self.one, self.other
    #  void QStatusBar::showMessage(const QString &text, int timeout)
    one.showMessage('Hello World', 2)
    self.assertAnswer(one.currentMessage(), 'Hello World')
    self.assertEqual(len(one.children()), 3)
    other.showMessage('abcdefgh', 3)
    self.assertAnswer(other.currentMessage(), 'abcdefgh')
    self.assertEqual(len(other.children()), 3)
    one.showMessage('Hello World')
    self.assertEqual(len(one.children()), 2)

  def test_clear_message(self) -> None:
    """What 'clearMessage' answers."""
    one, other = self.one, self.other
    #  void QStatusBar::clearMessage()
    one.clearMessage()
    other.clearMessage()

  def test_message_changed(self) -> None:
    """What 'messageChanged' answers."""
    one, other = self.one, self.other
    #  void QStatusBar::messageChanged(const QString &text)
    self.assertEmits(one.messageChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.messageChanged, ('abcdefgh',), ('abcdefgh',))

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QStatusBar::showEvent(QShowEvent *a0)
    a0 = QShowEvent()
    one.showEvent(a0)
    self.assertAnswer(one.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(one.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))
    a0 = QShowEvent()
    other.showEvent(a0)
    self.assertAnswer(other.childrenRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(other.childrenRegion(), QRegion(QRect(0, 0, 100, 30)))

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QStatusBar::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QStatusBar::resizeEvent(QResizeEvent *a0)
    a0 = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(a0)
    a0 = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(a0)

  def test_reformat(self) -> None:
    """What 'reformat' answers."""
    one, other = self.one, self.other
    #  void QStatusBar::reformat()
    one.reformat()
    other.reformat()

  def test_hide_or_show(self) -> None:
    """What 'hideOrShow' answers."""
    one, other = self.one, self.other
    #  void QStatusBar::hideOrShow()
    one.hideOrShow()
    other.hideOrShow()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QStatusBar::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)

class TestQStatusBarOfQt(TestQStatusBar):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
