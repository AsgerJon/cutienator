"""
TestQGraphicsProxyWidget asks each function of QGraphicsProxyWidget what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QObject, QPointF, QRectF, QSizeF
from cutienator.QtCore import QVariant, Qt
from cutienator.QtGui import QFocusEvent, QHideEvent, QKeyEvent, QPainter
from cutienator.QtGui import QPixmap, QShowEvent, QTransform
from cutienator.QtWidgets import QApplication, QGraphicsItem
from cutienator.QtWidgets import QGraphicsProxyWidget, QGraphicsRectItem
from cutienator.QtWidgets import QGraphicsSceneContextMenuEvent
from cutienator.QtWidgets import QGraphicsSceneDragDropEvent
from cutienator.QtWidgets import QGraphicsSceneHoverEvent
from cutienator.QtWidgets import QGraphicsSceneMouseEvent
from cutienator.QtWidgets import QGraphicsSceneResizeEvent
from cutienator.QtWidgets import QGraphicsSceneWheelEvent
from cutienator.QtWidgets import QStyleOptionGraphicsItem, QWidget

from tests.charon_test import CharonTest


class TestQGraphicsProxyWidget(CharonTest):
  """The functions of QGraphicsProxyWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsProxyWidget()
    self.other = QGraphicsProxyWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsProxyWidget::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphicsProxyWidget.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsProxyWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsProxyWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsProxyWidget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsProxyWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QGraphicsProxyWidget::widget() const
    self.assertIsNone(one.widget())
    self.assertIsNone(other.widget())

  def test_sub_widget_rect(self) -> None:
    """What 'subWidgetRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsProxyWidget::subWidgetRect(const QWidget *widget)
    #      const
    widget = QWidget()
    self.assertAnswer(one.subWidgetRect(widget), QRectF(0.0, 0.0, 0.0, 0.0))
    widget2 = QWidget()
    self.assertAnswer(
        other.subWidgetRect(widget2), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QGraphicsProxyWidget::type() const
    self.assertAnswer(one.type(), 12)
    self.assertAnswer(other.type(), 12)

  def test_input_method_query(self) -> None:
    """What 'inputMethodQuery' answers."""
    one, other = self.one, self.other
    #  QVariant QGraphicsProxyWidget::inputMethodQuery(Qt::InputMethodQuery
    #      query) const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled), QVariant())
    self.assertAnswer(
        other.inputMethodQuery(Qt.InputMethodQuery.ImQueryAll), QVariant())

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSizeF QGraphicsProxyWidget::sizeHint(Qt::SizeHint which, const QSizeF
    #      &constraint) const
    self.assertAnswer(
        one.sizeHint(Qt.SizeHint.PreferredSize, QSizeF(2.5, 4.0)),
        QSizeF(50.0, 50.0))
    self.assertAnswer(
        other.sizeHint(Qt.SizeHint.MinimumDescent, QSizeF(6.25, 1.5)),
        QSizeF(-1.0, -1.0))
    self.assertAnswer(
        one.sizeHint(Qt.SizeHint.PreferredSize), QSizeF(50.0, 50.0))

  def test_set_widget(self) -> None:
    """What 'setWidget' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::setWidget(QWidget *widget)
    widget = QWidget()
    one.setWidget(widget)
    self.assertAnswer(one.size(), QSizeF(640.0, 480.0))
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 640.0, 480.0))
    self.assertAnswer(
        one.windowFrameGeometry(), QRectF(0.0, 0.0, 640.0, 480.0))
    self.assertAnswer(one.windowFrameRect(), QRectF(0.0, 0.0, 640.0, 480.0))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 640.0, 480.0))
    self.assertAnswer(one.acceptHoverEvents(), True)
    self.assertAnswer(
        one.sceneBoundingRect(), QRectF(0.0, 0.0, 640.0, 480.0))
    self.assertAnswer(one.preferredSize(), QSizeF(0.0, 0.0))
    self.assertAnswer(one.preferredWidth(), 0.0)
    self.assertAnswer(one.preferredHeight(), 0.0)
    self.assertAnswer(one.geometry(), QRectF(0.0, 0.0, 640.0, 480.0))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 640.0, 480.0))
    widget2 = QWidget()
    other.setWidget(widget2)
    self.assertAnswer(other.size(), QSizeF(640.0, 480.0))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 640.0, 480.0))
    self.assertAnswer(
        other.windowFrameGeometry(), QRectF(0.0, 0.0, 640.0, 480.0))
    self.assertAnswer(
        other.windowFrameRect(), QRectF(0.0, 0.0, 640.0, 480.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 640.0, 480.0))
    self.assertAnswer(other.acceptHoverEvents(), True)
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(0.0, 0.0, 640.0, 480.0))
    self.assertAnswer(other.preferredSize(), QSizeF(0.0, 0.0))
    self.assertAnswer(other.preferredWidth(), 0.0)
    self.assertAnswer(other.preferredHeight(), 0.0)
    self.assertAnswer(other.geometry(), QRectF(0.0, 0.0, 640.0, 480.0))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 640.0, 480.0))

  def test_set_geometry(self) -> None:
    """What 'setGeometry' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::setGeometry(const QRectF &rect)
    one.setGeometry(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.size(), QSizeF(40.0, 30.5))
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 40.0, 30.5))
    self.assertAnswer(
        one.windowFrameGeometry(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.windowFrameRect(), QRectF(0.0, 0.0, 40.0, 30.5))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 40.0, 30.5))
    self.assertAnswer(one.pos(), QPointF(1.5, 2.0))
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(one.y(), 2.0)
    self.assertAnswer(one.scenePos(), QPointF(1.5, 2.0))
    self.assertAnswer(
        one.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 1.5, 2.0, 1.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.geometry(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 40.0, 30.5))
    other.setGeometry(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.size(), QSizeF(25.0, 15.0))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 25.0, 15.0))
    self.assertAnswer(
        other.windowFrameGeometry(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.windowFrameRect(), QRectF(0.0, 0.0, 25.0, 15.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 25.0, 15.0))
    self.assertAnswer(other.pos(), QPointF(-5.25, 10.0))
    self.assertAnswer(other.x(), -5.25)
    self.assertAnswer(other.y(), 10.0)
    self.assertAnswer(other.scenePos(), QPointF(-5.25, 10.0))
    self.assertAnswer(
        other.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, -5.25, 10.0, 1.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.geometry(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 25.0, 15.0))

  def test_made(self) -> None:
    """What a new QGraphicsProxyWidget answers."""
    #  QGraphicsProxyWidget::QGraphicsProxyWidget(QGraphicsItem *parent,
    #      Qt::WindowFlags wFlags)
    parent = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsProxyWidget(parent, Qt.WindowFlags.Window)
    self.assertAnswer(
        made.windowFlags(),
        Qt.WindowFlags.Window |
        Qt.WindowFlags.WindowTitleHint |
        Qt.WindowFlags.WindowSystemMenuHint |
        Qt.WindowFlags.WindowMinimizeButtonHint |
        Qt.WindowFlags.WindowMaximizeButtonHint)
    self.assertAnswer(made.windowType(), Qt.WindowType.Window)
    self.assertAnswer(made.isWindow(), True)
    self.assertAnswer(made.isPanel(), True)
    self.assertAnswer(
        made.flags(),
        QGraphicsItem.GraphicsItemFlags.ItemIsFocusable |
        QGraphicsItem.GraphicsItemFlags.ItemUsesExtendedStyleOption |
        QGraphicsItem.GraphicsItemFlags.ItemSendsGeometryChanges |
        QGraphicsItem.GraphicsItemFlags.ItemIsPanel)
    parent2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    made = QGraphicsProxyWidget(
        parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
    self.assertAnswer(
        made.windowFlags(), Qt.WindowFlags.WindowFullscreenButtonHint)
    made = QGraphicsProxyWidget()
    parent3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    made = QGraphicsProxyWidget(parent3)

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paint(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paint(painter2, QStyleOptionGraphicsItem(), widget2)

  def test_create_proxy_for_child_widget(self) -> None:
    """What 'createProxyForChildWidget' answers."""
    one, other = self.one, self.other
    #  QGraphicsProxyWidget
    #      *QGraphicsProxyWidget::createProxyForChildWidget(QWidget *child)
    child = QWidget()
    self.assertIsNone(one.createProxyForChildWidget(child))
    child2 = QWidget()
    self.assertIsNone(other.createProxyForChildWidget(child2))

  def test_item_change(self) -> None:
    """What 'itemChange' answers."""
    one, other = self.one, self.other
    #  QVariant QGraphicsProxyWidget::itemChange(GraphicsItemChange change,
    #      const QVariant &value)
    self.assertAnswer(
        one.itemChange(
            QGraphicsItem.GraphicsItemChange.ItemVisibleChange, QVariant(5)),
        QVariant(5))
    self.assertAnswer(one.size(), QSizeF(50.0, 50.0))
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(
        one.windowFrameGeometry(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.windowFrameRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.geometry(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 50.0, 50.0))
    self.assertAnswer(
        other.itemChange(
            QGraphicsItem.GraphicsItemChange
            .ItemTransformOriginPointHasChanged,
            QVariant('12')),
        QVariant('12'))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsProxyWidget::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), False)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsProxyWidget::eventFilter(QObject *object, QEvent *event)
    object = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(object, event), False)
    object2 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(object2, event), False)
    object3 = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(object3, event), False)
    object4 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(object4, event), False)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::showEvent(QShowEvent *event)
    event = QShowEvent()
    one.showEvent(event)
    event = QShowEvent()
    other.showEvent(event)

  def test_hide_event(self) -> None:
    """What 'hideEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::hideEvent(QHideEvent *event)
    event = QHideEvent()
    one.hideEvent(event)
    event = QHideEvent()
    other.hideEvent(event)

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::contextMenuEvent(
    #      QGraphicsSceneContextMenuEvent *event)
    event = QGraphicsSceneContextMenuEvent(
        QEvent.Type.GraphicsSceneContextMenu)
    one.contextMenuEvent(event)
    event = QGraphicsSceneContextMenuEvent(
        QEvent.Type.GraphicsSceneContextMenu)
    other.contextMenuEvent(event)

  def test_drag_enter_event(self) -> None:
    """What 'dragEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::dragEnterEvent(QGraphicsSceneDragDropEvent
    #      *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dragEnterEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dragEnterEvent(event)

  def test_drag_leave_event(self) -> None:
    """What 'dragLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::dragLeaveEvent(QGraphicsSceneDragDropEvent
    #      *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dragLeaveEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dragLeaveEvent(event)

  def test_drag_move_event(self) -> None:
    """What 'dragMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::dragMoveEvent(QGraphicsSceneDragDropEvent
    #      *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dragMoveEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dragMoveEvent(event)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::dropEvent(QGraphicsSceneDragDropEvent
    #      *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dropEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dropEvent(event)

  def test_hover_enter_event(self) -> None:
    """What 'hoverEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::hoverEnterEvent(QGraphicsSceneHoverEvent
    #      *event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverEnter)
    one.hoverEnterEvent(event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverLeave)
    other.hoverEnterEvent(event)

  def test_hover_leave_event(self) -> None:
    """What 'hoverLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::hoverLeaveEvent(QGraphicsSceneHoverEvent
    #      *event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverEnter)
    one.hoverLeaveEvent(event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverLeave)
    other.hoverLeaveEvent(event)

  def test_hover_move_event(self) -> None:
    """What 'hoverMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::hoverMoveEvent(QGraphicsSceneHoverEvent
    #      *event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverEnter)
    one.hoverMoveEvent(event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverLeave)
    other.hoverMoveEvent(event)

  def test_grab_mouse_event(self) -> None:
    """What 'grabMouseEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::grabMouseEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.grabMouseEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.grabMouseEvent(event)

  def test_ungrab_mouse_event(self) -> None:
    """What 'ungrabMouseEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::ungrabMouseEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.ungrabMouseEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.ungrabMouseEvent(event)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::mouseMoveEvent(QGraphicsSceneMouseEvent
    #      *event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    one.mouseMoveEvent(event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMouseRelease)
    other.mouseMoveEvent(event)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::mousePressEvent(QGraphicsSceneMouseEvent
    #      *event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    one.mousePressEvent(event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMouseRelease)
    other.mousePressEvent(event)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::mouseReleaseEvent(QGraphicsSceneMouseEvent
    #      *event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    one.mouseReleaseEvent(event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMouseRelease)
    other.mouseReleaseEvent(event)

  def test_mouse_double_click_event(self) -> None:
    """What 'mouseDoubleClickEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::mouseDoubleClickEvent(
    #      QGraphicsSceneMouseEvent *event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    one.mouseDoubleClickEvent(event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMouseRelease)
    other.mouseDoubleClickEvent(event)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::wheelEvent(QGraphicsSceneWheelEvent *event)
    event = QGraphicsSceneWheelEvent(QEvent.Type.GraphicsSceneWheel)
    one.wheelEvent(event)
    event = QGraphicsSceneWheelEvent(QEvent.Type.GraphicsSceneWheel)
    other.wheelEvent(event)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::keyPressEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(event)

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::keyReleaseEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(event)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::focusInEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(event)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::focusOutEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(event)

  def test_focus_next_prev_child(self) -> None:
    """What 'focusNextPrevChild' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsProxyWidget::focusNextPrevChild(bool next)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsProxyWidget::resizeEvent(QGraphicsSceneResizeEvent
    #      *event)
    event = QGraphicsSceneResizeEvent()
    one.resizeEvent(event)
    event = QGraphicsSceneResizeEvent()
    other.resizeEvent(event)

  def test_new_proxy_widget(self) -> None:
    """What 'newProxyWidget' answers."""
    one, other = self.one, self.other
    #  QGraphicsProxyWidget *QGraphicsProxyWidget::newProxyWidget(const
    #      QWidget *a0)
    a0 = QWidget()
    self.assertIs(type(one.newProxyWidget(a0)), QGraphicsProxyWidget)
    self.assertEqual(len(one.childItems()), 1)
    a02 = QWidget()
    self.assertIs(type(other.newProxyWidget(a02)), QGraphicsProxyWidget)
    self.assertEqual(len(other.childItems()), 1)

class TestQGraphicsProxyWidgetOfQt(TestQGraphicsProxyWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
