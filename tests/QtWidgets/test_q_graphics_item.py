"""
TestQGraphicsItem asks each function of QGraphicsItem what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QList, QPointF, QRect, QRectF, QSize
from cutienator.QtCore import QVariant, Qt
from cutienator.QtGui import QCursor, QFocusEvent, QInputMethodEvent
from cutienator.QtGui import QKeyEvent, QPainter, QPainterPath, QPixmap
from cutienator.QtGui import QPolygonF, QRegion, QTransform
from cutienator.QtWidgets import QApplication, QGraphicsBlurEffect
from cutienator.QtWidgets import QGraphicsItem, QGraphicsRectItem
from cutienator.QtWidgets import QGraphicsRotation
from cutienator.QtWidgets import QGraphicsSceneContextMenuEvent
from cutienator.QtWidgets import QGraphicsSceneDragDropEvent
from cutienator.QtWidgets import QGraphicsSceneHoverEvent
from cutienator.QtWidgets import QGraphicsSceneMouseEvent
from cutienator.QtWidgets import QGraphicsSceneWheelEvent, QGraphicsTransform
from cutienator.QtWidgets import QStyleOptionGraphicsItem, QWidget

from tests.charon_test import CharonTest


class TestQGraphicsItem(CharonTest):
  """The functions of QGraphicsItem."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    self.other = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))

  def test_scene(self) -> None:
    """What 'scene' answers."""
    one, other = self.one, self.other
    #  QGraphicsScene *QGraphicsItem::scene() const
    self.assertIsNone(one.scene())
    self.assertIsNone(other.scene())

  def test_parent_item(self) -> None:
    """What 'parentItem' answers."""
    one, other = self.one, self.other
    #  QGraphicsItem *QGraphicsItem::parentItem() const
    self.assertIsNone(one.parentItem())
    self.assertIsNone(other.parentItem())

  def test_top_level_item(self) -> None:
    """What 'topLevelItem' answers."""
    one, other = self.one, self.other
    #  QGraphicsItem *QGraphicsItem::topLevelItem() const
    self.assertIsNotNone(one.topLevelItem())
    self.assertIsNotNone(other.topLevelItem())

  def test_parent_object(self) -> None:
    """What 'parentObject' answers."""
    one, other = self.one, self.other
    #  QGraphicsObject *QGraphicsItem::parentObject() const
    self.assertIsNone(one.parentObject())
    self.assertIsNone(other.parentObject())

  def test_parent_widget(self) -> None:
    """What 'parentWidget' answers."""
    one, other = self.one, self.other
    #  QGraphicsWidget *QGraphicsItem::parentWidget() const
    self.assertIsNone(one.parentWidget())
    self.assertIsNone(other.parentWidget())

  def test_top_level_widget(self) -> None:
    """What 'topLevelWidget' answers."""
    one, other = self.one, self.other
    #  QGraphicsWidget *QGraphicsItem::topLevelWidget() const
    self.assertIsNone(one.topLevelWidget())
    self.assertIsNone(other.topLevelWidget())

  def test_window(self) -> None:
    """What 'window' answers."""
    one, other = self.one, self.other
    #  QGraphicsWidget *QGraphicsItem::window() const
    self.assertIsNone(one.window())
    self.assertIsNone(other.window())

  def test_panel(self) -> None:
    """What 'panel' answers."""
    one, other = self.one, self.other
    #  QGraphicsItem *QGraphicsItem::panel() const
    self.assertIsNone(one.panel())
    self.assertIsNone(other.panel())

  def test_child_items(self) -> None:
    """What 'childItems' answers."""
    one, other = self.one, self.other
    #  QList<QGraphicsItem *> QGraphicsItem::childItems() const
    self.assertEqual(len(one.childItems()), 0)
    self.assertEqual(len(other.childItems()), 0)

  def test_is_widget(self) -> None:
    """What 'isWidget' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::isWidget() const
    self.assertAnswer(one.isWidget(), False)
    self.assertAnswer(other.isWidget(), False)

  def test_is_window(self) -> None:
    """What 'isWindow' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::isWindow() const
    self.assertAnswer(one.isWindow(), False)
    self.assertAnswer(other.isWindow(), False)

  def test_is_panel(self) -> None:
    """What 'isPanel' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::isPanel() const
    self.assertAnswer(one.isPanel(), False)
    self.assertAnswer(other.isPanel(), False)

  def test_group(self) -> None:
    """What 'group' answers."""
    one, other = self.one, self.other
    #  QGraphicsItemGroup *QGraphicsItem::group() const
    self.assertIsNone(one.group())
    self.assertIsNone(other.group())

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  GraphicsItemFlags QGraphicsItem::flags() const
    self.assertAnswer(one.flags(), QGraphicsItem.GraphicsItemFlags(0))
    self.assertAnswer(other.flags(), QGraphicsItem.GraphicsItemFlags(0))

  def test_cache_mode(self) -> None:
    """What 'cacheMode' answers."""
    one, other = self.one, self.other
    #  CacheMode QGraphicsItem::cacheMode() const
    self.assertAnswer(one.cacheMode(), QGraphicsItem.CacheMode.NoCache)
    self.assertAnswer(other.cacheMode(), QGraphicsItem.CacheMode.NoCache)

  def test_panel_modality(self) -> None:
    """What 'panelModality' answers."""
    one, other = self.one, self.other
    #  PanelModality QGraphicsItem::panelModality() const
    self.assertAnswer(
        one.panelModality(), QGraphicsItem.PanelModality.NonModal)
    self.assertAnswer(
        other.panelModality(), QGraphicsItem.PanelModality.NonModal)

  def test_is_blocked_by_modal_panel(self) -> None:
    """What 'isBlockedByModalPanel' answers."""
    one = self.one
    #  bool QGraphicsItem::isBlockedByModalPanel(QGraphicsItem
    #      **blockingPanel) const
    self.assertAnswer(one.isBlockedByModalPanel(), False)

  def test_tool_tip(self) -> None:
    """What 'toolTip' answers."""
    one, other = self.one, self.other
    #  QString QGraphicsItem::toolTip() const
    self.assertAnswer(one.toolTip(), '')
    self.assertAnswer(other.toolTip(), '')

  def test_cursor(self) -> None:
    """What 'cursor' answers."""
    one, other = self.one, self.other
    #  QCursor QGraphicsItem::cursor() const
    given = one.cursor()
    self.assertIs(type(given), QCursor)
    given = other.cursor()
    self.assertIs(type(given), QCursor)

  def test_has_cursor(self) -> None:
    """What 'hasCursor' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::hasCursor() const
    self.assertAnswer(one.hasCursor(), False)
    self.assertAnswer(other.hasCursor(), False)

  def test_is_visible(self) -> None:
    """What 'isVisible' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::isVisible() const
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(other.isVisible(), True)

  def test_is_visible_to(self) -> None:
    """What 'isVisibleTo' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::isVisibleTo(const QGraphicsItem *parent) const
    self.assertAnswer(one.isVisibleTo(other), False)
    self.assertAnswer(other.isVisibleTo(one), False)
    self.assertAnswer(one.isVisibleTo(one), True)
    parent = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    self.assertAnswer(other.isVisibleTo(parent), False)

  def test_is_enabled(self) -> None:
    """What 'isEnabled' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::isEnabled() const
    self.assertAnswer(one.isEnabled(), True)
    self.assertAnswer(other.isEnabled(), True)

  def test_is_selected(self) -> None:
    """What 'isSelected' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::isSelected() const
    self.assertAnswer(one.isSelected(), False)
    self.assertAnswer(other.isSelected(), False)

  def test_accept_drops(self) -> None:
    """What 'acceptDrops' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::acceptDrops() const
    self.assertAnswer(one.acceptDrops(), False)
    self.assertAnswer(other.acceptDrops(), False)

  def test_opacity(self) -> None:
    """What 'opacity' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItem::opacity() const
    self.assertAnswer(one.opacity(), 1.0)
    self.assertAnswer(other.opacity(), 1.0)

  def test_effective_opacity(self) -> None:
    """What 'effectiveOpacity' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItem::effectiveOpacity() const
    self.assertAnswer(one.effectiveOpacity(), 1.0)
    self.assertAnswer(other.effectiveOpacity(), 1.0)

  def test_graphics_effect(self) -> None:
    """What 'graphicsEffect' answers."""
    one, other = self.one, self.other
    #  QGraphicsEffect *QGraphicsItem::graphicsEffect() const
    self.assertIsNone(one.graphicsEffect())
    self.assertIsNone(other.graphicsEffect())

  def test_accepted_mouse_buttons(self) -> None:
    """What 'acceptedMouseButtons' answers."""
    one, other = self.one, self.other
    #  Qt::MouseButtons QGraphicsItem::acceptedMouseButtons() const
    self.assertAnswer(
        one.acceptedMouseButtons(),
        Qt.MouseButtons.LeftButton |
        Qt.MouseButtons.RightButton |
        Qt.MouseButtons.MiddleButton |
        Qt.MouseButtons.BackButton |
        Qt.MouseButtons.ForwardButton)
    self.assertAnswer(
        other.acceptedMouseButtons(),
        Qt.MouseButtons.LeftButton |
        Qt.MouseButtons.RightButton |
        Qt.MouseButtons.MiddleButton |
        Qt.MouseButtons.BackButton |
        Qt.MouseButtons.ForwardButton)

  def test_accept_hover_events(self) -> None:
    """What 'acceptHoverEvents' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::acceptHoverEvents() const
    self.assertAnswer(one.acceptHoverEvents(), False)
    self.assertAnswer(other.acceptHoverEvents(), False)

  def test_accept_touch_events(self) -> None:
    """What 'acceptTouchEvents' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::acceptTouchEvents() const
    self.assertAnswer(one.acceptTouchEvents(), False)
    self.assertAnswer(other.acceptTouchEvents(), False)

  def test_filters_child_events(self) -> None:
    """What 'filtersChildEvents' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::filtersChildEvents() const
    self.assertAnswer(one.filtersChildEvents(), False)
    self.assertAnswer(other.filtersChildEvents(), False)

  def test_handles_child_events(self) -> None:
    """What 'handlesChildEvents' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::handlesChildEvents() const
    self.assertAnswer(one.handlesChildEvents(), False)
    self.assertAnswer(other.handlesChildEvents(), False)

  def test_is_active(self) -> None:
    """What 'isActive' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::isActive() const
    self.assertAnswer(one.isActive(), False)
    self.assertAnswer(other.isActive(), False)

  def test_has_focus(self) -> None:
    """What 'hasFocus' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::hasFocus() const
    self.assertAnswer(one.hasFocus(), False)
    self.assertAnswer(other.hasFocus(), False)

  def test_focus_proxy(self) -> None:
    """What 'focusProxy' answers."""
    one, other = self.one, self.other
    #  QGraphicsItem *QGraphicsItem::focusProxy() const
    self.assertIsNone(one.focusProxy())
    self.assertIsNone(other.focusProxy())

  def test_focus_item(self) -> None:
    """What 'focusItem' answers."""
    one, other = self.one, self.other
    #  QGraphicsItem *QGraphicsItem::focusItem() const
    self.assertIsNone(one.focusItem())
    self.assertIsNone(other.focusItem())

  def test_focus_scope_item(self) -> None:
    """What 'focusScopeItem' answers."""
    one, other = self.one, self.other
    #  QGraphicsItem *QGraphicsItem::focusScopeItem() const
    self.assertIsNone(one.focusScopeItem())
    self.assertIsNone(other.focusScopeItem())

  def test_pos(self) -> None:
    """What 'pos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsItem::pos() const
    self.assertAnswer(one.pos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.pos(), QPointF(0.0, 0.0))

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItem::x() const
    self.assertAnswer(one.x(), 0.0)
    self.assertAnswer(other.x(), 0.0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItem::y() const
    self.assertAnswer(one.y(), 0.0)
    self.assertAnswer(other.y(), 0.0)

  def test_scene_pos(self) -> None:
    """What 'scenePos' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsItem::scenePos() const
    self.assertAnswer(one.scenePos(), QPointF(0.0, 0.0))
    self.assertAnswer(other.scenePos(), QPointF(0.0, 0.0))

  def test_transform(self) -> None:
    """What 'transform' answers."""
    one, other = self.one, self.other
    #  QTransform QGraphicsItem::transform() const
    self.assertAnswer(
        one.transform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        other.transform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))

  def test_scene_transform(self) -> None:
    """What 'sceneTransform' answers."""
    one, other = self.one, self.other
    #  QTransform QGraphicsItem::sceneTransform() const
    self.assertAnswer(
        one.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        other.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))

  def test_device_transform(self) -> None:
    """What 'deviceTransform' answers."""
    one, other = self.one, self.other
    #  QTransform QGraphicsItem::deviceTransform(const QTransform
    #      &viewportTransform) const
    self.assertAnswer(
        one.deviceTransform(
            QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)),
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    self.assertAnswer(
        other.deviceTransform(
            QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)),
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))

  def test_item_transform(self) -> None:
    """What 'itemTransform' answers."""
    one, other = self.one, self.other
    #  QTransform QGraphicsItem::itemTransform(const QGraphicsItem *other,
    #      bool *ok) const
    self.assertAnswer(
        one.itemTransform(other),
        (QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), True))
    self.assertAnswer(
        other.itemTransform(one),
        (QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), True))

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItem::rotation() const
    self.assertAnswer(one.rotation(), 0.0)
    self.assertAnswer(other.rotation(), 0.0)

  def test_scale(self) -> None:
    """What 'scale' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItem::scale() const
    self.assertAnswer(one.scale(), 1.0)
    self.assertAnswer(other.scale(), 1.0)

  def test_transformations(self) -> None:
    """What 'transformations' answers."""
    one, other = self.one, self.other
    #  QList<QGraphicsTransform *> QGraphicsItem::transformations() const
    self.assertEqual(len(one.transformations()), 0)
    self.assertEqual(len(other.transformations()), 0)

  def test_transform_origin_point(self) -> None:
    """What 'transformOriginPoint' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsItem::transformOriginPoint() const
    self.assertAnswer(one.transformOriginPoint(), QPointF(0.0, 0.0))
    self.assertAnswer(other.transformOriginPoint(), QPointF(0.0, 0.0))

  def test_z_value(self) -> None:
    """What 'zValue' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItem::zValue() const
    self.assertAnswer(one.zValue(), 0.0)
    self.assertAnswer(other.zValue(), 0.0)

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsItem::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(1.0, -2.5, 41.0, 31.5))
    self.assertAnswer(other.boundingRect(), QRectF(-0.5, -0.5, 10.0, 2.0))

  def test_children_bounding_rect(self) -> None:
    """What 'childrenBoundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsItem::childrenBoundingRect() const
    self.assertAnswer(one.childrenBoundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(
        other.childrenBoundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_scene_bounding_rect(self) -> None:
    """What 'sceneBoundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsItem::sceneBoundingRect() const
    self.assertAnswer(one.sceneBoundingRect(), QRectF(1.0, -2.5, 41.0, 31.5))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-0.5, -0.5, 10.0, 2.0))

  def test_shape(self) -> None:
    """What 'shape' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsItem::shape() const
    given = one.shape()
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 42)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.0, -2.5, 41.0, 31.5))
    self.assertAnswer(
        given.controlPointRect(), QRectF(1.0, -2.5, 41.0, 31.5))
    self.assertAnswer(given.fillRule(), Qt.FillRule.WindingFill)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.elementCount(), 27)
    self.assertAnswer(given.length(), 429.8284271247462)
    given = other.shape()
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 42)
    self.assertAnswer(given.boundingRect(), QRectF(-0.5, -0.5, 10.0, 2.0))
    self.assertAnswer(
        given.controlPointRect(), QRectF(-0.5, -0.5, 10.0, 2.0))
    self.assertAnswer(given.fillRule(), Qt.FillRule.WindingFill)
    self.assertAnswer(given.isEmpty(), False)
    self.assertAnswer(given.elementCount(), 27)
    self.assertAnswer(given.length(), 66.82842712474618)

  def test_is_clipped(self) -> None:
    """What 'isClipped' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::isClipped() const
    self.assertAnswer(one.isClipped(), False)
    self.assertAnswer(other.isClipped(), False)

  def test_clip_path(self) -> None:
    """What 'clipPath' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsItem::clipPath() const
    given = one.clipPath()
    self.assertIs(type(given), QPainterPath)
    given = other.clipPath()
    self.assertIs(type(given), QPainterPath)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::contains(const QPointF &point) const
    self.assertAnswer(one.contains(QPointF(1.5, -2.0)), True)
    self.assertAnswer(other.contains(QPointF(-0.75, 3.25)), False)
    self.assertAnswer(one.contains(QPointF(4.0, 0.5)), True)
    self.assertAnswer(other.contains(QPointF(1.5, -2.0)), False)

  def test_collides_with_item(self) -> None:
    """What 'collidesWithItem' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::collidesWithItem(const QGraphicsItem *other,
    #      Qt::ItemSelectionMode mode) const
    self.assertAnswer(
        one.collidesWithItem(
            other, Qt.ItemSelectionMode.IntersectsItemShape),
        True)
    self.assertAnswer(
        other.collidesWithItem(
            one, Qt.ItemSelectionMode.IntersectsItemBoundingRect),
        True)
    self.assertAnswer(
        one.collidesWithItem(
            one, Qt.ItemSelectionMode.ContainsItemBoundingRect),
        True)
    handed = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    self.assertAnswer(
        other.collidesWithItem(
            handed, Qt.ItemSelectionMode.IntersectsItemShape),
        True)
    self.assertAnswer(one.collidesWithItem(other), True)

  def test_collides_with_path(self) -> None:
    """What 'collidesWithPath' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::collidesWithPath(const QPainterPath &path,
    #      Qt::ItemSelectionMode mode) const
    self.assertAnswer(
        one.collidesWithPath(
            QPainterPath(QPointF(1.5, -2.0)),
            Qt.ItemSelectionMode.IntersectsItemShape),
        False)
    self.assertAnswer(
        other.collidesWithPath(
            QPainterPath(QPointF(4.0, 0.5)),
            Qt.ItemSelectionMode.IntersectsItemBoundingRect),
        False)
    self.assertAnswer(
        one.collidesWithPath(
            QPainterPath(QPointF(1.5, -2.0)),
            Qt.ItemSelectionMode.ContainsItemBoundingRect),
        False)
    self.assertAnswer(
        other.collidesWithPath(
            QPainterPath(QPointF(4.0, 0.5)),
            Qt.ItemSelectionMode.IntersectsItemShape),
        False)
    self.assertAnswer(
        one.collidesWithPath(QPainterPath(QPointF(1.5, -2.0))), False)

  def test_colliding_items(self) -> None:
    """What 'collidingItems' answers."""
    one, other = self.one, self.other
    #  QList<QGraphicsItem *>
    #      QGraphicsItem::collidingItems(Qt::ItemSelectionMode mode) const
    self.assertEqual(
        len(one.collidingItems(Qt.ItemSelectionMode.IntersectsItemShape)), 0)
    self.assertEqual(
        len(
            other.collidingItems(
                Qt.ItemSelectionMode.IntersectsItemBoundingRect)),
        0)
    self.assertEqual(len(one.collidingItems()), 0)

  def test_is_obscured(self) -> None:
    """What 'isObscured' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::isObscured(const QRectF &rect) const
    self.assertAnswer(one.isObscured(QRectF(1.5, 2.0, 40.0, 30.5)), False)
    self.assertAnswer(
        other.isObscured(QRectF(-5.25, 10.0, 25.0, 15.0)), False)
    self.assertAnswer(one.isObscured(QRectF(20.0, 8.5, 12.25, 60.0)), False)
    self.assertAnswer(other.isObscured(QRectF(1.5, 2.0, 40.0, 30.5)), False)
    self.assertAnswer(one.isObscured(), False)
    #  bool QGraphicsItem::isObscured(qreal x, qreal y, qreal w, qreal h)
    #      const
    self.assertAnswer(one.isObscured(1.5, 0.25, 3.0, -2.5), False)
    self.assertAnswer(other.isObscured(0.25, 3.0, -2.5, 1.5), False)
    self.assertAnswer(one.isObscured(3.0, -2.5, 1.5, 0.25), False)
    self.assertAnswer(other.isObscured(-2.5, 1.5, 0.25, 3.0), False)

  def test_is_obscured_by(self) -> None:
    """What 'isObscuredBy' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::isObscuredBy(const QGraphicsItem *item) const
    self.assertAnswer(one.isObscuredBy(other), False)
    self.assertAnswer(other.isObscuredBy(one), False)
    self.assertAnswer(one.isObscuredBy(one), False)
    item = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    self.assertAnswer(other.isObscuredBy(item), False)

  def test_opaque_area(self) -> None:
    """What 'opaqueArea' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsItem::opaqueArea() const
    given = one.opaqueArea()
    self.assertIs(type(given), QPainterPath)
    given = other.opaqueArea()
    self.assertIs(type(given), QPainterPath)

  def test_bounding_region(self) -> None:
    """What 'boundingRegion' answers."""
    one, other = self.one, self.other
    #  QRegion QGraphicsItem::boundingRegion(const QTransform
    #      &itemToDeviceTransform) const
    self.assertAnswer(
        one.boundingRegion(
            QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)),
        QRegion(QRect(-3, -6, 49, 84)))
    self.assertAnswer(
        other.boundingRegion(
            QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)),
        QRegion(QRect(10, 18, 5, 8)))

  def test_bounding_region_granularity(self) -> None:
    """What 'boundingRegionGranularity' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItem::boundingRegionGranularity() const
    self.assertAnswer(one.boundingRegionGranularity(), 0.0)
    self.assertAnswer(other.boundingRegionGranularity(), 0.0)

  def test_map_to_item(self) -> None:
    """What 'mapToItem' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsItem::mapToItem(const QGraphicsItem *item, const
    #      QPointF &point) const
    self.assertAnswer(
        one.mapToItem(other, QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapToItem(one, QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    #  QPolygonF QGraphicsItem::mapToItem(const QGraphicsItem *item, const
    #      QRectF &rect) const
    self.assertAnswer(
        one.mapToItem(other, QRectF(1.5, 2.0, 40.0, 30.5)),
        QPolygonF(
            [
                QPointF(1.5, 2.0),
                QPointF(41.5, 2.0),
                QPointF(41.5, 32.5),
                QPointF(1.5, 32.5),
                QPointF(1.5, 2.0)]))
    self.assertAnswer(
        other.mapToItem(one, QRectF(-5.25, 10.0, 25.0, 15.0)),
        QPolygonF(
            [
                QPointF(-5.25, 10.0),
                QPointF(19.75, 10.0),
                QPointF(19.75, 25.0),
                QPointF(-5.25, 25.0),
                QPointF(-5.25, 10.0)]))
    #  QPolygonF QGraphicsItem::mapToItem(const QGraphicsItem *item, const
    #      QPolygonF &polygon) const
    self.assertAnswer(
        one.mapToItem(
            other,
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)])),
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        other.mapToItem(
            one,
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)])),
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    #  QPainterPath QGraphicsItem::mapToItem(const QGraphicsItem *item, const
    #      QPainterPath &path) const
    given = one.mapToItem(other, QPainterPath(QPointF(1.5, -2.0)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.mapToItem(one, QPainterPath(QPointF(4.0, 0.5)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    #  QPointF QGraphicsItem::mapToItem(const QGraphicsItem *item, qreal x,
    #      qreal y) const
    self.assertAnswer(one.mapToItem(other, 1.5, 0.25), QPointF(1.5, 0.25))
    self.assertAnswer(other.mapToItem(one, 0.25, 3.0), QPointF(0.25, 3.0))
    #  QPolygonF QGraphicsItem::mapToItem(const QGraphicsItem *item, qreal x,
    #      qreal y, qreal w, qreal h) const
    self.assertAnswer(
        one.mapToItem(other, 1.5, 0.25, 3.0, -2.5),
        QPolygonF(
            [
                QPointF(1.5, 0.25),
                QPointF(4.5, 0.25),
                QPointF(4.5, -2.25),
                QPointF(1.5, -2.25),
                QPointF(1.5, 0.25)]))
    self.assertAnswer(
        other.mapToItem(one, 0.25, 3.0, -2.5, 1.5),
        QPolygonF(
            [
                QPointF(0.25, 3.0),
                QPointF(-2.25, 3.0),
                QPointF(-2.25, 4.5),
                QPointF(0.25, 4.5),
                QPointF(0.25, 3.0)]))

  def test_map_to_parent(self) -> None:
    """What 'mapToParent' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsItem::mapToParent(const QPointF &point) const
    self.assertAnswer(
        one.mapToParent(QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapToParent(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    #  QPolygonF QGraphicsItem::mapToParent(const QRectF &rect) const
    self.assertAnswer(
        one.mapToParent(QRectF(1.5, 2.0, 40.0, 30.5)),
        QPolygonF(
            [
                QPointF(1.5, 2.0),
                QPointF(41.5, 2.0),
                QPointF(41.5, 32.5),
                QPointF(1.5, 32.5),
                QPointF(1.5, 2.0)]))
    self.assertAnswer(
        other.mapToParent(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QPolygonF(
            [
                QPointF(-5.25, 10.0),
                QPointF(19.75, 10.0),
                QPointF(19.75, 25.0),
                QPointF(-5.25, 25.0),
                QPointF(-5.25, 10.0)]))
    #  QPolygonF QGraphicsItem::mapToParent(const QPolygonF &polygon) const
    self.assertAnswer(
        one.mapToParent(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)])),
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        other.mapToParent(
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)])),
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    #  QPainterPath QGraphicsItem::mapToParent(const QPainterPath &path)
    #      const
    given = one.mapToParent(QPainterPath(QPointF(1.5, -2.0)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.mapToParent(QPainterPath(QPointF(4.0, 0.5)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    #  QPointF QGraphicsItem::mapToParent(qreal x, qreal y) const
    self.assertAnswer(one.mapToParent(1.5, 0.25), QPointF(1.5, 0.25))
    self.assertAnswer(other.mapToParent(0.25, 3.0), QPointF(0.25, 3.0))
    #  QPolygonF QGraphicsItem::mapToParent(qreal x, qreal y, qreal w, qreal
    #      h) const
    self.assertAnswer(
        one.mapToParent(1.5, 0.25, 3.0, -2.5),
        QPolygonF(
            [
                QPointF(1.5, 0.25),
                QPointF(4.5, 0.25),
                QPointF(4.5, -2.25),
                QPointF(1.5, -2.25),
                QPointF(1.5, 0.25)]))
    self.assertAnswer(
        other.mapToParent(0.25, 3.0, -2.5, 1.5),
        QPolygonF(
            [
                QPointF(0.25, 3.0),
                QPointF(-2.25, 3.0),
                QPointF(-2.25, 4.5),
                QPointF(0.25, 4.5),
                QPointF(0.25, 3.0)]))

  def test_map_to_scene(self) -> None:
    """What 'mapToScene' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsItem::mapToScene(const QPointF &point) const
    self.assertAnswer(one.mapToScene(QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapToScene(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    #  QPolygonF QGraphicsItem::mapToScene(const QRectF &rect) const
    self.assertAnswer(
        one.mapToScene(QRectF(1.5, 2.0, 40.0, 30.5)),
        QPolygonF(
            [
                QPointF(1.5, 2.0),
                QPointF(41.5, 2.0),
                QPointF(41.5, 32.5),
                QPointF(1.5, 32.5),
                QPointF(1.5, 2.0)]))
    self.assertAnswer(
        other.mapToScene(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QPolygonF(
            [
                QPointF(-5.25, 10.0),
                QPointF(19.75, 10.0),
                QPointF(19.75, 25.0),
                QPointF(-5.25, 25.0),
                QPointF(-5.25, 10.0)]))
    #  QPolygonF QGraphicsItem::mapToScene(const QPolygonF &polygon) const
    self.assertAnswer(
        one.mapToScene(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)])),
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        other.mapToScene(
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)])),
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    #  QPainterPath QGraphicsItem::mapToScene(const QPainterPath &path) const
    given = one.mapToScene(QPainterPath(QPointF(1.5, -2.0)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.mapToScene(QPainterPath(QPointF(4.0, 0.5)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    #  QPointF QGraphicsItem::mapToScene(qreal x, qreal y) const
    self.assertAnswer(one.mapToScene(1.5, 0.25), QPointF(1.5, 0.25))
    self.assertAnswer(other.mapToScene(0.25, 3.0), QPointF(0.25, 3.0))
    #  QPolygonF QGraphicsItem::mapToScene(qreal x, qreal y, qreal w, qreal
    #      h) const
    self.assertAnswer(
        one.mapToScene(1.5, 0.25, 3.0, -2.5),
        QPolygonF(
            [
                QPointF(1.5, 0.25),
                QPointF(4.5, 0.25),
                QPointF(4.5, -2.25),
                QPointF(1.5, -2.25),
                QPointF(1.5, 0.25)]))
    self.assertAnswer(
        other.mapToScene(0.25, 3.0, -2.5, 1.5),
        QPolygonF(
            [
                QPointF(0.25, 3.0),
                QPointF(-2.25, 3.0),
                QPointF(-2.25, 4.5),
                QPointF(0.25, 4.5),
                QPointF(0.25, 3.0)]))

  def test_map_rect_to_item(self) -> None:
    """What 'mapRectToItem' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsItem::mapRectToItem(const QGraphicsItem *item, const
    #      QRectF &rect) const
    self.assertAnswer(
        one.mapRectToItem(other, QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(
        other.mapRectToItem(one, QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 25.0, 15.0))
    #  QRectF QGraphicsItem::mapRectToItem(const QGraphicsItem *item, qreal
    #      x, qreal y, qreal w, qreal h) const
    self.assertAnswer(
        one.mapRectToItem(other, 1.5, 0.25, 3.0, -2.5),
        QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        other.mapRectToItem(one, 0.25, 3.0, -2.5, 1.5),
        QRectF(0.25, 3.0, -2.5, 1.5))

  def test_map_rect_to_parent(self) -> None:
    """What 'mapRectToParent' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsItem::mapRectToParent(const QRectF &rect) const
    self.assertAnswer(
        one.mapRectToParent(QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(
        other.mapRectToParent(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 25.0, 15.0))
    #  QRectF QGraphicsItem::mapRectToParent(qreal x, qreal y, qreal w, qreal
    #      h) const
    self.assertAnswer(
        one.mapRectToParent(1.5, 0.25, 3.0, -2.5),
        QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        other.mapRectToParent(0.25, 3.0, -2.5, 1.5),
        QRectF(0.25, 3.0, -2.5, 1.5))

  def test_map_rect_to_scene(self) -> None:
    """What 'mapRectToScene' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsItem::mapRectToScene(const QRectF &rect) const
    self.assertAnswer(
        one.mapRectToScene(QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(
        other.mapRectToScene(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 25.0, 15.0))
    #  QRectF QGraphicsItem::mapRectToScene(qreal x, qreal y, qreal w, qreal
    #      h) const
    self.assertAnswer(
        one.mapRectToScene(1.5, 0.25, 3.0, -2.5),
        QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        other.mapRectToScene(0.25, 3.0, -2.5, 1.5),
        QRectF(0.25, 3.0, -2.5, 1.5))

  def test_map_from_item(self) -> None:
    """What 'mapFromItem' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsItem::mapFromItem(const QGraphicsItem *item, const
    #      QPointF &point) const
    self.assertAnswer(
        one.mapFromItem(other, QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapFromItem(one, QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    #  QPolygonF QGraphicsItem::mapFromItem(const QGraphicsItem *item, const
    #      QRectF &rect) const
    self.assertAnswer(
        one.mapFromItem(other, QRectF(1.5, 2.0, 40.0, 30.5)),
        QPolygonF(
            [
                QPointF(1.5, 2.0),
                QPointF(41.5, 2.0),
                QPointF(41.5, 32.5),
                QPointF(1.5, 32.5),
                QPointF(1.5, 2.0)]))
    self.assertAnswer(
        other.mapFromItem(one, QRectF(-5.25, 10.0, 25.0, 15.0)),
        QPolygonF(
            [
                QPointF(-5.25, 10.0),
                QPointF(19.75, 10.0),
                QPointF(19.75, 25.0),
                QPointF(-5.25, 25.0),
                QPointF(-5.25, 10.0)]))
    #  QPolygonF QGraphicsItem::mapFromItem(const QGraphicsItem *item, const
    #      QPolygonF &polygon) const
    self.assertAnswer(
        one.mapFromItem(
            other,
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)])),
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        other.mapFromItem(
            one,
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)])),
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    #  QPainterPath QGraphicsItem::mapFromItem(const QGraphicsItem *item,
    #      const QPainterPath &path) const
    given = one.mapFromItem(other, QPainterPath(QPointF(1.5, -2.0)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.mapFromItem(one, QPainterPath(QPointF(4.0, 0.5)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    #  QPointF QGraphicsItem::mapFromItem(const QGraphicsItem *item, qreal x,
    #      qreal y) const
    self.assertAnswer(one.mapFromItem(other, 1.5, 0.25), QPointF(1.5, 0.25))
    self.assertAnswer(other.mapFromItem(one, 0.25, 3.0), QPointF(0.25, 3.0))
    #  QPolygonF QGraphicsItem::mapFromItem(const QGraphicsItem *item, qreal
    #      x, qreal y, qreal w, qreal h) const
    self.assertAnswer(
        one.mapFromItem(other, 1.5, 0.25, 3.0, -2.5),
        QPolygonF(
            [
                QPointF(1.5, 0.25),
                QPointF(4.5, 0.25),
                QPointF(4.5, -2.25),
                QPointF(1.5, -2.25),
                QPointF(1.5, 0.25)]))
    self.assertAnswer(
        other.mapFromItem(one, 0.25, 3.0, -2.5, 1.5),
        QPolygonF(
            [
                QPointF(0.25, 3.0),
                QPointF(-2.25, 3.0),
                QPointF(-2.25, 4.5),
                QPointF(0.25, 4.5),
                QPointF(0.25, 3.0)]))

  def test_map_from_parent(self) -> None:
    """What 'mapFromParent' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsItem::mapFromParent(const QPointF &point) const
    self.assertAnswer(
        one.mapFromParent(QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapFromParent(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    #  QPolygonF QGraphicsItem::mapFromParent(const QRectF &rect) const
    self.assertAnswer(
        one.mapFromParent(QRectF(1.5, 2.0, 40.0, 30.5)),
        QPolygonF(
            [
                QPointF(1.5, 2.0),
                QPointF(41.5, 2.0),
                QPointF(41.5, 32.5),
                QPointF(1.5, 32.5),
                QPointF(1.5, 2.0)]))
    self.assertAnswer(
        other.mapFromParent(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QPolygonF(
            [
                QPointF(-5.25, 10.0),
                QPointF(19.75, 10.0),
                QPointF(19.75, 25.0),
                QPointF(-5.25, 25.0),
                QPointF(-5.25, 10.0)]))
    #  QPolygonF QGraphicsItem::mapFromParent(const QPolygonF &polygon) const
    self.assertAnswer(
        one.mapFromParent(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)])),
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        other.mapFromParent(
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)])),
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    #  QPainterPath QGraphicsItem::mapFromParent(const QPainterPath &path)
    #      const
    given = one.mapFromParent(QPainterPath(QPointF(1.5, -2.0)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.mapFromParent(QPainterPath(QPointF(4.0, 0.5)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    #  QPointF QGraphicsItem::mapFromParent(qreal x, qreal y) const
    self.assertAnswer(one.mapFromParent(1.5, 0.25), QPointF(1.5, 0.25))
    self.assertAnswer(other.mapFromParent(0.25, 3.0), QPointF(0.25, 3.0))
    #  QPolygonF QGraphicsItem::mapFromParent(qreal x, qreal y, qreal w,
    #      qreal h) const
    self.assertAnswer(
        one.mapFromParent(1.5, 0.25, 3.0, -2.5),
        QPolygonF(
            [
                QPointF(1.5, 0.25),
                QPointF(4.5, 0.25),
                QPointF(4.5, -2.25),
                QPointF(1.5, -2.25),
                QPointF(1.5, 0.25)]))
    self.assertAnswer(
        other.mapFromParent(0.25, 3.0, -2.5, 1.5),
        QPolygonF(
            [
                QPointF(0.25, 3.0),
                QPointF(-2.25, 3.0),
                QPointF(-2.25, 4.5),
                QPointF(0.25, 4.5),
                QPointF(0.25, 3.0)]))

  def test_map_from_scene(self) -> None:
    """What 'mapFromScene' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsItem::mapFromScene(const QPointF &point) const
    self.assertAnswer(
        one.mapFromScene(QPointF(1.5, -2.0)), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.mapFromScene(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    #  QPolygonF QGraphicsItem::mapFromScene(const QRectF &rect) const
    self.assertAnswer(
        one.mapFromScene(QRectF(1.5, 2.0, 40.0, 30.5)),
        QPolygonF(
            [
                QPointF(1.5, 2.0),
                QPointF(41.5, 2.0),
                QPointF(41.5, 32.5),
                QPointF(1.5, 32.5),
                QPointF(1.5, 2.0)]))
    self.assertAnswer(
        other.mapFromScene(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QPolygonF(
            [
                QPointF(-5.25, 10.0),
                QPointF(19.75, 10.0),
                QPointF(19.75, 25.0),
                QPointF(-5.25, 25.0),
                QPointF(-5.25, 10.0)]))
    #  QPolygonF QGraphicsItem::mapFromScene(const QPolygonF &polygon) const
    self.assertAnswer(
        one.mapFromScene(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)])),
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        other.mapFromScene(
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)])),
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    #  QPainterPath QGraphicsItem::mapFromScene(const QPainterPath &path)
    #      const
    given = one.mapFromScene(QPainterPath(QPointF(1.5, -2.0)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.mapFromScene(QPainterPath(QPointF(4.0, 0.5)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    #  QPointF QGraphicsItem::mapFromScene(qreal x, qreal y) const
    self.assertAnswer(one.mapFromScene(1.5, 0.25), QPointF(1.5, 0.25))
    self.assertAnswer(other.mapFromScene(0.25, 3.0), QPointF(0.25, 3.0))
    #  QPolygonF QGraphicsItem::mapFromScene(qreal x, qreal y, qreal w, qreal
    #      h) const
    self.assertAnswer(
        one.mapFromScene(1.5, 0.25, 3.0, -2.5),
        QPolygonF(
            [
                QPointF(1.5, 0.25),
                QPointF(4.5, 0.25),
                QPointF(4.5, -2.25),
                QPointF(1.5, -2.25),
                QPointF(1.5, 0.25)]))
    self.assertAnswer(
        other.mapFromScene(0.25, 3.0, -2.5, 1.5),
        QPolygonF(
            [
                QPointF(0.25, 3.0),
                QPointF(-2.25, 3.0),
                QPointF(-2.25, 4.5),
                QPointF(0.25, 4.5),
                QPointF(0.25, 3.0)]))

  def test_map_rect_from_item(self) -> None:
    """What 'mapRectFromItem' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsItem::mapRectFromItem(const QGraphicsItem *item, const
    #      QRectF &rect) const
    self.assertAnswer(
        one.mapRectFromItem(other, QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(
        other.mapRectFromItem(one, QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 25.0, 15.0))
    #  QRectF QGraphicsItem::mapRectFromItem(const QGraphicsItem *item, qreal
    #      x, qreal y, qreal w, qreal h) const
    self.assertAnswer(
        one.mapRectFromItem(other, 1.5, 0.25, 3.0, -2.5),
        QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        other.mapRectFromItem(one, 0.25, 3.0, -2.5, 1.5),
        QRectF(0.25, 3.0, -2.5, 1.5))

  def test_map_rect_from_parent(self) -> None:
    """What 'mapRectFromParent' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsItem::mapRectFromParent(const QRectF &rect) const
    self.assertAnswer(
        one.mapRectFromParent(QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(
        other.mapRectFromParent(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 25.0, 15.0))
    #  QRectF QGraphicsItem::mapRectFromParent(qreal x, qreal y, qreal w,
    #      qreal h) const
    self.assertAnswer(
        one.mapRectFromParent(1.5, 0.25, 3.0, -2.5),
        QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        other.mapRectFromParent(0.25, 3.0, -2.5, 1.5),
        QRectF(0.25, 3.0, -2.5, 1.5))

  def test_map_rect_from_scene(self) -> None:
    """What 'mapRectFromScene' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsItem::mapRectFromScene(const QRectF &rect) const
    self.assertAnswer(
        one.mapRectFromScene(QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(
        other.mapRectFromScene(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 25.0, 15.0))
    #  QRectF QGraphicsItem::mapRectFromScene(qreal x, qreal y, qreal w,
    #      qreal h) const
    self.assertAnswer(
        one.mapRectFromScene(1.5, 0.25, 3.0, -2.5),
        QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        other.mapRectFromScene(0.25, 3.0, -2.5, 1.5),
        QRectF(0.25, 3.0, -2.5, 1.5))

  def test_is_ancestor_of(self) -> None:
    """What 'isAncestorOf' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::isAncestorOf(const QGraphicsItem *child) const
    self.assertAnswer(one.isAncestorOf(other), False)
    self.assertAnswer(other.isAncestorOf(one), False)
    self.assertAnswer(one.isAncestorOf(one), False)
    child = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    self.assertAnswer(other.isAncestorOf(child), False)

  def test_common_ancestor_item(self) -> None:
    """What 'commonAncestorItem' answers."""
    one, other = self.one, self.other
    #  QGraphicsItem *QGraphicsItem::commonAncestorItem(const QGraphicsItem
    #      *other) const
    self.assertIsNone(one.commonAncestorItem(other))
    self.assertIsNone(other.commonAncestorItem(one))

  def test_is_under_mouse(self) -> None:
    """What 'isUnderMouse' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::isUnderMouse() const
    self.assertAnswer(one.isUnderMouse(), False)
    self.assertAnswer(other.isUnderMouse(), False)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant QGraphicsItem::data(int key) const
    self.assertAnswer(one.data(2), QVariant())
    self.assertAnswer(other.data(3), QVariant())

  def test_input_method_hints(self) -> None:
    """What 'inputMethodHints' answers."""
    one, other = self.one, self.other
    #  Qt::InputMethodHints QGraphicsItem::inputMethodHints() const
    self.assertAnswer(one.inputMethodHints(), Qt.InputMethodHints.ImhNone)
    self.assertAnswer(other.inputMethodHints(), Qt.InputMethodHints.ImhNone)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  int QGraphicsItem::type() const
    self.assertAnswer(one.type(), 3)
    self.assertAnswer(other.type(), 3)

  def test_input_method_query(self) -> None:
    """What 'inputMethodQuery' answers."""
    one, other = self.one, self.other
    #  QVariant QGraphicsItem::inputMethodQuery(Qt::InputMethodQuery query)
    #      const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled), QVariant())
    self.assertAnswer(
        other.inputMethodQuery(Qt.InputMethodQuery.ImQueryAll), QVariant())

  def test_supports_extension(self) -> None:
    """What 'supportsExtension' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::supportsExtension(Extension extension) const
    self.assertAnswer(
        one.supportsExtension(QGraphicsItem.Extension.UserExtension), False)
    self.assertAnswer(
        other.supportsExtension(QGraphicsItem.Extension.UserExtension),
        False)
    self.assertAnswer(
        one.supportsExtension(QGraphicsItem.Extension.UserExtension), False)
    self.assertAnswer(
        other.supportsExtension(QGraphicsItem.Extension.UserExtension),
        False)

  def test_extension(self) -> None:
    """What 'extension' answers."""
    one, other = self.one, self.other
    #  QVariant QGraphicsItem::extension(const QVariant &variant) const
    self.assertAnswer(one.extension(QVariant(5)), QVariant())
    self.assertAnswer(other.extension(QVariant('12')), QVariant())

  def test_set_parent_item(self) -> None:
    """What 'setParentItem' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setParentItem(QGraphicsItem *parent)
    parent = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.setParentItem(parent)
    parent2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.setParentItem(parent2)

  def test_set_flag(self) -> None:
    """What 'setFlag' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setFlag(GraphicsItemFlag flag, bool enabled)
    one.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsMovable, True)
    self.assertAnswer(
        one.flags(), QGraphicsItem.GraphicsItemFlags.ItemIsMovable)
    other.setFlag(
        QGraphicsItem.GraphicsItemFlag.ItemContainsChildrenInShape, False)
    one.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsMovable)

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setFlags(GraphicsItemFlags flags)
    one.setFlags(QGraphicsItem.GraphicsItemFlags.ItemIsMovable)
    self.assertAnswer(
        one.flags(), QGraphicsItem.GraphicsItemFlags.ItemIsMovable)
    other.setFlags(
        QGraphicsItem.GraphicsItemFlags.ItemContainsChildrenInShape)
    self.assertAnswer(
        other.flags(),
        QGraphicsItem.GraphicsItemFlags.ItemContainsChildrenInShape)

  def test_set_cache_mode(self) -> None:
    """What 'setCacheMode' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setCacheMode(CacheMode mode, const QSize
    #      &cacheSize)
    one.setCacheMode(
        QGraphicsItem.CacheMode.ItemCoordinateCache, QSize(30, 20))
    self.assertAnswer(
        one.cacheMode(), QGraphicsItem.CacheMode.ItemCoordinateCache)
    other.setCacheMode(
        QGraphicsItem.CacheMode.DeviceCoordinateCache, QSize(7, 45))
    self.assertAnswer(
        other.cacheMode(), QGraphicsItem.CacheMode.DeviceCoordinateCache)
    one.setCacheMode(QGraphicsItem.CacheMode.ItemCoordinateCache)

  def test_set_panel_modality(self) -> None:
    """What 'setPanelModality' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setPanelModality(PanelModality panelModality)
    one.setPanelModality(QGraphicsItem.PanelModality.PanelModal)
    self.assertAnswer(
        one.panelModality(), QGraphicsItem.PanelModality.PanelModal)
    other.setPanelModality(QGraphicsItem.PanelModality.SceneModal)
    self.assertAnswer(
        other.panelModality(), QGraphicsItem.PanelModality.SceneModal)

  def test_set_tool_tip(self) -> None:
    """What 'setToolTip' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setToolTip(const QString &toolTip)
    one.setToolTip('Hello World')
    self.assertAnswer(one.toolTip(), 'Hello World')
    other.setToolTip('abcdefgh')
    self.assertAnswer(other.toolTip(), 'abcdefgh')

  def test_set_cursor(self) -> None:
    """What 'setCursor' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setCursor(const QCursor &cursor)
    one.setCursor(QCursor(Qt.CursorShape.CrossCursor))
    self.assertAnswer(one.hasCursor(), True)
    other.setCursor(QCursor(Qt.CursorShape.WaitCursor))
    self.assertAnswer(other.hasCursor(), True)

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setVisible(bool visible)
    one.setVisible(True)
    other.setVisible(False)
    self.assertAnswer(other.isVisible(), False)

  def test_set_enabled(self) -> None:
    """What 'setEnabled' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setEnabled(bool enabled)
    one.setEnabled(True)
    other.setEnabled(False)
    self.assertAnswer(other.isEnabled(), False)

  def test_set_selected(self) -> None:
    """What 'setSelected' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setSelected(bool selected)
    one.setSelected(True)
    other.setSelected(False)

  def test_set_accept_drops(self) -> None:
    """What 'setAcceptDrops' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setAcceptDrops(bool on)
    one.setAcceptDrops(True)
    self.assertAnswer(one.acceptDrops(), True)
    other.setAcceptDrops(False)

  def test_set_opacity(self) -> None:
    """What 'setOpacity' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setOpacity(qreal opacity)
    one.setOpacity(1.5)
    other.setOpacity(0.25)
    self.assertAnswer(other.opacity(), 0.25)
    self.assertAnswer(other.effectiveOpacity(), 0.25)

  def test_set_graphics_effect(self) -> None:
    """What 'setGraphicsEffect' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setGraphicsEffect(QGraphicsEffect *effect)
    effect = QGraphicsBlurEffect()
    one.setGraphicsEffect(effect)
    effect2 = QGraphicsBlurEffect()
    other.setGraphicsEffect(effect2)

  def test_set_accepted_mouse_buttons(self) -> None:
    """What 'setAcceptedMouseButtons' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setAcceptedMouseButtons(Qt::MouseButtons buttons)
    one.setAcceptedMouseButtons(Qt.MouseButtons.LeftButton)
    self.assertAnswer(one.acceptedMouseButtons(), Qt.MouseButtons.LeftButton)
    other.setAcceptedMouseButtons(Qt.MouseButtons.MouseButtonMask)

  def test_set_accept_hover_events(self) -> None:
    """What 'setAcceptHoverEvents' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setAcceptHoverEvents(bool enabled)
    one.setAcceptHoverEvents(True)
    self.assertAnswer(one.acceptHoverEvents(), True)
    other.setAcceptHoverEvents(False)

  def test_set_accept_touch_events(self) -> None:
    """What 'setAcceptTouchEvents' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setAcceptTouchEvents(bool enabled)
    one.setAcceptTouchEvents(True)
    self.assertAnswer(one.acceptTouchEvents(), True)
    other.setAcceptTouchEvents(False)

  def test_set_filters_child_events(self) -> None:
    """What 'setFiltersChildEvents' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setFiltersChildEvents(bool enabled)
    one.setFiltersChildEvents(True)
    self.assertAnswer(one.filtersChildEvents(), True)
    other.setFiltersChildEvents(False)

  def test_set_handles_child_events(self) -> None:
    """What 'setHandlesChildEvents' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setHandlesChildEvents(bool enabled)
    one.setHandlesChildEvents(True)
    self.assertAnswer(one.handlesChildEvents(), True)
    other.setHandlesChildEvents(False)

  def test_set_active(self) -> None:
    """What 'setActive' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setActive(bool active)
    one.setActive(True)
    other.setActive(False)

  def test_set_focus(self) -> None:
    """What 'setFocus' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setFocus(Qt::FocusReason focusReason)
    one.setFocus(Qt.FocusReason.TabFocusReason)
    other.setFocus(Qt.FocusReason.NoFocusReason)
    one.setFocus()

  def test_set_focus_proxy(self) -> None:
    """What 'setFocusProxy' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setFocusProxy(QGraphicsItem *item)
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.setFocusProxy(item)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.setFocusProxy(item2)

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setX(qreal x)
    one.setX(1.5)
    self.assertAnswer(one.pos(), QPointF(1.5, 0.0))
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(one.scenePos(), QPointF(1.5, 0.0))
    self.assertAnswer(
        one.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 1.5, 0.0, 1.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(2.5, -2.5, 41.0, 31.5))
    other.setX(0.25)
    self.assertAnswer(other.pos(), QPointF(0.25, 0.0))
    self.assertAnswer(other.x(), 0.25)
    self.assertAnswer(other.scenePos(), QPointF(0.25, 0.0))
    self.assertAnswer(
        other.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.25, 0.0, 1.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-0.25, -0.5, 10.0, 2.0))

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setY(qreal y)
    one.setY(1.5)
    self.assertAnswer(one.pos(), QPointF(0.0, 1.5))
    self.assertAnswer(one.y(), 1.5)
    self.assertAnswer(one.scenePos(), QPointF(0.0, 1.5))
    self.assertAnswer(
        one.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 1.5, 1.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(1.0, -1.0, 41.0, 31.5))
    other.setY(0.25)
    self.assertAnswer(other.pos(), QPointF(0.0, 0.25))
    self.assertAnswer(other.y(), 0.25)
    self.assertAnswer(other.scenePos(), QPointF(0.0, 0.25))
    self.assertAnswer(
        other.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.25, 1.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-0.5, -0.25, 10.0, 2.0))

  def test_set_pos(self) -> None:
    """What 'setPos' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setPos(const QPointF &pos)
    one.setPos(QPointF(1.5, -2.0))
    self.assertAnswer(one.pos(), QPointF(1.5, -2.0))
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(one.y(), -2.0)
    self.assertAnswer(one.scenePos(), QPointF(1.5, -2.0))
    self.assertAnswer(
        one.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 1.5, -2.0, 1.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(2.5, -4.5, 41.0, 31.5))
    other.setPos(QPointF(-0.75, 3.25))
    self.assertAnswer(other.pos(), QPointF(-0.75, 3.25))
    self.assertAnswer(other.x(), -0.75)
    self.assertAnswer(other.y(), 3.25)
    self.assertAnswer(other.scenePos(), QPointF(-0.75, 3.25))
    self.assertAnswer(
        other.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, -0.75, 3.25, 1.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-1.25, 2.75, 10.0, 2.0))
    #  void QGraphicsItem::setPos(qreal x, qreal y)
    one.setPos(1.5, 0.25)
    self.assertAnswer(one.pos(), QPointF(1.5, 0.25))
    self.assertAnswer(one.y(), 0.25)
    self.assertAnswer(one.scenePos(), QPointF(1.5, 0.25))
    self.assertAnswer(
        one.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 1.5, 0.25, 1.0))
    self.assertAnswer(
        one.sceneBoundingRect(), QRectF(2.5, -2.25, 41.0, 31.5))
    other.setPos(0.25, 3.0)
    self.assertAnswer(other.pos(), QPointF(0.25, 3.0))
    self.assertAnswer(other.x(), 0.25)
    self.assertAnswer(other.y(), 3.0)
    self.assertAnswer(other.scenePos(), QPointF(0.25, 3.0))
    self.assertAnswer(
        other.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.25, 3.0, 1.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-0.25, 2.5, 10.0, 2.0))

  def test_set_transform(self) -> None:
    """What 'setTransform' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setTransform(const QTransform &matrix, bool
    #      combine)
    one.setTransform(
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0), True)
    self.assertAnswer(one.scenePos(), QPointF(3.0, -1.5))
    self.assertAnswer(
        one.transform(),
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    self.assertAnswer(
        one.sceneTransform(),
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    self.assertAnswer(
        one.sceneBoundingRect(), QRectF(-3.25, -6.0, 48.875, 83.5))
    other.setTransform(
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0), False)
    self.assertAnswer(other.scenePos(), QPointF(10.0, 20.0))
    self.assertAnswer(
        other.transform(),
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    self.assertAnswer(
        other.sceneTransform(),
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(9.75, 18.0, 5.0, 8.0))
    one.setTransform(
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setRotation(qreal angle)
    one.setRotation(1.5)
    self.assertAnswer(
        one.sceneTransform(),
        QTransform(
            0.9996573249755573,
            0.026176948307873153,
            0.0,
            -0.026176948307873153,
            0.9996573249755573,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(one.rotation(), 1.5)
    self.assertAnswer(
        one.sceneBoundingRect(),
        QRectF(
            0.24052582404723588,
            -2.47296636413102,
            41.81052419569585,
            32.562460617352855))
    other.setRotation(0.25)
    self.assertAnswer(
        other.sceneTransform(),
        QTransform(
            0.9999904807207345,
            0.004363309284746571,
            0.0,
            -0.004363309284746571,
            0.9999904807207345,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(other.rotation(), 0.25)
    self.assertAnswer(
        other.sceneBoundingRect(),
        QRectF(
            -0.5065402042874871,
            -0.5021768950027405,
            10.008631425776837,
            2.0436140542889345))

  def test_set_scale(self) -> None:
    """What 'setScale' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setScale(qreal scale)
    one.setScale(1.5)
    self.assertAnswer(
        one.sceneTransform(),
        QTransform(1.5, 0.0, 0.0, 0.0, 1.5, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(one.scale(), 1.5)
    self.assertAnswer(
        one.sceneBoundingRect(), QRectF(1.5, -3.75, 61.5, 47.25))
    other.setScale(0.25)
    self.assertAnswer(
        other.sceneTransform(),
        QTransform(0.25, 0.0, 0.0, 0.0, 0.25, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(other.scale(), 0.25)
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-0.125, -0.125, 2.5, 0.5))

  def test_set_transformations(self) -> None:
    """What 'setTransformations' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setTransformations(const QList<QGraphicsTransform
    #      *> &transformations)
    one.setTransformations(
        QList[QGraphicsTransform](
            [QGraphicsRotation(), QGraphicsRotation()]))
    self.assertEqual(len(one.transformations()), 2)
    other.setTransformations(
        QList[QGraphicsTransform](
            [QGraphicsRotation(), QGraphicsRotation()]))
    self.assertEqual(len(other.transformations()), 2)

  def test_set_transform_origin_point(self) -> None:
    """What 'setTransformOriginPoint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setTransformOriginPoint(const QPointF &origin)
    one.setTransformOriginPoint(QPointF(1.5, -2.0))
    self.assertAnswer(one.transformOriginPoint(), QPointF(1.5, -2.0))
    other.setTransformOriginPoint(QPointF(-0.75, 3.25))
    self.assertAnswer(other.transformOriginPoint(), QPointF(-0.75, 3.25))
    #  void QGraphicsItem::setTransformOriginPoint(qreal ax, qreal ay)
    one.setTransformOriginPoint(1.5, 0.25)
    self.assertAnswer(one.transformOriginPoint(), QPointF(1.5, 0.25))
    other.setTransformOriginPoint(0.25, 3.0)
    self.assertAnswer(other.transformOriginPoint(), QPointF(0.25, 3.0))

  def test_set_zvalue(self) -> None:
    """What 'setZValue' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setZValue(qreal z)
    one.setZValue(1.5)
    self.assertAnswer(one.zValue(), 1.5)
    other.setZValue(0.25)
    self.assertAnswer(other.zValue(), 0.25)

  def test_set_bounding_region_granularity(self) -> None:
    """What 'setBoundingRegionGranularity' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setBoundingRegionGranularity(qreal granularity)
    one.setBoundingRegionGranularity(1.5)
    other.setBoundingRegionGranularity(0.25)
    self.assertAnswer(other.boundingRegionGranularity(), 0.25)

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setData(int key, const QVariant &value)
    one.setData(2, QVariant(5))
    other.setData(3, QVariant('12'))

  def test_set_input_method_hints(self) -> None:
    """What 'setInputMethodHints' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setInputMethodHints(Qt::InputMethodHints hints)
    one.setInputMethodHints(Qt.InputMethodHints.ImhHiddenText)
    self.assertAnswer(
        one.inputMethodHints(), Qt.InputMethodHints.ImhHiddenText)
    other.setInputMethodHints(Qt.InputMethodHints.ImhExclusiveInputMask)
    self.assertAnswer(
        other.inputMethodHints(), Qt.InputMethodHints.ImhExclusiveInputMask)

  def test_set_extension(self) -> None:
    """What 'setExtension' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::setExtension(Extension extension, const QVariant
    #      &variant)
    one.setExtension(QGraphicsItem.Extension.UserExtension, QVariant(5))
    other.setExtension(QGraphicsItem.Extension.UserExtension, QVariant('12'))

  def test_to_graphics_object(self) -> None:
    """What 'toGraphicsObject' answers."""
    one, other = self.one, self.other
    #  QGraphicsObject *QGraphicsItem::toGraphicsObject()
    self.assertIsNone(one.toGraphicsObject())
    self.assertIsNone(other.toGraphicsObject())

  def test_unset_cursor(self) -> None:
    """What 'unsetCursor' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::unsetCursor()
    one.unsetCursor()
    other.unsetCursor()

  def test_hide(self) -> None:
    """What 'hide' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::hide()
    one.hide()
    self.assertAnswer(one.isVisible(), False)
    other.hide()
    self.assertAnswer(other.isVisible(), False)

  def test_show(self) -> None:
    """What 'show' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::show()
    one.show()
    other.show()

  def test_clear_focus(self) -> None:
    """What 'clearFocus' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::clearFocus()
    one.clearFocus()
    other.clearFocus()

  def test_grab_mouse(self) -> None:
    """What 'grabMouse' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::grabMouse()
    one.grabMouse()
    other.grabMouse()

  def test_ungrab_mouse(self) -> None:
    """What 'ungrabMouse' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::ungrabMouse()
    one.ungrabMouse()
    other.ungrabMouse()

  def test_grab_keyboard(self) -> None:
    """What 'grabKeyboard' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::grabKeyboard()
    one.grabKeyboard()
    other.grabKeyboard()

  def test_ungrab_keyboard(self) -> None:
    """What 'ungrabKeyboard' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::ungrabKeyboard()
    one.ungrabKeyboard()
    other.ungrabKeyboard()

  def test_move_by(self) -> None:
    """What 'moveBy' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::moveBy(qreal dx, qreal dy)
    one.moveBy(1.5, 0.25)
    self.assertAnswer(one.pos(), QPointF(1.5, 0.25))
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(one.y(), 0.25)
    self.assertAnswer(one.scenePos(), QPointF(1.5, 0.25))
    self.assertAnswer(
        one.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 1.5, 0.25, 1.0))
    self.assertAnswer(
        one.sceneBoundingRect(), QRectF(2.5, -2.25, 41.0, 31.5))
    other.moveBy(0.25, 3.0)
    self.assertAnswer(other.pos(), QPointF(0.25, 3.0))
    self.assertAnswer(other.x(), 0.25)
    self.assertAnswer(other.y(), 3.0)
    self.assertAnswer(other.scenePos(), QPointF(0.25, 3.0))
    self.assertAnswer(
        other.sceneTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.25, 3.0, 1.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(-0.25, 2.5, 10.0, 2.0))

  def test_ensure_visible(self) -> None:
    """What 'ensureVisible' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::ensureVisible(const QRectF &rect, int xmargin, int
    #      ymargin)
    one.ensureVisible(QRectF(1.5, 2.0, 40.0, 30.5), 2, 3)
    other.ensureVisible(QRectF(-5.25, 10.0, 25.0, 15.0), 3, 5)
    one.ensureVisible()
    one.ensureVisible(QRectF(1.5, 2.0, 40.0, 30.5))
    one.ensureVisible(QRectF(1.5, 2.0, 40.0, 30.5), 2)
    #  void QGraphicsItem::ensureVisible(qreal x, qreal y, qreal w, qreal h,
    #      int xmargin, int ymargin)
    one.ensureVisible(1.5, 0.25, 3.0, -2.5, 2, 3)
    other.ensureVisible(0.25, 3.0, -2.5, 1.5, 3, 5)
    one.ensureVisible(1.5, 0.25, 3.0, -2.5)
    one.ensureVisible(1.5, 0.25, 3.0, -2.5, 2)

  def test_reset_transform(self) -> None:
    """What 'resetTransform' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::resetTransform()
    one.resetTransform()
    other.resetTransform()

  def test_advance(self) -> None:
    """What 'advance' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::advance(int phase)
    one.advance(2)
    other.advance(3)

  def test_stack_before(self) -> None:
    """What 'stackBefore' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::stackBefore(const QGraphicsItem *sibling)
    one.stackBefore(other)
    other.stackBefore(one)

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::paint(QPainter *painter, const
    #      QStyleOptionGraphicsItem *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paint(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paint(painter2, QStyleOptionGraphicsItem(), widget2)

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::update(const QRectF &rect)
    one.update(QRectF(1.5, 2.0, 40.0, 30.5))
    other.update(QRectF(-5.25, 10.0, 25.0, 15.0))
    one.update()
    #  void QGraphicsItem::update(qreal x, qreal y, qreal width, qreal
    #      height)
    one.update(1.5, 0.25, 3.0, -2.5)
    other.update(0.25, 3.0, -2.5, 1.5)

  def test_scroll(self) -> None:
    """What 'scroll' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::scroll(qreal dx, qreal dy, const QRectF &rect)
    one.scroll(1.5, 0.25, QRectF(1.5, 2.0, 40.0, 30.5))
    other.scroll(0.25, 3.0, QRectF(-5.25, 10.0, 25.0, 15.0))
    one.scroll(1.5, 0.25)

  def test_install_scene_event_filter(self) -> None:
    """What 'installSceneEventFilter' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::installSceneEventFilter(QGraphicsItem *filterItem)
    filterItem = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.installSceneEventFilter(filterItem)
    filterItem2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.installSceneEventFilter(filterItem2)

  def test_remove_scene_event_filter(self) -> None:
    """What 'removeSceneEventFilter' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::removeSceneEventFilter(QGraphicsItem *filterItem)
    filterItem = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.removeSceneEventFilter(filterItem)
    filterItem2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.removeSceneEventFilter(filterItem2)

  def test_update_micro_focus(self) -> None:
    """What 'updateMicroFocus' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::updateMicroFocus()
    one.updateMicroFocus()
    other.updateMicroFocus()

  def test_scene_event_filter(self) -> None:
    """What 'sceneEventFilter' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::sceneEventFilter(QGraphicsItem *watched, QEvent
    #      *event)
    watched = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.sceneEventFilter(watched, event), False)
    watched2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.sceneEventFilter(watched2, event), False)
    watched3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.sceneEventFilter(watched3, event), False)
    watched4 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.sceneEventFilter(watched4, event), False)

  def test_scene_event(self) -> None:
    """What 'sceneEvent' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsItem::sceneEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.sceneEvent(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.sceneEvent(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.sceneEvent(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.sceneEvent(event), False)

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::contextMenuEvent(QGraphicsSceneContextMenuEvent
    #      *event)
    event = QGraphicsSceneContextMenuEvent(
        QEvent.Type.GraphicsSceneContextMenu)
    one.contextMenuEvent(event)
    event = QGraphicsSceneContextMenuEvent(
        QEvent.Type.GraphicsSceneContextMenu)
    other.contextMenuEvent(event)

  def test_drag_enter_event(self) -> None:
    """What 'dragEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::dragEnterEvent(QGraphicsSceneDragDropEvent *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dragEnterEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dragEnterEvent(event)

  def test_drag_leave_event(self) -> None:
    """What 'dragLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::dragLeaveEvent(QGraphicsSceneDragDropEvent *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dragLeaveEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dragLeaveEvent(event)

  def test_drag_move_event(self) -> None:
    """What 'dragMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dragMoveEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dragMoveEvent(event)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::dropEvent(QGraphicsSceneDragDropEvent *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dropEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dropEvent(event)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::focusInEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(event)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::focusOutEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(event)

  def test_hover_enter_event(self) -> None:
    """What 'hoverEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::hoverEnterEvent(QGraphicsSceneHoverEvent *event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverEnter)
    one.hoverEnterEvent(event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverLeave)
    other.hoverEnterEvent(event)

  def test_hover_move_event(self) -> None:
    """What 'hoverMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::hoverMoveEvent(QGraphicsSceneHoverEvent *event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverEnter)
    one.hoverMoveEvent(event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverLeave)
    other.hoverMoveEvent(event)

  def test_hover_leave_event(self) -> None:
    """What 'hoverLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::hoverLeaveEvent(QGraphicsSceneHoverEvent *event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverEnter)
    one.hoverLeaveEvent(event)
    event = QGraphicsSceneHoverEvent(QEvent.Type.GraphicsSceneHoverLeave)
    other.hoverLeaveEvent(event)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::keyPressEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(event)

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::keyReleaseEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(event)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::mousePressEvent(QGraphicsSceneMouseEvent *event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    one.mousePressEvent(event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMouseRelease)
    other.mousePressEvent(event)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    one.mouseMoveEvent(event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMouseRelease)
    other.mouseMoveEvent(event)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::mouseReleaseEvent(QGraphicsSceneMouseEvent *event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    one.mouseReleaseEvent(event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMouseRelease)
    other.mouseReleaseEvent(event)

  def test_mouse_double_click_event(self) -> None:
    """What 'mouseDoubleClickEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
    #      *event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    one.mouseDoubleClickEvent(event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMouseRelease)
    other.mouseDoubleClickEvent(event)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::wheelEvent(QGraphicsSceneWheelEvent *event)
    event = QGraphicsSceneWheelEvent(QEvent.Type.GraphicsSceneWheel)
    one.wheelEvent(event)
    event = QGraphicsSceneWheelEvent(QEvent.Type.GraphicsSceneWheel)
    other.wheelEvent(event)

  def test_input_method_event(self) -> None:
    """What 'inputMethodEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::inputMethodEvent(QInputMethodEvent *event)
    event = QInputMethodEvent()
    one.inputMethodEvent(event)
    event = QInputMethodEvent()
    other.inputMethodEvent(event)

  def test_item_change(self) -> None:
    """What 'itemChange' answers."""
    one, other = self.one, self.other
    #  QVariant QGraphicsItem::itemChange(GraphicsItemChange change, const
    #      QVariant &value)
    self.assertAnswer(
        one.itemChange(
            QGraphicsItem.GraphicsItemChange.ItemVisibleChange, QVariant(5)),
        QVariant(5))
    self.assertAnswer(
        other.itemChange(
            QGraphicsItem.GraphicsItemChange
            .ItemTransformOriginPointHasChanged,
            QVariant('12')),
        QVariant('12'))

  def test_add_to_index(self) -> None:
    """What 'addToIndex' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::addToIndex()
    one.addToIndex()
    other.addToIndex()

  def test_remove_from_index(self) -> None:
    """What 'removeFromIndex' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::removeFromIndex()
    one.removeFromIndex()
    other.removeFromIndex()

  def test_prepare_geometry_change(self) -> None:
    """What 'prepareGeometryChange' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItem::prepareGeometryChange()
    one.prepareGeometryChange()
    other.prepareGeometryChange()

class TestQGraphicsItemOfQt(TestQGraphicsItem):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
