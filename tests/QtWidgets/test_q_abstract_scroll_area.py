"""
TestQAbstractScrollArea asks each function of QAbstractScrollArea what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QMargins, QMimeData, QObject, QPoint
from cutienator.QtCore import QPointF, QRect, QSize, Qt
from cutienator.QtGui import QContextMenuEvent, QDragEnterEvent
from cutienator.QtGui import QDragLeaveEvent, QDragMoveEvent, QDropEvent
from cutienator.QtGui import QKeyEvent, QMouseEvent, QPaintEvent
from cutienator.QtGui import QResizeEvent, QWheelEvent
from cutienator.QtWidgets import QAbstractScrollArea, QApplication
from cutienator.QtWidgets import QScrollBar, QWidget

from tests.charon_test import CharonTest


class TestQAbstractScrollArea(CharonTest):
  """The functions of QAbstractScrollArea."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAbstractScrollArea()
    self.other = QAbstractScrollArea()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractScrollArea::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractScrollArea.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractScrollArea.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractScrollArea.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractScrollArea.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractScrollArea::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_vertical_scroll_bar_policy(self) -> None:
    """What 'verticalScrollBarPolicy' answers."""
    one, other = self.one, self.other
    #  Qt::ScrollBarPolicy QAbstractScrollArea::verticalScrollBarPolicy()
    #      const
    self.assertAnswer(
        one.verticalScrollBarPolicy(), Qt.ScrollBarPolicy.ScrollBarAsNeeded)
    self.assertAnswer(
        other.verticalScrollBarPolicy(),
        Qt.ScrollBarPolicy.ScrollBarAsNeeded)

  def test_vertical_scroll_bar(self) -> None:
    """What 'verticalScrollBar' answers."""
    one, other = self.one, self.other
    #  QScrollBar *QAbstractScrollArea::verticalScrollBar() const
    self.assertIs(type(one.verticalScrollBar()), QScrollBar)
    self.assertIs(type(other.verticalScrollBar()), QScrollBar)

  def test_horizontal_scroll_bar_policy(self) -> None:
    """What 'horizontalScrollBarPolicy' answers."""
    one, other = self.one, self.other
    #  Qt::ScrollBarPolicy QAbstractScrollArea::horizontalScrollBarPolicy()
    #      const
    self.assertAnswer(
        one.horizontalScrollBarPolicy(),
        Qt.ScrollBarPolicy.ScrollBarAsNeeded)
    self.assertAnswer(
        other.horizontalScrollBarPolicy(),
        Qt.ScrollBarPolicy.ScrollBarAsNeeded)

  def test_horizontal_scroll_bar(self) -> None:
    """What 'horizontalScrollBar' answers."""
    one, other = self.one, self.other
    #  QScrollBar *QAbstractScrollArea::horizontalScrollBar() const
    self.assertIs(type(one.horizontalScrollBar()), QScrollBar)
    self.assertIs(type(other.horizontalScrollBar()), QScrollBar)

  def test_corner_widget(self) -> None:
    """What 'cornerWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QAbstractScrollArea::cornerWidget() const
    self.assertIsNone(one.cornerWidget())
    self.assertIsNone(other.cornerWidget())

  def test_viewport(self) -> None:
    """What 'viewport' answers."""
    one, other = self.one, self.other
    #  QWidget *QAbstractScrollArea::viewport() const
    self.assertIs(type(one.viewport()), QWidget)
    self.assertIs(type(other.viewport()), QWidget)

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QAbstractScrollArea::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(256, 192))
    self.assertAnswer(other.sizeHint(), QSize(256, 192))

  def test_size_adjust_policy(self) -> None:
    """What 'sizeAdjustPolicy' answers."""
    one, other = self.one, self.other
    #  SizeAdjustPolicy QAbstractScrollArea::sizeAdjustPolicy() const
    self.assertAnswer(
        one.sizeAdjustPolicy(),
        QAbstractScrollArea.SizeAdjustPolicy.AdjustIgnored)
    self.assertAnswer(
        other.sizeAdjustPolicy(),
        QAbstractScrollArea.SizeAdjustPolicy.AdjustIgnored)

  def test_viewport_margins(self) -> None:
    """What 'viewportMargins' answers."""
    one, other = self.one, self.other
    #  QMargins QAbstractScrollArea::viewportMargins() const
    self.assertAnswer(one.viewportMargins(), QMargins(0, 0, 0, 0))
    self.assertAnswer(other.viewportMargins(), QMargins(0, 0, 0, 0))

  def test_viewport_size_hint(self) -> None:
    """What 'viewportSizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QAbstractScrollArea::viewportSizeHint() const
    self.assertAnswer(one.viewportSizeHint(), QSize(72, 48))
    self.assertAnswer(other.viewportSizeHint(), QSize(72, 48))

  def test_set_vertical_scroll_bar_policy(self) -> None:
    """What 'setVerticalScrollBarPolicy' answers."""
    one, other = self.one, self.other
    #  void
    #      QAbstractScrollArea::setVerticalScrollBarPolicy(Qt::ScrollBarPolic
    #      y a0)
    one.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
    self.assertAnswer(
        one.verticalScrollBarPolicy(), Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
    other.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOn)
    self.assertAnswer(
        other.verticalScrollBarPolicy(),
        Qt.ScrollBarPolicy.ScrollBarAlwaysOn)

  def test_set_vertical_scroll_bar(self) -> None:
    """What 'setVerticalScrollBar' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::setVerticalScrollBar(QScrollBar *scrollbar)
    scrollbar = QScrollBar()
    one.setVerticalScrollBar(scrollbar)
    scrollbar2 = QScrollBar()
    other.setVerticalScrollBar(scrollbar2)

  def test_set_horizontal_scroll_bar_policy(self) -> None:
    """What 'setHorizontalScrollBarPolicy' answers."""
    one, other = self.one, self.other
    #  void
    #      QAbstractScrollArea::setHorizontalScrollBarPolicy(Qt::ScrollBarPol
    #      icy a0)
    one.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
    self.assertAnswer(
        one.horizontalScrollBarPolicy(),
        Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
    other.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOn)
    self.assertAnswer(
        other.horizontalScrollBarPolicy(),
        Qt.ScrollBarPolicy.ScrollBarAlwaysOn)

  def test_set_horizontal_scroll_bar(self) -> None:
    """What 'setHorizontalScrollBar' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::setHorizontalScrollBar(QScrollBar
    #      *scrollbar)
    scrollbar = QScrollBar()
    one.setHorizontalScrollBar(scrollbar)
    scrollbar2 = QScrollBar()
    other.setHorizontalScrollBar(scrollbar2)

  def test_set_corner_widget(self) -> None:
    """What 'setCornerWidget' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::setCornerWidget(QWidget *widget)
    widget = QWidget()
    one.setCornerWidget(widget)
    self.assertEqual(len(one.children()), 4)
    widget2 = QWidget()
    other.setCornerWidget(widget2)
    self.assertEqual(len(other.children()), 4)

  def test_set_viewport(self) -> None:
    """What 'setViewport' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::setViewport(QWidget *widget)
    widget = QWidget()
    one.setViewport(widget)
    widget2 = QWidget()
    other.setViewport(widget2)

  def test_set_size_adjust_policy(self) -> None:
    """What 'setSizeAdjustPolicy' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::setSizeAdjustPolicy(SizeAdjustPolicy policy)
    one.setSizeAdjustPolicy(
        QAbstractScrollArea.SizeAdjustPolicy.AdjustToContentsOnFirstShow)
    self.assertAnswer(
        one.sizeAdjustPolicy(),
        QAbstractScrollArea.SizeAdjustPolicy.AdjustToContentsOnFirstShow)
    other.setSizeAdjustPolicy(
        QAbstractScrollArea.SizeAdjustPolicy.AdjustToContents)
    self.assertAnswer(
        other.sizeAdjustPolicy(),
        QAbstractScrollArea.SizeAdjustPolicy.AdjustToContents)

  def test_set_viewport_margins(self) -> None:
    """What 'setViewportMargins' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::setViewportMargins(int left, int top, int
    #      right, int bottom)
    one.setViewportMargins(2, 3, 5, 7)
    self.assertAnswer(one.viewportMargins(), QMargins(2, 3, 5, 7))
    other.setViewportMargins(3, 5, 7, 2)
    self.assertAnswer(other.viewportMargins(), QMargins(3, 5, 7, 2))
    #  void QAbstractScrollArea::setViewportMargins(const QMargins &margins)
    one.setViewportMargins(QMargins(1, 2, 3, 4))
    self.assertAnswer(one.viewportMargins(), QMargins(1, 2, 3, 4))
    other.setViewportMargins(QMargins(9, 7, 5, 6))
    self.assertAnswer(other.viewportMargins(), QMargins(9, 7, 5, 6))

  def test_made(self) -> None:
    """What a new QAbstractScrollArea answers."""
    #  QAbstractScrollArea::QAbstractScrollArea(QWidget *parent)
    parent = QWidget()
    made = QAbstractScrollArea(parent)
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
    made = QAbstractScrollArea(parent2)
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
    made = QAbstractScrollArea()

  def test_add_scroll_bar_widget(self) -> None:
    """What 'addScrollBarWidget' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::addScrollBarWidget(QWidget *widget,
    #      Qt::Alignment alignment)
    widget = QWidget()
    one.addScrollBarWidget(widget, Qt.Alignment.AlignLeft)
    widget2 = QWidget()
    other.addScrollBarWidget(widget2, Qt.Alignment.AlignCenter)

  def test_scroll_bar_widgets(self) -> None:
    """What 'scrollBarWidgets' answers."""
    one, other = self.one, self.other
    #  QWidgetList QAbstractScrollArea::scrollBarWidgets(Qt::Alignment
    #      alignment)
    self.assertEqual(len(one.scrollBarWidgets(Qt.Alignment.AlignLeft)), 0)
    self.assertEqual(
        len(other.scrollBarWidgets(Qt.Alignment.AlignCenter)), 0)

  def test_setup_viewport(self) -> None:
    """What 'setupViewport' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::setupViewport(QWidget *viewport)
    viewport = QWidget()
    one.setupViewport(viewport)
    viewport2 = QWidget()
    other.setupViewport(viewport2)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QAbstractScrollArea::eventFilter(QObject *a0, QEvent *a1)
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

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QAbstractScrollArea::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), True)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), True)

  def test_viewport_event(self) -> None:
    """What 'viewportEvent' answers."""
    one, other = self.one, self.other
    #  bool QAbstractScrollArea::viewportEvent(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.viewportEvent(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.viewportEvent(a0), False)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.viewportEvent(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.viewportEvent(a0), False)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::resizeEvent(QResizeEvent *a0)
    a0 = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(a0)
    a0 = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(a0)

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::paintEvent(QPaintEvent *a0)
    a0 = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(a0)
    a0 = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(a0)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::mousePressEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(a0)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::mouseReleaseEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(a0)

  def test_mouse_double_click_event(self) -> None:
    """What 'mouseDoubleClickEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::mouseDoubleClickEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseDoubleClickEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseDoubleClickEvent(a0)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::mouseMoveEvent(QMouseEvent *a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(a0)
    a0 = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(a0)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::wheelEvent(QWheelEvent *a0)
    a0 = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    one.wheelEvent(a0)
    a0 = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    other.wheelEvent(a0)

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::contextMenuEvent(QContextMenuEvent *a0)
    a0 = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    one.contextMenuEvent(a0)
    a0 = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    other.contextMenuEvent(a0)

  def test_drag_enter_event(self) -> None:
    """What 'dragEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::dragEnterEvent(QDragEnterEvent *a0)
    a0 = QDragEnterEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dragEnterEvent(a0)
    a0 = QDragEnterEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dragEnterEvent(a0)

  def test_drag_move_event(self) -> None:
    """What 'dragMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::dragMoveEvent(QDragMoveEvent *a0)
    a0 = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dragMoveEvent(a0)
    a0 = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dragMoveEvent(a0)

  def test_drag_leave_event(self) -> None:
    """What 'dragLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::dragLeaveEvent(QDragLeaveEvent *a0)
    a0 = QDragLeaveEvent()
    one.dragLeaveEvent(a0)
    a0 = QDragLeaveEvent()
    other.dragLeaveEvent(a0)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::dropEvent(QDropEvent *a0)
    a0 = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dropEvent(a0)
    a0 = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dropEvent(a0)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::keyPressEvent(QKeyEvent *a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(a0)
    a0 = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(a0)

  def test_scroll_contents_by(self) -> None:
    """What 'scrollContentsBy' answers."""
    one, other = self.one, self.other
    #  void QAbstractScrollArea::scrollContentsBy(int dx, int dy)
    one.scrollContentsBy(2, 3)
    other.scrollContentsBy(3, 5)

class TestQAbstractScrollAreaOfQt(TestQAbstractScrollArea):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
