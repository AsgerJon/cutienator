"""
TestQScrollArea asks each function of QScrollArea what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QRect, QSize, Qt
from cutienator.QtGui import QResizeEvent
from cutienator.QtWidgets import QApplication, QScrollArea, QWidget

from tests.charon_test import CharonTest


class TestQScrollArea(CharonTest):
  """The functions of QScrollArea."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScrollArea()
    self.other = QScrollArea()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QScrollArea::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QScrollArea.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QScrollArea.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QScrollArea.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QScrollArea.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QScrollArea::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QScrollArea::widget() const
    self.assertIsNone(one.widget())
    self.assertIsNone(other.widget())

  def test_widget_resizable(self) -> None:
    """What 'widgetResizable' answers."""
    one, other = self.one, self.other
    #  bool QScrollArea::widgetResizable() const
    self.assertAnswer(one.widgetResizable(), False)
    self.assertAnswer(other.widgetResizable(), False)

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QScrollArea::alignment() const
    self.assertAnswer(one.alignment(), Qt.Alignment(0))
    self.assertAnswer(other.alignment(), Qt.Alignment(0))

  def test_viewport_size_hint(self) -> None:
    """What 'viewportSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QScrollArea::viewportSizeHint() const
    self.assertAnswer(one.viewportSizeHint(), QSize(72, 48))
    self.assertAnswer(other.viewportSizeHint(), QSize(72, 48))

  def test_set_widget(self) -> None:
    """What 'setWidget' answers."""
    one, other = self.one, self.other
    #  void QScrollArea::setWidget(QWidget *widget)
    widget = QWidget()
    one.setWidget(widget)
    self.assertAnswer(one.viewportSizeHint(), QSize(0, 0))
    widget2 = QWidget()
    other.setWidget(widget2)
    self.assertAnswer(other.viewportSizeHint(), QSize(0, 0))

  def test_set_widget_resizable(self) -> None:
    """What 'setWidgetResizable' answers."""
    one, other = self.one, self.other
    #  void QScrollArea::setWidgetResizable(bool resizable)
    one.setWidgetResizable(True)
    self.assertAnswer(one.widgetResizable(), True)
    other.setWidgetResizable(False)

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QScrollArea::setAlignment(Qt::Alignment a0)
    one.setAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    other.setAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignCenter)

  def test_made(self) -> None:
    """What a new QScrollArea answers."""
    #  QScrollArea::QScrollArea(QWidget *parent)
    parent = QWidget()
    made = QScrollArea(parent)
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
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QScrollArea(parent2)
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
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QScrollArea()

  def test_take_widget(self) -> None:
    """What 'takeWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QScrollArea::takeWidget()
    self.assertIsNone(one.takeWidget())
    self.assertIsNone(other.takeWidget())

  def test_focus_next_prev_child(self) -> None:
    """What 'focusNextPrevChild' answers."""
    one, other = self.one, self.other
    #  bool QScrollArea::focusNextPrevChild(bool next)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)

  def test_ensure_visible(self) -> None:
    """What 'ensureVisible' answers."""
    one, other = self.one, self.other
    #  void QScrollArea::ensureVisible(int x, int y, int xmargin, int
    #      ymargin)
    one.ensureVisible(2, 3, 5, 7)
    other.ensureVisible(3, 5, 7, 2)
    one.ensureVisible(2, 3)
    one.ensureVisible(2, 3, 5)

  def test_ensure_widget_visible(self) -> None:
    """What 'ensureWidgetVisible' answers."""
    one, other = self.one, self.other
    #  void QScrollArea::ensureWidgetVisible(QWidget *childWidget, int
    #      xmargin, int ymargin)
    childWidget = QWidget()
    one.ensureWidgetVisible(childWidget, 2, 3)
    childWidget2 = QWidget()
    other.ensureWidgetVisible(childWidget2, 3, 5)
    childWidget3 = QWidget()
    one.ensureWidgetVisible(childWidget3)
    childWidget4 = QWidget()
    one.ensureWidgetVisible(childWidget4, 2)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QScrollArea::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QScrollArea::eventFilter(QObject *a0, QEvent *a1)
    a0 = QObject()
    a1 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(a0, a1), False)
    a02 = QObject()
    a1 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(a02, a1), False)
    a03 = QObject()
    a1 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(a03, a1), False)
    a04 = QObject()
    a1 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(a04, a1), False)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QScrollArea::resizeEvent(QResizeEvent *a0)
    a0 = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(a0)
    a0 = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(a0)

  def test_scroll_contents_by(self) -> None:
    """What 'scrollContentsBy' answers."""
    one, other = self.one, self.other
    #  void QScrollArea::scrollContentsBy(int dx, int dy)
    one.scrollContentsBy(2, 3)
    other.scrollContentsBy(3, 5)

class TestQScrollAreaOfQt(TestQScrollArea):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
