"""
TestQQuickItem asks each function of QQuickItem what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QMimeData, QObject, QPoint, QPointF
from cutienator.QtCore import QRectF, QSize, QSizeF, QVariant, Qt
from cutienator.QtGui import QCursor, QDragEnterEvent, QDragLeaveEvent
from cutienator.QtGui import QDragMoveEvent, QDropEvent, QFocusEvent
from cutienator.QtGui import QGuiApplication, QHoverEvent, QInputMethodEvent
from cutienator.QtGui import QKeyEvent, QMouseEvent, QTouchEvent, QTransform
from cutienator.QtGui import QWheelEvent
from cutienator.QtQml import QJSValue
from cutienator.QtQuick import QQuickItem

from tests.charon_test import CharonTest


class TestQQuickItem(CharonTest):
  """The functions of QQuickItem."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuickItem()
    self.other = QQuickItem()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQuickItem::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQuickItem.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QQuickItem.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQuickItem.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQuickItem.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQuickItem::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_window(self) -> None:
    """What 'window' answers."""
    one, other = self.one, self.other
    #  QQuickWindow *QQuickItem::window() const
    self.assertIsNone(one.window())
    self.assertIsNone(other.window())

  def test_parent_item(self) -> None:
    """What 'parentItem' answers."""
    one, other = self.one, self.other
    #  QQuickItem *QQuickItem::parentItem() const
    self.assertIsNone(one.parentItem())
    self.assertIsNone(other.parentItem())

  def test_child_items(self) -> None:
    """What 'childItems' answers."""
    one, other = self.one, self.other
    #  QList<QQuickItem *> QQuickItem::childItems() const
    self.assertEqual(len(one.childItems()), 0)
    self.assertEqual(len(other.childItems()), 0)

  def test_clip(self) -> None:
    """What 'clip' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::clip() const
    self.assertAnswer(one.clip(), False)
    self.assertAnswer(other.clip(), False)

  def test_state(self) -> None:
    """What 'state' answers."""
    one, other = self.one, self.other
    #  QString QQuickItem::state() const
    self.assertAnswer(one.state(), '')
    self.assertAnswer(other.state(), '')

  def test_baseline_offset(self) -> None:
    """What 'baselineOffset' answers."""
    one, other = self.one, self.other
    #  qreal QQuickItem::baselineOffset() const
    self.assertAnswer(one.baselineOffset(), 0.0)
    self.assertAnswer(other.baselineOffset(), 0.0)

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  qreal QQuickItem::x() const
    self.assertAnswer(one.x(), 0.0)
    self.assertAnswer(other.x(), 0.0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  qreal QQuickItem::y() const
    self.assertAnswer(one.y(), 0.0)
    self.assertAnswer(other.y(), 0.0)

  def test_position(self) -> None:
    """What 'position' answers."""
    one, other = self.one, self.other
    #  QPointF QQuickItem::position() const
    self.assertAnswer(one.position(), QPointF(0.0, 0.0))
    self.assertAnswer(other.position(), QPointF(0.0, 0.0))

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  qreal QQuickItem::width() const
    self.assertAnswer(one.width(), 0.0)
    self.assertAnswer(other.width(), 0.0)

  def test_implicit_width(self) -> None:
    """What 'implicitWidth' answers."""
    one, other = self.one, self.other
    #  qreal QQuickItem::implicitWidth() const
    self.assertAnswer(one.implicitWidth(), 0.0)
    self.assertAnswer(other.implicitWidth(), 0.0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  qreal QQuickItem::height() const
    self.assertAnswer(one.height(), 0.0)
    self.assertAnswer(other.height(), 0.0)

  def test_implicit_height(self) -> None:
    """What 'implicitHeight' answers."""
    one, other = self.one, self.other
    #  qreal QQuickItem::implicitHeight() const
    self.assertAnswer(one.implicitHeight(), 0.0)
    self.assertAnswer(other.implicitHeight(), 0.0)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  QSizeF QQuickItem::size() const
    self.assertAnswer(one.size(), QSizeF(0.0, 0.0))
    self.assertAnswer(other.size(), QSizeF(0.0, 0.0))

  def test_transform_origin(self) -> None:
    """What 'transformOrigin' answers."""
    one, other = self.one, self.other
    #  TransformOrigin QQuickItem::transformOrigin() const
    self.assertAnswer(
        one.transformOrigin(), QQuickItem.TransformOrigin.Center)
    self.assertAnswer(
        other.transformOrigin(), QQuickItem.TransformOrigin.Center)

  def test_transform_origin_point(self) -> None:
    """What 'transformOriginPoint' answers."""
    one, other = self.one, self.other
    #  QPointF QQuickItem::transformOriginPoint() const
    self.assertAnswer(one.transformOriginPoint(), QPointF(0.0, 0.0))
    self.assertAnswer(other.transformOriginPoint(), QPointF(0.0, 0.0))

  def test_z(self) -> None:
    """What 'z' answers."""
    one, other = self.one, self.other
    #  qreal QQuickItem::z() const
    self.assertAnswer(one.z(), 0.0)
    self.assertAnswer(other.z(), 0.0)

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  qreal QQuickItem::rotation() const
    self.assertAnswer(one.rotation(), 0.0)
    self.assertAnswer(other.rotation(), 0.0)

  def test_scale(self) -> None:
    """What 'scale' answers."""
    one, other = self.one, self.other
    #  qreal QQuickItem::scale() const
    self.assertAnswer(one.scale(), 1.0)
    self.assertAnswer(other.scale(), 1.0)

  def test_opacity(self) -> None:
    """What 'opacity' answers."""
    one, other = self.one, self.other
    #  qreal QQuickItem::opacity() const
    self.assertAnswer(one.opacity(), 1.0)
    self.assertAnswer(other.opacity(), 1.0)

  def test_is_visible(self) -> None:
    """What 'isVisible' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::isVisible() const
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(other.isVisible(), True)

  def test_is_enabled(self) -> None:
    """What 'isEnabled' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::isEnabled() const
    self.assertAnswer(one.isEnabled(), True)
    self.assertAnswer(other.isEnabled(), True)

  def test_smooth(self) -> None:
    """What 'smooth' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::smooth() const
    self.assertAnswer(one.smooth(), True)
    self.assertAnswer(other.smooth(), True)

  def test_active_focus_on_tab(self) -> None:
    """What 'activeFocusOnTab' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::activeFocusOnTab() const
    self.assertAnswer(one.activeFocusOnTab(), False)
    self.assertAnswer(other.activeFocusOnTab(), False)

  def test_antialiasing(self) -> None:
    """What 'antialiasing' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::antialiasing() const
    self.assertAnswer(one.antialiasing(), False)
    self.assertAnswer(other.antialiasing(), False)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Flags QQuickItem::flags() const
    self.assertAnswer(one.flags(), QQuickItem.Flags(0))
    self.assertAnswer(other.flags(), QQuickItem.Flags(0))

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QQuickItem::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_clip_rect(self) -> None:
    """What 'clipRect' answers."""
    one, other = self.one, self.other
    #  QRectF QQuickItem::clipRect() const
    self.assertAnswer(one.clipRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.clipRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_viewport_item(self) -> None:
    """What 'viewportItem' answers."""
    one, other = self.one, self.other
    #  QQuickItem *QQuickItem::viewportItem() const
    self.assertIsNone(one.viewportItem())
    self.assertIsNone(other.viewportItem())

  def test_has_active_focus(self) -> None:
    """What 'hasActiveFocus' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::hasActiveFocus() const
    self.assertAnswer(one.hasActiveFocus(), False)
    self.assertAnswer(other.hasActiveFocus(), False)

  def test_has_focus(self) -> None:
    """What 'hasFocus' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::hasFocus() const
    self.assertAnswer(one.hasFocus(), False)
    self.assertAnswer(other.hasFocus(), False)

  def test_is_focus_scope(self) -> None:
    """What 'isFocusScope' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::isFocusScope() const
    self.assertAnswer(one.isFocusScope(), False)
    self.assertAnswer(other.isFocusScope(), False)

  def test_scoped_focus_item(self) -> None:
    """What 'scopedFocusItem' answers."""
    one, other = self.one, self.other
    #  QQuickItem *QQuickItem::scopedFocusItem() const
    self.assertIsNone(one.scopedFocusItem())
    self.assertIsNone(other.scopedFocusItem())

  def test_focus_policy(self) -> None:
    """What 'focusPolicy' answers."""
    one, other = self.one, self.other
    #  Qt::FocusPolicy QQuickItem::focusPolicy() const
    self.assertAnswer(one.focusPolicy(), Qt.FocusPolicy.NoFocus)
    self.assertAnswer(other.focusPolicy(), Qt.FocusPolicy.NoFocus)

  def test_is_ancestor_of(self) -> None:
    """What 'isAncestorOf' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::isAncestorOf(const QQuickItem *child) const
    self.assertAnswer(one.isAncestorOf(other), False)
    self.assertAnswer(other.isAncestorOf(one), False)
    self.assertAnswer(one.isAncestorOf(one), False)
    child = QQuickItem()
    self.assertAnswer(other.isAncestorOf(child), False)

  def test_accepted_mouse_buttons(self) -> None:
    """What 'acceptedMouseButtons' answers."""
    one, other = self.one, self.other
    #  Qt::MouseButtons QQuickItem::acceptedMouseButtons() const
    self.assertAnswer(one.acceptedMouseButtons(), Qt.MouseButtons.NoButton)
    self.assertAnswer(other.acceptedMouseButtons(), Qt.MouseButtons.NoButton)

  def test_accept_hover_events(self) -> None:
    """What 'acceptHoverEvents' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::acceptHoverEvents() const
    self.assertAnswer(one.acceptHoverEvents(), False)
    self.assertAnswer(other.acceptHoverEvents(), False)

  def test_accept_touch_events(self) -> None:
    """What 'acceptTouchEvents' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::acceptTouchEvents() const
    self.assertAnswer(one.acceptTouchEvents(), False)
    self.assertAnswer(other.acceptTouchEvents(), False)

  def test_cursor(self) -> None:
    """What 'cursor' answers."""
    one, other = self.one, self.other
    #  QCursor QQuickItem::cursor() const
    given = one.cursor()
    self.assertIs(type(given), QCursor)
    given = other.cursor()
    self.assertIs(type(given), QCursor)

  def test_is_under_mouse(self) -> None:
    """What 'isUnderMouse' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::isUnderMouse() const
    self.assertAnswer(one.isUnderMouse(), False)
    self.assertAnswer(other.isUnderMouse(), False)

  def test_keep_mouse_grab(self) -> None:
    """What 'keepMouseGrab' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::keepMouseGrab() const
    self.assertAnswer(one.keepMouseGrab(), False)
    self.assertAnswer(other.keepMouseGrab(), False)

  def test_filters_child_mouse_events(self) -> None:
    """What 'filtersChildMouseEvents' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::filtersChildMouseEvents() const
    self.assertAnswer(one.filtersChildMouseEvents(), False)
    self.assertAnswer(other.filtersChildMouseEvents(), False)

  def test_keep_touch_grab(self) -> None:
    """What 'keepTouchGrab' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::keepTouchGrab() const
    self.assertAnswer(one.keepTouchGrab(), False)
    self.assertAnswer(other.keepTouchGrab(), False)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::contains(const QPointF &point) const
    self.assertAnswer(one.contains(QPointF(1.5, -2.0)), False)
    self.assertAnswer(other.contains(QPointF(-0.75, 3.25)), False)
    self.assertAnswer(one.contains(QPointF(4.0, 0.5)), False)
    self.assertAnswer(other.contains(QPointF(1.5, -2.0)), False)

  def test_containment_mask(self) -> None:
    """What 'containmentMask' answers."""
    one, other = self.one, self.other
    #  QObject *QQuickItem::containmentMask() const
    self.assertIsNone(one.containmentMask())
    self.assertIsNone(other.containmentMask())

  def test_item_transform(self) -> None:
    """What 'itemTransform' answers."""
    one, other = self.one, self.other
    #  QTransform QQuickItem::itemTransform(QQuickItem *a0, bool *a1) const
    a0 = QQuickItem()
    self.assertAnswer(
        one.itemTransform(a0),
        (QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), True))
    a02 = QQuickItem()
    self.assertAnswer(
        other.itemTransform(a02),
        (QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), True))

  def test_map_to_scene(self) -> None:
    """What 'mapToScene' answers."""
    one, other = self.one, self.other
    #  QPointF QQuickItem::mapToScene(const QPointF &point) const
    self.assertAnswer(one.mapToScene(QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapToScene(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))

  def test_map_rect_to_item(self) -> None:
    """What 'mapRectToItem' answers."""
    one, other = self.one, self.other
    #  QRectF QQuickItem::mapRectToItem(const QQuickItem *item, const QRectF
    #      &rect) const
    self.assertAnswer(
        one.mapRectToItem(other, QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(
        other.mapRectToItem(one, QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_map_rect_to_scene(self) -> None:
    """What 'mapRectToScene' answers."""
    one, other = self.one, self.other
    #  QRectF QQuickItem::mapRectToScene(const QRectF &rect) const
    self.assertAnswer(
        one.mapRectToScene(QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(
        other.mapRectToScene(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_map_from_scene(self) -> None:
    """What 'mapFromScene' answers."""
    one, other = self.one, self.other
    #  QPointF QQuickItem::mapFromScene(const QPointF &point) const
    self.assertAnswer(
        one.mapFromScene(QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapFromScene(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))

  def test_map_rect_from_item(self) -> None:
    """What 'mapRectFromItem' answers."""
    one, other = self.one, self.other
    #  QRectF QQuickItem::mapRectFromItem(const QQuickItem *item, const
    #      QRectF &rect) const
    self.assertAnswer(
        one.mapRectFromItem(other, QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(
        other.mapRectFromItem(one, QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_map_rect_from_scene(self) -> None:
    """What 'mapRectFromScene' answers."""
    one, other = self.one, self.other
    #  QRectF QQuickItem::mapRectFromScene(const QRectF &rect) const
    self.assertAnswer(
        one.mapRectFromScene(QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(
        other.mapRectFromScene(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_map_from_item(self) -> None:
    """What 'mapFromItem' answers."""
    one, other = self.one, self.other
    #  QPointF QQuickItem::mapFromItem(const QQuickItem *item, const QPointF
    #      &point) const
    self.assertAnswer(
        one.mapFromItem(other, QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapFromItem(one, QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    #  QPointF QQuickItem::mapFromItem(const QQuickItem *item, qreal x, qreal
    #      y)
    self.assertAnswer(one.mapFromItem(other, 1.5, 0.25), QPointF(1.5, 0.25))
    self.assertAnswer(other.mapFromItem(one, 0.25, 3.0), QPointF(0.25, 3.0))
    #  QRectF QQuickItem::mapFromItem(const QQuickItem *item, const QRectF
    #      &rect) const
    self.assertAnswer(
        one.mapFromItem(other, QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(
        other.mapFromItem(one, QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 25.0, 15.0))
    #  QRectF QQuickItem::mapFromItem(const QQuickItem *item, qreal x, qreal
    #      y, qreal width, qreal height) const
    self.assertAnswer(
        one.mapFromItem(other, 1.5, 0.25, 3.0, -2.5),
        QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        other.mapFromItem(one, 0.25, 3.0, -2.5, 1.5),
        QRectF(0.25, 3.0, -2.5, 1.5))

  def test_map_to_item(self) -> None:
    """What 'mapToItem' answers."""
    one, other = self.one, self.other
    #  QPointF QQuickItem::mapToItem(const QQuickItem *item, const QPointF
    #      &point) const
    self.assertAnswer(
        one.mapToItem(other, QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapToItem(one, QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    #  QPointF QQuickItem::mapToItem(const QQuickItem *item, qreal x, qreal
    #      y)
    self.assertAnswer(one.mapToItem(other, 1.5, 0.25), QPointF(1.5, 0.25))
    self.assertAnswer(other.mapToItem(one, 0.25, 3.0), QPointF(0.25, 3.0))
    #  QRectF QQuickItem::mapToItem(const QQuickItem *item, const QRectF
    #      &rect) const
    self.assertAnswer(
        one.mapToItem(other, QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(
        other.mapToItem(one, QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 25.0, 15.0))
    #  QRectF QQuickItem::mapToItem(const QQuickItem *item, qreal x, qreal y,
    #      qreal width, qreal height) const
    self.assertAnswer(
        one.mapToItem(other, 1.5, 0.25, 3.0, -2.5),
        QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        other.mapToItem(one, 0.25, 3.0, -2.5, 1.5),
        QRectF(0.25, 3.0, -2.5, 1.5))

  def test_map_from_global(self) -> None:
    """What 'mapFromGlobal' answers."""
    one, other = self.one, self.other
    #  QPointF QQuickItem::mapFromGlobal(qreal x, qreal y) const
    self.assertAnswer(one.mapFromGlobal(1.5, 0.25), QPointF(1.5, 0.25))
    self.assertAnswer(other.mapFromGlobal(0.25, 3.0), QPointF(0.25, 3.0))
    #  QPointF QQuickItem::mapFromGlobal(const QPointF &point) const
    self.assertAnswer(
        one.mapFromGlobal(QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapFromGlobal(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))

  def test_map_to_global(self) -> None:
    """What 'mapToGlobal' answers."""
    one, other = self.one, self.other
    #  QPointF QQuickItem::mapToGlobal(qreal x, qreal y) const
    self.assertAnswer(one.mapToGlobal(1.5, 0.25), QPointF(1.5, 0.25))
    self.assertAnswer(other.mapToGlobal(0.25, 3.0), QPointF(0.25, 3.0))
    #  QPointF QQuickItem::mapToGlobal(const QPointF &point) const
    self.assertAnswer(
        one.mapToGlobal(QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapToGlobal(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))

  def test_child_at(self) -> None:
    """What 'childAt' answers."""
    one, other = self.one, self.other
    #  QQuickItem *QQuickItem::childAt(qreal x, qreal y) const
    self.assertIsNone(one.childAt(1.5, 0.25))
    self.assertIsNone(other.childAt(0.25, 3.0))

  def test_input_method_query(self) -> None:
    """What 'inputMethodQuery' answers."""
    one, other = self.one, self.other
    #  QVariant QQuickItem::inputMethodQuery(Qt::InputMethodQuery query)
    #      const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled), QVariant(False))
    self.assertAnswer(
        other.inputMethodQuery(Qt.InputMethodQuery.ImQueryAll), QVariant())

  def test_is_texture_provider(self) -> None:
    """What 'isTextureProvider' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::isTextureProvider() const
    self.assertAnswer(one.isTextureProvider(), False)
    self.assertAnswer(other.isTextureProvider(), False)

  def test_texture_provider(self) -> None:
    """What 'textureProvider' answers."""
    one, other = self.one, self.other
    #  QSGTextureProvider *QQuickItem::textureProvider() const
    self.assertIsNone(one.textureProvider())
    self.assertIsNone(other.textureProvider())

  def test_mutability_group(self) -> None:
    """What 'mutabilityGroup' answers."""
    one, other = self.one, self.other
    #  int QQuickItem::mutabilityGroup() const
    self.assertAnswer(one.mutabilityGroup(), 0)
    self.assertAnswer(other.mutabilityGroup(), 0)

  def test_is_component_complete(self) -> None:
    """What 'isComponentComplete' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::isComponentComplete() const
    self.assertAnswer(one.isComponentComplete(), True)
    self.assertAnswer(other.isComponentComplete(), True)

  def test_width_valid(self) -> None:
    """What 'widthValid' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::widthValid() const
    self.assertAnswer(one.widthValid(), False)
    self.assertAnswer(other.widthValid(), False)

  def test_height_valid(self) -> None:
    """What 'heightValid' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::heightValid() const
    self.assertAnswer(one.heightValid(), False)
    self.assertAnswer(other.heightValid(), False)

  def test_set_parent_item(self) -> None:
    """What 'setParentItem' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setParentItem(QQuickItem *parent)
    parent = QQuickItem()
    one.setParentItem(parent)
    parent2 = QQuickItem()
    other.setParentItem(parent2)

  def test_set_clip(self) -> None:
    """What 'setClip' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setClip(bool a0)
    one.setClip(True)
    self.assertAnswer(one.clip(), True)
    self.assertAnswer(
        one.flags(),
        QQuickItem.Flags.ItemClipsChildrenToShape |
        QQuickItem.Flags.ItemIsViewport)
    other.setClip(False)

  def test_set_state(self) -> None:
    """What 'setState' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setState(const QString &a0)
    one.setState('Hello World')
    self.assertAnswer(one.state(), 'Hello World')
    other.setState('abcdefgh')
    self.assertAnswer(other.state(), 'abcdefgh')

  def test_set_baseline_offset(self) -> None:
    """What 'setBaselineOffset' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setBaselineOffset(qreal a0)
    one.setBaselineOffset(1.5)
    self.assertAnswer(one.baselineOffset(), 1.5)
    other.setBaselineOffset(0.25)
    self.assertAnswer(other.baselineOffset(), 0.25)

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setX(qreal a0)
    one.setX(1.5)
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(one.position(), QPointF(1.5, 0.0))
    other.setX(0.25)
    self.assertAnswer(other.x(), 0.25)
    self.assertAnswer(other.position(), QPointF(0.25, 0.0))

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setY(qreal a0)
    one.setY(1.5)
    self.assertAnswer(one.y(), 1.5)
    self.assertAnswer(one.position(), QPointF(0.0, 1.5))
    other.setY(0.25)
    self.assertAnswer(other.y(), 0.25)
    self.assertAnswer(other.position(), QPointF(0.0, 0.25))

  def test_set_position(self) -> None:
    """What 'setPosition' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setPosition(const QPointF &a0)
    one.setPosition(QPointF(1.5, -2.0))
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(one.y(), -2.0)
    self.assertAnswer(one.position(), QPointF(1.5, -2.0))
    other.setPosition(QPointF(-0.75, 3.25))
    self.assertAnswer(other.x(), -0.75)
    self.assertAnswer(other.y(), 3.25)
    self.assertAnswer(other.position(), QPointF(-0.75, 3.25))

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setWidth(qreal a0)
    one.setWidth(1.5)
    self.assertAnswer(one.width(), 1.5)
    self.assertAnswer(one.size(), QSizeF(1.5, 0.0))
    self.assertAnswer(one.transformOriginPoint(), QPointF(0.75, 0.0))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 1.5, 0.0))
    self.assertAnswer(one.clipRect(), QRectF(0.0, 0.0, 1.5, 0.0))
    self.assertAnswer(one.widthValid(), True)
    other.setWidth(0.25)
    self.assertAnswer(other.width(), 0.25)
    self.assertAnswer(other.size(), QSizeF(0.25, 0.0))
    self.assertAnswer(other.transformOriginPoint(), QPointF(0.125, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.25, 0.0))
    self.assertAnswer(other.clipRect(), QRectF(0.0, 0.0, 0.25, 0.0))
    self.assertAnswer(other.widthValid(), True)

  def test_set_implicit_width(self) -> None:
    """What 'setImplicitWidth' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setImplicitWidth(qreal a0)
    one.setImplicitWidth(1.5)
    self.assertAnswer(one.width(), 1.5)
    self.assertAnswer(one.implicitWidth(), 1.5)
    self.assertAnswer(one.size(), QSizeF(1.5, 0.0))
    self.assertAnswer(one.transformOriginPoint(), QPointF(0.75, 0.0))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 1.5, 0.0))
    self.assertAnswer(one.clipRect(), QRectF(0.0, 0.0, 1.5, 0.0))
    other.setImplicitWidth(0.25)
    self.assertAnswer(other.width(), 0.25)
    self.assertAnswer(other.implicitWidth(), 0.25)
    self.assertAnswer(other.size(), QSizeF(0.25, 0.0))
    self.assertAnswer(other.transformOriginPoint(), QPointF(0.125, 0.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.25, 0.0))
    self.assertAnswer(other.clipRect(), QRectF(0.0, 0.0, 0.25, 0.0))

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setHeight(qreal a0)
    one.setHeight(1.5)
    self.assertAnswer(one.height(), 1.5)
    self.assertAnswer(one.size(), QSizeF(0.0, 1.5))
    self.assertAnswer(one.transformOriginPoint(), QPointF(0.0, 0.75))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 1.5))
    self.assertAnswer(one.clipRect(), QRectF(0.0, 0.0, 0.0, 1.5))
    self.assertAnswer(one.heightValid(), True)
    other.setHeight(0.25)
    self.assertAnswer(other.height(), 0.25)
    self.assertAnswer(other.size(), QSizeF(0.0, 0.25))
    self.assertAnswer(other.transformOriginPoint(), QPointF(0.0, 0.125))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.25))
    self.assertAnswer(other.clipRect(), QRectF(0.0, 0.0, 0.0, 0.25))
    self.assertAnswer(other.heightValid(), True)

  def test_set_implicit_height(self) -> None:
    """What 'setImplicitHeight' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setImplicitHeight(qreal a0)
    one.setImplicitHeight(1.5)
    self.assertAnswer(one.height(), 1.5)
    self.assertAnswer(one.implicitHeight(), 1.5)
    self.assertAnswer(one.size(), QSizeF(0.0, 1.5))
    self.assertAnswer(one.transformOriginPoint(), QPointF(0.0, 0.75))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 0.0, 1.5))
    self.assertAnswer(one.clipRect(), QRectF(0.0, 0.0, 0.0, 1.5))
    other.setImplicitHeight(0.25)
    self.assertAnswer(other.height(), 0.25)
    self.assertAnswer(other.implicitHeight(), 0.25)
    self.assertAnswer(other.size(), QSizeF(0.0, 0.25))
    self.assertAnswer(other.transformOriginPoint(), QPointF(0.0, 0.125))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.25))
    self.assertAnswer(other.clipRect(), QRectF(0.0, 0.0, 0.0, 0.25))

  def test_set_size(self) -> None:
    """What 'setSize' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setSize(const QSizeF &size)
    one.setSize(QSizeF(2.5, 4.0))
    self.assertAnswer(one.width(), 2.5)
    self.assertAnswer(one.height(), 4.0)
    self.assertAnswer(one.size(), QSizeF(2.5, 4.0))
    self.assertAnswer(one.transformOriginPoint(), QPointF(1.25, 2.0))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 2.5, 4.0))
    self.assertAnswer(one.clipRect(), QRectF(0.0, 0.0, 2.5, 4.0))
    self.assertAnswer(one.widthValid(), True)
    self.assertAnswer(one.heightValid(), True)
    other.setSize(QSizeF(6.25, 1.5))
    self.assertAnswer(other.width(), 6.25)
    self.assertAnswer(other.height(), 1.5)
    self.assertAnswer(other.size(), QSizeF(6.25, 1.5))
    self.assertAnswer(other.transformOriginPoint(), QPointF(3.125, 0.75))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 6.25, 1.5))
    self.assertAnswer(other.clipRect(), QRectF(0.0, 0.0, 6.25, 1.5))
    self.assertAnswer(other.widthValid(), True)
    self.assertAnswer(other.heightValid(), True)

  def test_set_transform_origin(self) -> None:
    """What 'setTransformOrigin' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setTransformOrigin(TransformOrigin a0)
    one.setTransformOrigin(QQuickItem.TransformOrigin.Top)
    self.assertAnswer(one.transformOrigin(), QQuickItem.TransformOrigin.Top)
    other.setTransformOrigin(QQuickItem.TransformOrigin.BottomRight)
    self.assertAnswer(
        other.transformOrigin(), QQuickItem.TransformOrigin.BottomRight)

  def test_set_transform_origin_point(self) -> None:
    """What 'setTransformOriginPoint' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setTransformOriginPoint(const QPointF &a0)
    one.setTransformOriginPoint(QPointF(1.5, -2.0))
    self.assertAnswer(one.transformOriginPoint(), QPointF(1.5, -2.0))
    other.setTransformOriginPoint(QPointF(-0.75, 3.25))
    self.assertAnswer(other.transformOriginPoint(), QPointF(-0.75, 3.25))

  def test_set_z(self) -> None:
    """What 'setZ' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setZ(qreal a0)
    one.setZ(1.5)
    self.assertAnswer(one.z(), 1.5)
    other.setZ(0.25)
    self.assertAnswer(other.z(), 0.25)

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setRotation(qreal a0)
    one.setRotation(1.5)
    self.assertAnswer(one.rotation(), 1.5)
    other.setRotation(0.25)
    self.assertAnswer(other.rotation(), 0.25)

  def test_set_scale(self) -> None:
    """What 'setScale' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setScale(qreal a0)
    one.setScale(1.5)
    self.assertAnswer(one.scale(), 1.5)
    other.setScale(0.25)
    self.assertAnswer(other.scale(), 0.25)

  def test_set_opacity(self) -> None:
    """What 'setOpacity' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setOpacity(qreal a0)
    one.setOpacity(1.5)
    other.setOpacity(0.25)
    self.assertAnswer(other.opacity(), 0.25)

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setVisible(bool a0)
    one.setVisible(True)
    other.setVisible(False)
    self.assertAnswer(other.isVisible(), False)

  def test_set_enabled(self) -> None:
    """What 'setEnabled' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setEnabled(bool a0)
    one.setEnabled(True)
    other.setEnabled(False)
    self.assertAnswer(other.isEnabled(), False)

  def test_set_smooth(self) -> None:
    """What 'setSmooth' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setSmooth(bool a0)
    one.setSmooth(True)
    other.setSmooth(False)
    self.assertAnswer(other.smooth(), False)

  def test_set_active_focus_on_tab(self) -> None:
    """What 'setActiveFocusOnTab' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setActiveFocusOnTab(bool a0)
    one.setActiveFocusOnTab(True)
    self.assertAnswer(one.activeFocusOnTab(), True)
    self.assertAnswer(one.focusPolicy(), Qt.FocusPolicy.TabFocus)
    other.setActiveFocusOnTab(False)

  def test_set_antialiasing(self) -> None:
    """What 'setAntialiasing' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setAntialiasing(bool a0)
    one.setAntialiasing(True)
    self.assertAnswer(one.antialiasing(), True)
    other.setAntialiasing(False)

  def test_set_flag(self) -> None:
    """What 'setFlag' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setFlag(Flag flag, bool enabled)
    one.setFlag(QQuickItem.Flag.ItemClipsChildrenToShape, True)
    self.assertAnswer(one.clip(), True)
    self.assertAnswer(one.flags(), QQuickItem.Flags.ItemClipsChildrenToShape)
    other.setFlag(QQuickItem.Flag.ItemObservesViewport, False)
    one.setFlag(QQuickItem.Flag.ItemClipsChildrenToShape)

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setFlags(Flags flags)
    one.setFlags(QQuickItem.Flags.ItemClipsChildrenToShape)
    self.assertAnswer(one.clip(), True)
    self.assertAnswer(one.flags(), QQuickItem.Flags.ItemClipsChildrenToShape)
    other.setFlags(QQuickItem.Flags.ItemObservesViewport)
    self.assertAnswer(other.flags(), QQuickItem.Flags.ItemObservesViewport)

  def test_set_focus(self) -> None:
    """What 'setFocus' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setFocus(bool a0)
    one.setFocus(True)
    self.assertAnswer(one.hasFocus(), True)
    other.setFocus(False)
    #  void QQuickItem::setFocus(bool focus, Qt::FocusReason reason)
    one.setFocus(True, Qt.FocusReason.TabFocusReason)
    other.setFocus(False, Qt.FocusReason.NoFocusReason)

  def test_set_focus_policy(self) -> None:
    """What 'setFocusPolicy' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setFocusPolicy(Qt::FocusPolicy policy)
    one.setFocusPolicy(Qt.FocusPolicy.TabFocus)
    self.assertAnswer(one.activeFocusOnTab(), True)
    self.assertAnswer(one.focusPolicy(), Qt.FocusPolicy.TabFocus)
    other.setFocusPolicy(Qt.FocusPolicy.WheelFocus)
    self.assertAnswer(other.activeFocusOnTab(), True)
    self.assertAnswer(other.focusPolicy(), Qt.FocusPolicy.WheelFocus)

  def test_set_accepted_mouse_buttons(self) -> None:
    """What 'setAcceptedMouseButtons' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setAcceptedMouseButtons(Qt::MouseButtons buttons)
    one.setAcceptedMouseButtons(Qt.MouseButtons.LeftButton)
    self.assertAnswer(one.acceptedMouseButtons(), Qt.MouseButtons.LeftButton)
    other.setAcceptedMouseButtons(Qt.MouseButtons.MouseButtonMask)
    self.assertAnswer(
        other.acceptedMouseButtons(), Qt.MouseButtons.MouseButtonMask)

  def test_set_accept_hover_events(self) -> None:
    """What 'setAcceptHoverEvents' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setAcceptHoverEvents(bool enabled)
    one.setAcceptHoverEvents(True)
    self.assertAnswer(one.acceptHoverEvents(), True)
    other.setAcceptHoverEvents(False)

  def test_set_accept_touch_events(self) -> None:
    """What 'setAcceptTouchEvents' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setAcceptTouchEvents(bool accept)
    one.setAcceptTouchEvents(True)
    self.assertAnswer(one.acceptTouchEvents(), True)
    other.setAcceptTouchEvents(False)

  def test_set_cursor(self) -> None:
    """What 'setCursor' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setCursor(const QCursor &cursor)
    one.setCursor(QCursor(Qt.CursorShape.CrossCursor))
    other.setCursor(QCursor(Qt.CursorShape.WaitCursor))

  def test_set_keep_mouse_grab(self) -> None:
    """What 'setKeepMouseGrab' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setKeepMouseGrab(bool a0)
    one.setKeepMouseGrab(True)
    self.assertAnswer(one.keepMouseGrab(), True)
    other.setKeepMouseGrab(False)

  def test_set_filters_child_mouse_events(self) -> None:
    """What 'setFiltersChildMouseEvents' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setFiltersChildMouseEvents(bool filter)
    one.setFiltersChildMouseEvents(True)
    self.assertAnswer(one.filtersChildMouseEvents(), True)
    other.setFiltersChildMouseEvents(False)

  def test_set_keep_touch_grab(self) -> None:
    """What 'setKeepTouchGrab' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setKeepTouchGrab(bool a0)
    one.setKeepTouchGrab(True)
    self.assertAnswer(one.keepTouchGrab(), True)
    other.setKeepTouchGrab(False)

  def test_set_containment_mask(self) -> None:
    """What 'setContainmentMask' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setContainmentMask(QObject *mask)
    mask = QObject()
    one.setContainmentMask(mask)
    mask2 = QObject()
    other.setContainmentMask(mask2)

  def test_set_mutability_group(self) -> None:
    """What 'setMutabilityGroup' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setMutabilityGroup(int mutabilityGroup)
    one.setMutabilityGroup(2)
    self.assertAnswer(one.mutabilityGroup(), 2)
    other.setMutabilityGroup(3)
    self.assertAnswer(other.mutabilityGroup(), 3)

  def test_set_implicit_size(self) -> None:
    """What 'setImplicitSize' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::setImplicitSize(qreal a0, qreal a1)
    one.setImplicitSize(1.5, 0.25)
    self.assertAnswer(one.width(), 1.5)
    self.assertAnswer(one.implicitWidth(), 1.5)
    self.assertAnswer(one.height(), 0.25)
    self.assertAnswer(one.implicitHeight(), 0.25)
    self.assertAnswer(one.size(), QSizeF(1.5, 0.25))
    self.assertAnswer(one.transformOriginPoint(), QPointF(0.75, 0.125))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 1.5, 0.25))
    self.assertAnswer(one.clipRect(), QRectF(0.0, 0.0, 1.5, 0.25))
    other.setImplicitSize(0.25, 3.0)
    self.assertAnswer(other.width(), 0.25)
    self.assertAnswer(other.implicitWidth(), 0.25)
    self.assertAnswer(other.height(), 3.0)
    self.assertAnswer(other.implicitHeight(), 3.0)
    self.assertAnswer(other.size(), QSizeF(0.25, 3.0))
    self.assertAnswer(other.transformOriginPoint(), QPointF(0.125, 1.5))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 0.25, 3.0))
    self.assertAnswer(other.clipRect(), QRectF(0.0, 0.0, 0.25, 3.0))

  def test_made(self) -> None:
    """What a new QQuickItem answers."""
    #  QQuickItem::QQuickItem(QQuickItem *parent)
    parent = QQuickItem()
    made = QQuickItem(parent)
    parent2 = QQuickItem()
    made = QQuickItem(parent2)
    made = QQuickItem()

  def test_stack_before(self) -> None:
    """What 'stackBefore' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::stackBefore(const QQuickItem *a0)
    one.stackBefore(other)
    other.stackBefore(one)

  def test_stack_after(self) -> None:
    """What 'stackAfter' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::stackAfter(const QQuickItem *a0)
    one.stackAfter(other)
    other.stackAfter(one)

  def test_children_rect(self) -> None:
    """What 'childrenRect' answers."""
    one, other = self.one, self.other
    #  QRectF QQuickItem::childrenRect()
    self.assertAnswer(one.childrenRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.childrenRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_reset_width(self) -> None:
    """What 'resetWidth' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::resetWidth()
    one.resetWidth()
    other.resetWidth()

  def test_reset_height(self) -> None:
    """What 'resetHeight' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::resetHeight()
    one.resetHeight()
    other.resetHeight()

  def test_reset_antialiasing(self) -> None:
    """What 'resetAntialiasing' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::resetAntialiasing()
    one.resetAntialiasing()
    other.resetAntialiasing()

  def test_unset_cursor(self) -> None:
    """What 'unsetCursor' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::unsetCursor()
    one.unsetCursor()
    other.unsetCursor()

  def test_grab_mouse(self) -> None:
    """What 'grabMouse' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::grabMouse()
    one.grabMouse()
    other.grabMouse()

  def test_ungrab_mouse(self) -> None:
    """What 'ungrabMouse' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::ungrabMouse()
    one.ungrabMouse()
    other.ungrabMouse()

  def test_ungrab_touch_points(self) -> None:
    """What 'ungrabTouchPoints' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::ungrabTouchPoints()
    one.ungrabTouchPoints()
    other.ungrabTouchPoints()

  def test_grab_to_image(self) -> None:
    """What 'grabToImage' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::grabToImage(const QJSValue &callback, const QSize
    #      &targetSize)
    self.assertAnswer(
        one.grabToImage(
            QJSValue(QJSValue.SpecialValue.UndefinedValue), QSize(30, 20)),
        False)
    self.assertAnswer(other.grabToImage(QJSValue(), QSize(7, 45)), False)
    self.assertAnswer(
        one.grabToImage(
            QJSValue(QJSValue.SpecialValue.UndefinedValue), QSize(16, 12)),
        False)
    self.assertAnswer(other.grabToImage(QJSValue(), QSize(30, 20)), False)
    self.assertAnswer(
        one.grabToImage(QJSValue(QJSValue.SpecialValue.UndefinedValue)),
        False)
    #  QSharedPointer<QQuickItemGrabResult> QQuickItem::grabToImage(const
    #      QSize &targetSize)
    one.grabToImage(QSize(30, 20))
    other.grabToImage(QSize(7, 45))
    one.grabToImage()

  def test_polish(self) -> None:
    """What 'polish' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::polish()
    one.polish()
    other.polish()

  def test_force_active_focus(self) -> None:
    """What 'forceActiveFocus' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::forceActiveFocus()
    one.forceActiveFocus()
    self.assertAnswer(one.hasFocus(), True)
    other.forceActiveFocus()
    self.assertAnswer(other.hasFocus(), True)
    #  void QQuickItem::forceActiveFocus(Qt::FocusReason reason)
    one.forceActiveFocus(Qt.FocusReason.TabFocusReason)
    other.forceActiveFocus(Qt.FocusReason.NoFocusReason)

  def test_next_item_in_focus_chain(self) -> None:
    """What 'nextItemInFocusChain' answers."""
    one, other = self.one, self.other
    #  QQuickItem *QQuickItem::nextItemInFocusChain(bool forward)
    self.assertIs(type(one.nextItemInFocusChain(True)), QQuickItem)
    self.assertIs(type(other.nextItemInFocusChain(False)), QQuickItem)
    self.assertIs(type(one.nextItemInFocusChain()), QQuickItem)

  def test_ensure_polished(self) -> None:
    """What 'ensurePolished' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::ensurePolished()
    one.ensurePolished()
    other.ensurePolished()

  def test_dump_item_tree(self) -> None:
    """What 'dumpItemTree' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::dumpItemTree() const
    one.dumpItemTree()
    other.dumpItemTree()

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::update()
    one.update()
    other.update()

  def test_children_rect_changed(self) -> None:
    """What 'childrenRectChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::childrenRectChanged(const QRectF &a0)
    self.assertEmits(
        one.childrenRectChanged,
        (QRectF(1.5, 2.0, 40.0, 30.5),),
        (QRectF(1.5, 2.0, 40.0, 30.5),))
    self.assertEmits(
        other.childrenRectChanged,
        (QRectF(-5.25, 10.0, 25.0, 15.0),),
        (QRectF(-5.25, 10.0, 25.0, 15.0),))

  def test_baseline_offset_changed(self) -> None:
    """What 'baselineOffsetChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::baselineOffsetChanged(qreal a0)
    self.assertEmits(one.baselineOffsetChanged, (1.5,), (1.5,))
    self.assertEmits(other.baselineOffsetChanged, (0.25,), (0.25,))

  def test_state_changed(self) -> None:
    """What 'stateChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::stateChanged(const QString &a0)
    self.assertEmits(one.stateChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.stateChanged, ('abcdefgh',), ('abcdefgh',))

  def test_focus_changed(self) -> None:
    """What 'focusChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::focusChanged(bool a0)
    self.assertEmits(one.focusChanged, (True,), (True,))
    self.assertEmits(other.focusChanged, (False,), (False,))

  def test_active_focus_changed(self) -> None:
    """What 'activeFocusChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::activeFocusChanged(bool a0)
    self.assertEmits(one.activeFocusChanged, (True,), (True,))
    self.assertEmits(other.activeFocusChanged, (False,), (False,))

  def test_focus_policy_changed(self) -> None:
    """What 'focusPolicyChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::focusPolicyChanged(Qt::FocusPolicy a0)
    self.assertEmits(
        one.focusPolicyChanged,
        (Qt.FocusPolicy.TabFocus,),
        (Qt.FocusPolicy.TabFocus,))
    self.assertEmits(
        other.focusPolicyChanged,
        (Qt.FocusPolicy.WheelFocus,),
        (Qt.FocusPolicy.WheelFocus,))

  def test_active_focus_on_tab_changed(self) -> None:
    """What 'activeFocusOnTabChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::activeFocusOnTabChanged(bool a0)
    self.assertEmits(one.activeFocusOnTabChanged, (True,), (True,))
    self.assertEmits(other.activeFocusOnTabChanged, (False,), (False,))

  def test_parent_changed(self) -> None:
    """What 'parentChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::parentChanged(QQuickItem *a0)
    a0 = QQuickItem()
    self.assertEmits(one.parentChanged, (a0,), (a0,))
    a02 = QQuickItem()
    self.assertEmits(other.parentChanged, (a02,), (a02,))

  def test_transform_origin_changed(self) -> None:
    """What 'transformOriginChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::transformOriginChanged(TransformOrigin a0)
    self.assertEmits(
        one.transformOriginChanged,
        (QQuickItem.TransformOrigin.Top,),
        (QQuickItem.TransformOrigin.Top,))
    self.assertEmits(
        other.transformOriginChanged,
        (QQuickItem.TransformOrigin.BottomRight,),
        (QQuickItem.TransformOrigin.BottomRight,))

  def test_smooth_changed(self) -> None:
    """What 'smoothChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::smoothChanged(bool a0)
    self.assertEmits(one.smoothChanged, (True,), (True,))
    self.assertEmits(other.smoothChanged, (False,), (False,))

  def test_antialiasing_changed(self) -> None:
    """What 'antialiasingChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::antialiasingChanged(bool a0)
    self.assertEmits(one.antialiasingChanged, (True,), (True,))
    self.assertEmits(other.antialiasingChanged, (False,), (False,))

  def test_clip_changed(self) -> None:
    """What 'clipChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::clipChanged(bool a0)
    self.assertEmits(one.clipChanged, (True,), (True,))
    self.assertEmits(other.clipChanged, (False,), (False,))

  def test_children_changed(self) -> None:
    """What 'childrenChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::childrenChanged()
    self.assertEmits(one.childrenChanged, (), ())
    self.assertEmits(other.childrenChanged, (), ())

  def test_opacity_changed(self) -> None:
    """What 'opacityChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::opacityChanged()
    self.assertEmits(one.opacityChanged, (), ())
    self.assertEmits(other.opacityChanged, (), ())

  def test_enabled_changed(self) -> None:
    """What 'enabledChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::enabledChanged()
    self.assertEmits(one.enabledChanged, (), ())
    self.assertEmits(other.enabledChanged, (), ())

  def test_visible_changed(self) -> None:
    """What 'visibleChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::visibleChanged()
    self.assertEmits(one.visibleChanged, (), ())
    self.assertEmits(other.visibleChanged, (), ())

  def test_visible_children_changed(self) -> None:
    """What 'visibleChildrenChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::visibleChildrenChanged()
    self.assertEmits(one.visibleChildrenChanged, (), ())
    self.assertEmits(other.visibleChildrenChanged, (), ())

  def test_rotation_changed(self) -> None:
    """What 'rotationChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::rotationChanged()
    self.assertEmits(one.rotationChanged, (), ())
    self.assertEmits(other.rotationChanged, (), ())

  def test_scale_changed(self) -> None:
    """What 'scaleChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::scaleChanged()
    self.assertEmits(one.scaleChanged, (), ())
    self.assertEmits(other.scaleChanged, (), ())

  def test_x_changed(self) -> None:
    """What 'xChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::xChanged()
    self.assertEmits(one.xChanged, (), ())
    self.assertEmits(other.xChanged, (), ())

  def test_y_changed(self) -> None:
    """What 'yChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::yChanged()
    self.assertEmits(one.yChanged, (), ())
    self.assertEmits(other.yChanged, (), ())

  def test_width_changed(self) -> None:
    """What 'widthChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::widthChanged()
    self.assertEmits(one.widthChanged, (), ())
    self.assertEmits(other.widthChanged, (), ())

  def test_height_changed(self) -> None:
    """What 'heightChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::heightChanged()
    self.assertEmits(one.heightChanged, (), ())
    self.assertEmits(other.heightChanged, (), ())

  def test_z_changed(self) -> None:
    """What 'zChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::zChanged()
    self.assertEmits(one.zChanged, (), ())
    self.assertEmits(other.zChanged, (), ())

  def test_implicit_width_changed(self) -> None:
    """What 'implicitWidthChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::implicitWidthChanged()
    self.assertEmits(one.implicitWidthChanged, (), ())
    self.assertEmits(other.implicitWidthChanged, (), ())

  def test_implicit_height_changed(self) -> None:
    """What 'implicitHeightChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::implicitHeightChanged()
    self.assertEmits(one.implicitHeightChanged, (), ())
    self.assertEmits(other.implicitHeightChanged, (), ())

  def test_containment_mask_changed(self) -> None:
    """What 'containmentMaskChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::containmentMaskChanged()
    self.assertEmits(one.containmentMaskChanged, (), ())
    self.assertEmits(other.containmentMaskChanged, (), ())

  def test_palette_changed(self) -> None:
    """What 'paletteChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::paletteChanged()
    self.assertEmits(one.paletteChanged, (), ())
    self.assertEmits(other.paletteChanged, (), ())

  def test_palette_created(self) -> None:
    """What 'paletteCreated' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::paletteCreated()
    self.assertEmits(one.paletteCreated, (), ())
    self.assertEmits(other.paletteCreated, (), ())

  def test_mutability_group_changed(self) -> None:
    """What 'mutabilityGroupChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::mutabilityGroupChanged(int group)
    self.assertEmits(one.mutabilityGroupChanged, (2,), (2,))
    self.assertEmits(other.mutabilityGroupChanged, (3,), (3,))

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)

  def test_geometry_change(self) -> None:
    """What 'geometryChange' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::geometryChange(const QRectF &newGeometry, const
    #      QRectF &oldGeometry)
    one.geometryChange(
        QRectF(1.5, 2.0, 40.0, 30.5), QRectF(-5.25, 10.0, 25.0, 15.0))
    other.geometryChange(
        QRectF(-5.25, 10.0, 25.0, 15.0), QRectF(20.0, 8.5, 12.25, 60.0))

  def test_update_input_method(self) -> None:
    """What 'updateInputMethod' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::updateInputMethod(Qt::InputMethodQueries queries)
    one.updateInputMethod(Qt.InputMethodQueries.ImEnabled)
    other.updateInputMethod(Qt.InputMethodQueries.ImQueryAll)
    one.updateInputMethod()

  def test_class_begin(self) -> None:
    """What 'classBegin' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::classBegin()
    one.classBegin()
    self.assertAnswer(one.isComponentComplete(), False)
    other.classBegin()
    self.assertAnswer(other.isComponentComplete(), False)

  def test_component_complete(self) -> None:
    """What 'componentComplete' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::componentComplete()
    one.componentComplete()
    other.componentComplete()

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::keyPressEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(event)

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::keyReleaseEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(event)

  def test_input_method_event(self) -> None:
    """What 'inputMethodEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::inputMethodEvent(QInputMethodEvent *a0)
    a0 = QInputMethodEvent()
    one.inputMethodEvent(a0)
    a0 = QInputMethodEvent()
    other.inputMethodEvent(a0)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::focusInEvent(QFocusEvent *a0)
    a0 = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(a0)
    a0 = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(a0)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::focusOutEvent(QFocusEvent *a0)
    a0 = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(a0)
    a0 = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(a0)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::mousePressEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mousePressEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mousePressEvent(event)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::mouseMoveEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseMoveEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseMoveEvent(event)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::mouseReleaseEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseReleaseEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseReleaseEvent(event)

  def test_mouse_double_click_event(self) -> None:
    """What 'mouseDoubleClickEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::mouseDoubleClickEvent(QMouseEvent *event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonPress,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.mouseDoubleClickEvent(event)
    event = QMouseEvent(
        QEvent.Type.MouseButtonRelease,
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        Qt.MouseButton.LeftButton,
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.ShiftModifier)
    other.mouseDoubleClickEvent(event)

  def test_mouse_ungrab_event(self) -> None:
    """What 'mouseUngrabEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::mouseUngrabEvent()
    one.mouseUngrabEvent()
    other.mouseUngrabEvent()

  def test_touch_ungrab_event(self) -> None:
    """What 'touchUngrabEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::touchUngrabEvent()
    one.touchUngrabEvent()
    other.touchUngrabEvent()

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::wheelEvent(QWheelEvent *event)
    event = QWheelEvent(
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPoint(0, 0),
        QPoint(0, 120),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    one.wheelEvent(event)
    event = QWheelEvent(
        QPointF(3.0, 4.5),
        QPointF(13.0, 14.5),
        QPoint(0, 0),
        QPoint(0, -240),
        Qt.MouseButton.NoButton,
        Qt.KeyboardModifier.NoModifier,
        Qt.ScrollPhase.NoScrollPhase,
        False)
    other.wheelEvent(event)

  def test_touch_event(self) -> None:
    """What 'touchEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::touchEvent(QTouchEvent *event)
    event = QTouchEvent(QEvent.Type.TouchBegin)
    one.touchEvent(event)
    event = QTouchEvent(QEvent.Type.TouchEnd)
    other.touchEvent(event)

  def test_hover_enter_event(self) -> None:
    """What 'hoverEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::hoverEnterEvent(QHoverEvent *event)
    event = QHoverEvent(
        QEvent.Type.HoverMove,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPointF(3.0, 4.5))
    one.hoverEnterEvent(event)
    event = QHoverEvent(
        QEvent.Type.HoverMove,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPointF(3.0, 4.5))
    other.hoverEnterEvent(event)

  def test_hover_move_event(self) -> None:
    """What 'hoverMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::hoverMoveEvent(QHoverEvent *event)
    event = QHoverEvent(
        QEvent.Type.HoverMove,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPointF(3.0, 4.5))
    one.hoverMoveEvent(event)
    event = QHoverEvent(
        QEvent.Type.HoverMove,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPointF(3.0, 4.5))
    other.hoverMoveEvent(event)

  def test_hover_leave_event(self) -> None:
    """What 'hoverLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::hoverLeaveEvent(QHoverEvent *event)
    event = QHoverEvent(
        QEvent.Type.HoverMove,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPointF(3.0, 4.5))
    one.hoverLeaveEvent(event)
    event = QHoverEvent(
        QEvent.Type.HoverMove,
        QPointF(1.5, 2.0),
        QPointF(11.5, 12.0),
        QPointF(3.0, 4.5))
    other.hoverLeaveEvent(event)

  def test_drag_enter_event(self) -> None:
    """What 'dragEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::dragEnterEvent(QDragEnterEvent *a0)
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
    #  void QQuickItem::dragMoveEvent(QDragMoveEvent *a0)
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
    #  void QQuickItem::dragLeaveEvent(QDragLeaveEvent *a0)
    a0 = QDragLeaveEvent()
    one.dragLeaveEvent(a0)
    a0 = QDragLeaveEvent()
    other.dragLeaveEvent(a0)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::dropEvent(QDropEvent *a0)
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

  def test_child_mouse_event_filter(self) -> None:
    """What 'childMouseEventFilter' answers."""
    one, other = self.one, self.other
    #  bool QQuickItem::childMouseEventFilter(QQuickItem *a0, QEvent *a1)
    a0 = QQuickItem()
    a1 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.childMouseEventFilter(a0, a1), False)
    a02 = QQuickItem()
    a1 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.childMouseEventFilter(a02, a1), False)
    a03 = QQuickItem()
    a1 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.childMouseEventFilter(a03, a1), False)
    a04 = QQuickItem()
    a1 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.childMouseEventFilter(a04, a1), False)

  def test_release_resources(self) -> None:
    """What 'releaseResources' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::releaseResources()
    one.releaseResources()
    other.releaseResources()

  def test_update_polish(self) -> None:
    """What 'updatePolish' answers."""
    one, other = self.one, self.other
    #  void QQuickItem::updatePolish()
    one.updatePolish()
    other.updatePolish()

  def test_transform(self) -> None:
    """What 'transform' answers."""
    one, other = self.one, self.other
    #  QQmlListProperty<QQuickTransform> QQuickItem::transform()
    one.transform()
    other.transform()

class TestQQuickItemOfQt(TestQQuickItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
