"""
TestQGraphicsScene asks each function of QGraphicsScene what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QEvent, QLineF, QList, QObject
from cutienator.QtCore import QPointF, QRectF, QVariant, Qt
from cutienator.QtGui import QBrush, QColor, QFocusEvent, QFont, QImage
from cutienator.QtGui import QInputMethodEvent, QKeyEvent, QPainter
from cutienator.QtGui import QPainterPath, QPalette, QPen, QPixmap, QPolygonF
from cutienator.QtGui import QTransform
from cutienator.QtWidgets import QApplication, QCommonStyle, QGraphicsItem
from cutienator.QtWidgets import QGraphicsItemGroup, QGraphicsProxyWidget
from cutienator.QtWidgets import QGraphicsRectItem, QGraphicsScene
from cutienator.QtWidgets import QGraphicsSceneContextMenuEvent
from cutienator.QtWidgets import QGraphicsSceneDragDropEvent
from cutienator.QtWidgets import QGraphicsSceneHelpEvent
from cutienator.QtWidgets import QGraphicsSceneMouseEvent
from cutienator.QtWidgets import QGraphicsSceneWheelEvent, QGraphicsTextItem
from cutienator.QtWidgets import QGraphicsWidget, QWidget

from tests.charon_test import CharonTest


class TestQGraphicsScene(CharonTest):
  """The functions of QGraphicsScene."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsScene()
    self.other = QGraphicsScene()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsScene::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphicsScene.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsScene.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsScene.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsScene.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsScene::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_scene_rect(self) -> None:
    """What 'sceneRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsScene::sceneRect() const
    self.assertAnswer(one.sceneRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.sceneRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsScene::width() const
    self.assertAnswer(one.width(), 0.0)
    self.assertAnswer(other.width(), 0.0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsScene::height() const
    self.assertAnswer(one.height(), 0.0)
    self.assertAnswer(other.height(), 0.0)

  def test_item_index_method(self) -> None:
    """What 'itemIndexMethod' answers."""
    one, other = self.one, self.other
    #  ItemIndexMethod QGraphicsScene::itemIndexMethod() const
    self.assertAnswer(
        one.itemIndexMethod(), QGraphicsScene.ItemIndexMethod.BspTreeIndex)
    self.assertAnswer(
        other.itemIndexMethod(), QGraphicsScene.ItemIndexMethod.BspTreeIndex)

  def test_bsp_tree_depth(self) -> None:
    """What 'bspTreeDepth' answers."""
    one, other = self.one, self.other
    #  int QGraphicsScene::bspTreeDepth() const
    self.assertAnswer(one.bspTreeDepth(), 0)
    self.assertAnswer(other.bspTreeDepth(), 0)

  def test_items_bounding_rect(self) -> None:
    """What 'itemsBoundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsScene::itemsBoundingRect() const
    self.assertAnswer(one.itemsBoundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.itemsBoundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_items(self) -> None:
    """What 'items' answers."""
    one, other = self.one, self.other
    #  QList<QGraphicsItem *> QGraphicsScene::items(Qt::SortOrder order)
    #      const
    self.assertEqual(len(one.items(Qt.SortOrder.DescendingOrder)), 0)
    self.assertEqual(len(other.items(Qt.SortOrder.DescendingOrder)), 0)
    self.assertEqual(len(one.items()), 0)
    #  QList<QGraphicsItem *> QGraphicsScene::items(const QPointF &pos,
    #      Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
    #      &deviceTransform) const
    self.assertEqual(
        len(
            one.items(
                QPointF(1.5, -2.0),
                Qt.ItemSelectionMode.IntersectsItemShape,
                Qt.SortOrder.DescendingOrder,
                QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))),
        0)
    self.assertEqual(
        len(
            other.items(
                QPointF(-0.75, 3.25),
                Qt.ItemSelectionMode.IntersectsItemBoundingRect,
                Qt.SortOrder.DescendingOrder,
                QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))),
        0)
    self.assertEqual(len(one.items(QPointF(1.5, -2.0))), 0)
    self.assertEqual(
        len(
            one.items(
                QPointF(1.5, -2.0),
                Qt.ItemSelectionMode.IntersectsItemShape)),
        0)
    self.assertEqual(
        len(
            one.items(
                QPointF(1.5, -2.0),
                Qt.ItemSelectionMode.IntersectsItemShape,
                Qt.SortOrder.DescendingOrder)),
        0)
    #  QList<QGraphicsItem *> QGraphicsScene::items(const QRectF &rect,
    #      Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
    #      &deviceTransform) const
    self.assertEqual(
        len(
            one.items(
                QRectF(1.5, 2.0, 40.0, 30.5),
                Qt.ItemSelectionMode.IntersectsItemShape,
                Qt.SortOrder.DescendingOrder,
                QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))),
        0)
    self.assertEqual(
        len(
            other.items(
                QRectF(-5.25, 10.0, 25.0, 15.0),
                Qt.ItemSelectionMode.IntersectsItemBoundingRect,
                Qt.SortOrder.DescendingOrder,
                QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))),
        0)
    self.assertEqual(len(one.items(QRectF(1.5, 2.0, 40.0, 30.5))), 0)
    self.assertEqual(
        len(
            one.items(
                QRectF(1.5, 2.0, 40.0, 30.5),
                Qt.ItemSelectionMode.IntersectsItemShape)),
        0)
    self.assertEqual(
        len(
            one.items(
                QRectF(1.5, 2.0, 40.0, 30.5),
                Qt.ItemSelectionMode.IntersectsItemShape,
                Qt.SortOrder.DescendingOrder)),
        0)
    #  QList<QGraphicsItem *> QGraphicsScene::items(const QPolygonF &polygon,
    #      Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
    #      &deviceTransform) const
    self.assertEqual(
        len(
            one.items(
                QPolygonF(
                    [
                        QPointF(1.5, 2.0),
                        QPointF(30.0, 4.5),
                        QPointF(15.0, 26.0)]),
                Qt.ItemSelectionMode.IntersectsItemShape,
                Qt.SortOrder.DescendingOrder,
                QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))),
        0)
    self.assertEqual(
        len(
            other.items(
                QPolygonF(
                    [
                        QPointF(0.0, 0.0),
                        QPointF(9.0, 1.0),
                        QPointF(8.5, 7.0)]),
                Qt.ItemSelectionMode.IntersectsItemBoundingRect,
                Qt.SortOrder.DescendingOrder,
                QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))),
        0)
    self.assertEqual(
        len(
            one.items(
                QPolygonF(
                    [
                        QPointF(1.5, 2.0),
                        QPointF(30.0, 4.5),
                        QPointF(15.0, 26.0)]))),
        0)
    self.assertEqual(
        len(
            one.items(
                QPolygonF(
                    [
                        QPointF(1.5, 2.0),
                        QPointF(30.0, 4.5),
                        QPointF(15.0, 26.0)]),
                Qt.ItemSelectionMode.IntersectsItemShape)),
        0)
    self.assertEqual(
        len(
            one.items(
                QPolygonF(
                    [
                        QPointF(1.5, 2.0),
                        QPointF(30.0, 4.5),
                        QPointF(15.0, 26.0)]),
                Qt.ItemSelectionMode.IntersectsItemShape,
                Qt.SortOrder.DescendingOrder)),
        0)
    #  QList<QGraphicsItem *> QGraphicsScene::items(const QPainterPath &path,
    #      Qt::ItemSelectionMode mode, Qt::SortOrder order, const QTransform
    #      &deviceTransform) const
    self.assertEqual(
        len(
            one.items(
                QPainterPath(QPointF(1.5, -2.0)),
                Qt.ItemSelectionMode.IntersectsItemShape,
                Qt.SortOrder.DescendingOrder,
                QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))),
        0)
    self.assertEqual(
        len(
            other.items(
                QPainterPath(QPointF(4.0, 0.5)),
                Qt.ItemSelectionMode.IntersectsItemBoundingRect,
                Qt.SortOrder.DescendingOrder,
                QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))),
        0)
    self.assertEqual(len(one.items(QPainterPath(QPointF(1.5, -2.0)))), 0)
    self.assertEqual(
        len(
            one.items(
                QPainterPath(QPointF(1.5, -2.0)),
                Qt.ItemSelectionMode.IntersectsItemShape)),
        0)
    self.assertEqual(
        len(
            one.items(
                QPainterPath(QPointF(1.5, -2.0)),
                Qt.ItemSelectionMode.IntersectsItemShape,
                Qt.SortOrder.DescendingOrder)),
        0)
    #  QList<QGraphicsItem *> QGraphicsScene::items(qreal x, qreal y, qreal
    #      w, qreal h, Qt::ItemSelectionMode mode, Qt::SortOrder order, const
    #      QTransform &deviceTransform) const
    self.assertEqual(
        len(
            one.items(
                1.5,
                0.25,
                3.0,
                -2.5,
                Qt.ItemSelectionMode.IntersectsItemShape,
                Qt.SortOrder.DescendingOrder,
                QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))),
        0)
    self.assertEqual(
        len(
            other.items(
                0.25,
                3.0,
                -2.5,
                1.5,
                Qt.ItemSelectionMode.IntersectsItemBoundingRect,
                Qt.SortOrder.DescendingOrder,
                QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))),
        0)
    self.assertEqual(
        len(
            one.items(
                1.5,
                0.25,
                3.0,
                -2.5,
                Qt.ItemSelectionMode.IntersectsItemShape,
                Qt.SortOrder.DescendingOrder)),
        0)

  def test_colliding_items(self) -> None:
    """What 'collidingItems' answers."""
    one, other = self.one, self.other
    #  QList<QGraphicsItem *> QGraphicsScene::collidingItems(const
    #      QGraphicsItem *item, Qt::ItemSelectionMode mode) const
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    self.assertEqual(
        len(
            one.collidingItems(
                item, Qt.ItemSelectionMode.IntersectsItemShape)),
        0)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    self.assertEqual(
        len(
            other.collidingItems(
                item2, Qt.ItemSelectionMode.IntersectsItemBoundingRect)),
        0)
    item3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    self.assertEqual(len(one.collidingItems(item3)), 0)

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QGraphicsItem *QGraphicsScene::itemAt(const QPointF &pos, const
    #      QTransform &deviceTransform) const
    self.assertIsNone(
        one.itemAt(
            QPointF(1.5, -2.0),
            QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)))
    self.assertIsNone(
        other.itemAt(
            QPointF(-0.75, 3.25),
            QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)))
    #  QGraphicsItem *QGraphicsScene::itemAt(qreal x, qreal y, const
    #      QTransform &deviceTransform) const
    self.assertIsNone(
        one.itemAt(
            1.5,
            0.25,
            QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0)))
    self.assertIsNone(
        other.itemAt(
            0.25,
            3.0,
            QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0)))

  def test_selected_items(self) -> None:
    """What 'selectedItems' answers."""
    one, other = self.one, self.other
    #  QList<QGraphicsItem *> QGraphicsScene::selectedItems() const
    self.assertEqual(len(one.selectedItems()), 0)
    self.assertEqual(len(other.selectedItems()), 0)

  def test_selection_area(self) -> None:
    """What 'selectionArea' answers."""
    one, other = self.one, self.other
    #  QPainterPath QGraphicsScene::selectionArea() const
    given = one.selectionArea()
    self.assertIs(type(given), QPainterPath)
    given = other.selectionArea()
    self.assertIs(type(given), QPainterPath)

  def test_focus_item(self) -> None:
    """What 'focusItem' answers."""
    one, other = self.one, self.other
    #  QGraphicsItem *QGraphicsScene::focusItem() const
    self.assertIsNone(one.focusItem())
    self.assertIsNone(other.focusItem())

  def test_has_focus(self) -> None:
    """What 'hasFocus' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsScene::hasFocus() const
    self.assertAnswer(one.hasFocus(), False)
    self.assertAnswer(other.hasFocus(), False)

  def test_sticky_focus(self) -> None:
    """What 'stickyFocus' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsScene::stickyFocus() const
    self.assertAnswer(one.stickyFocus(), False)
    self.assertAnswer(other.stickyFocus(), False)

  def test_mouse_grabber_item(self) -> None:
    """What 'mouseGrabberItem' answers."""
    one, other = self.one, self.other
    #  QGraphicsItem *QGraphicsScene::mouseGrabberItem() const
    self.assertIsNone(one.mouseGrabberItem())
    self.assertIsNone(other.mouseGrabberItem())

  def test_background_brush(self) -> None:
    """What 'backgroundBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QGraphicsScene::backgroundBrush() const
    self.assertAnswer(
        one.backgroundBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.backgroundBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_foreground_brush(self) -> None:
    """What 'foregroundBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QGraphicsScene::foregroundBrush() const
    self.assertAnswer(
        one.foregroundBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.foregroundBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_input_method_query(self) -> None:
    """What 'inputMethodQuery' answers."""
    one, other = self.one, self.other
    #  QVariant QGraphicsScene::inputMethodQuery(Qt::InputMethodQuery query)
    #      const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled), QVariant())
    self.assertAnswer(
        other.inputMethodQuery(Qt.InputMethodQuery.ImQueryAll), QVariant())

  def test_views(self) -> None:
    """What 'views' answers."""
    one, other = self.one, self.other
    #  QList<QGraphicsView *> QGraphicsScene::views() const
    self.assertEqual(len(one.views()), 0)
    self.assertEqual(len(other.views()), 0)

  def test_palette(self) -> None:
    """What 'palette' answers."""
    one, other = self.one, self.other
    #  QPalette QGraphicsScene::palette() const
    given = one.palette()
    self.assertIs(type(given), QPalette)
    given = other.palette()
    self.assertIs(type(given), QPalette)

  def test_is_active(self) -> None:
    """What 'isActive' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsScene::isActive() const
    self.assertAnswer(one.isActive(), False)
    self.assertAnswer(other.isActive(), False)

  def test_active_panel(self) -> None:
    """What 'activePanel' answers."""
    one, other = self.one, self.other
    #  QGraphicsItem *QGraphicsScene::activePanel() const
    self.assertIsNone(one.activePanel())
    self.assertIsNone(other.activePanel())

  def test_active_window(self) -> None:
    """What 'activeWindow' answers."""
    one, other = self.one, self.other
    #  QGraphicsWidget *QGraphicsScene::activeWindow() const
    self.assertIsNone(one.activeWindow())
    self.assertIsNone(other.activeWindow())

  def test_minimum_render_size(self) -> None:
    """What 'minimumRenderSize' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsScene::minimumRenderSize() const
    self.assertAnswer(one.minimumRenderSize(), 0.0)
    self.assertAnswer(other.minimumRenderSize(), 0.0)

  def test_focus_on_touch(self) -> None:
    """What 'focusOnTouch' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsScene::focusOnTouch() const
    self.assertAnswer(one.focusOnTouch(), True)
    self.assertAnswer(other.focusOnTouch(), True)

  def test_set_scene_rect(self) -> None:
    """What 'setSceneRect' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setSceneRect(const QRectF &rect)
    one.setSceneRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.sceneRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.width(), 40.0)
    self.assertAnswer(one.height(), 30.5)
    other.setSceneRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.sceneRect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.width(), 25.0)
    self.assertAnswer(other.height(), 15.0)
    #  void QGraphicsScene::setSceneRect(qreal x, qreal y, qreal w, qreal h)
    one.setSceneRect(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.sceneRect(), QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(one.width(), 3.0)
    self.assertAnswer(one.height(), -2.5)
    other.setSceneRect(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.sceneRect(), QRectF(0.25, 3.0, -2.5, 1.5))
    self.assertAnswer(other.width(), -2.5)
    self.assertAnswer(other.height(), 1.5)

  def test_set_item_index_method(self) -> None:
    """What 'setItemIndexMethod' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setItemIndexMethod(ItemIndexMethod method)
    one.setItemIndexMethod(QGraphicsScene.ItemIndexMethod.NoIndex)
    self.assertAnswer(
        one.itemIndexMethod(), QGraphicsScene.ItemIndexMethod.NoIndex)
    other.setItemIndexMethod(QGraphicsScene.ItemIndexMethod.NoIndex)
    self.assertAnswer(
        other.itemIndexMethod(), QGraphicsScene.ItemIndexMethod.NoIndex)

  def test_set_bsp_tree_depth(self) -> None:
    """What 'setBspTreeDepth' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setBspTreeDepth(int depth)
    one.setBspTreeDepth(2)
    self.assertAnswer(one.bspTreeDepth(), 2)
    other.setBspTreeDepth(3)
    self.assertAnswer(other.bspTreeDepth(), 3)

  def test_set_selection_area(self) -> None:
    """What 'setSelectionArea' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setSelectionArea(const QPainterPath &path, const
    #      QTransform &deviceTransform)
    one.setSelectionArea(
        QPainterPath(QPointF(1.5, -2.0)),
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    other.setSelectionArea(
        QPainterPath(QPointF(4.0, 0.5)),
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    #  void QGraphicsScene::setSelectionArea(const QPainterPath &path,
    #      Qt::ItemSelectionOperation selectionOperation,
    #      Qt::ItemSelectionMode mode, const QTransform &deviceTransform)
    one.setSelectionArea(
        QPainterPath(QPointF(1.5, -2.0)),
        Qt.ItemSelectionOperation.AddToSelection,
        Qt.ItemSelectionMode.IntersectsItemShape,
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    other.setSelectionArea(
        QPainterPath(QPointF(4.0, 0.5)),
        Qt.ItemSelectionOperation.AddToSelection,
        Qt.ItemSelectionMode.IntersectsItemBoundingRect,
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    one.setSelectionArea(QPainterPath(QPointF(1.5, -2.0)))
    one.setSelectionArea(
        QPainterPath(QPointF(1.5, -2.0)),
        Qt.ItemSelectionOperation.AddToSelection)
    one.setSelectionArea(
        QPainterPath(QPointF(1.5, -2.0)),
        Qt.ItemSelectionOperation.AddToSelection,
        Qt.ItemSelectionMode.IntersectsItemShape)

  def test_set_focus_item(self) -> None:
    """What 'setFocusItem' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setFocusItem(QGraphicsItem *item, Qt::FocusReason
    #      focusReason)
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.setFocusItem(item, Qt.FocusReason.TabFocusReason)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.setFocusItem(item2, Qt.FocusReason.NoFocusReason)
    item3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.setFocusItem(item3)

  def test_set_focus(self) -> None:
    """What 'setFocus' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setFocus(Qt::FocusReason focusReason)
    one.setFocus(Qt.FocusReason.TabFocusReason)
    other.setFocus(Qt.FocusReason.NoFocusReason)
    one.setFocus()

  def test_set_sticky_focus(self) -> None:
    """What 'setStickyFocus' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setStickyFocus(bool enabled)
    one.setStickyFocus(True)
    self.assertAnswer(one.stickyFocus(), True)
    other.setStickyFocus(False)

  def test_set_background_brush(self) -> None:
    """What 'setBackgroundBrush' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setBackgroundBrush(const QBrush &brush)
    one.setBackgroundBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.backgroundBrush(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setBackgroundBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.backgroundBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_foreground_brush(self) -> None:
    """What 'setForegroundBrush' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setForegroundBrush(const QBrush &brush)
    one.setForegroundBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.foregroundBrush(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setForegroundBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.foregroundBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_style(self) -> None:
    """What 'setStyle' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setStyle(QStyle *style)
    style = QCommonStyle()
    one.setStyle(style)
    self.assertEqual(len(one.children()), 2)
    style2 = QCommonStyle()
    other.setStyle(style2)
    self.assertEqual(len(other.children()), 2)

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setFont(const QFont &font)
    one.setFont(QFont('Hello World', 12))
    self.assertAnswer(one.font(), QFont('Hello World', 12, 400, False))
    other.setFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.font(), QFont('abcdefgh', 9, 75, False))

  def test_set_palette(self) -> None:
    """What 'setPalette' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setPalette(const QPalette &palette)
    one.setPalette(QPalette(QColor(12, 34, 56)))
    other.setPalette(QPalette(QColor(200, 100, 50)))

  def test_set_active_panel(self) -> None:
    """What 'setActivePanel' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setActivePanel(QGraphicsItem *item)
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.setActivePanel(item)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.setActivePanel(item2)

  def test_set_active_window(self) -> None:
    """What 'setActiveWindow' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setActiveWindow(QGraphicsWidget *widget)
    widget = QGraphicsWidget()
    one.setActiveWindow(widget)
    widget2 = QGraphicsWidget()
    other.setActiveWindow(widget2)

  def test_set_minimum_render_size(self) -> None:
    """What 'setMinimumRenderSize' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setMinimumRenderSize(qreal minSize)
    one.setMinimumRenderSize(1.5)
    self.assertAnswer(one.minimumRenderSize(), 1.5)
    other.setMinimumRenderSize(0.25)
    self.assertAnswer(other.minimumRenderSize(), 0.25)

  def test_set_focus_on_touch(self) -> None:
    """What 'setFocusOnTouch' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::setFocusOnTouch(bool enabled)
    one.setFocusOnTouch(True)
    other.setFocusOnTouch(False)
    self.assertAnswer(other.focusOnTouch(), False)

  def test_made(self) -> None:
    """What a new QGraphicsScene answers."""
    #  QGraphicsScene::QGraphicsScene(QObject *parent)
    parent = QObject()
    made = QGraphicsScene(parent)
    parent2 = QObject()
    made = QGraphicsScene(parent2)
    made = QGraphicsScene()
    #  QGraphicsScene::QGraphicsScene(const QRectF &sceneRect, QObject
    #      *parent)
    parent3 = QObject()
    made = QGraphicsScene(QRectF(1.5, 2.0, 40.0, 30.5), parent3)
    self.assertAnswer(made.sceneRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(made.width(), 40.0)
    self.assertAnswer(made.height(), 30.5)
    parent4 = QObject()
    made = QGraphicsScene(QRectF(-5.25, 10.0, 25.0, 15.0), parent4)
    self.assertAnswer(made.sceneRect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(made.width(), 25.0)
    self.assertAnswer(made.height(), 15.0)
    made = QGraphicsScene(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(made.sceneRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(made.width(), 40.0)
    self.assertAnswer(made.height(), 30.5)
    #  QGraphicsScene::QGraphicsScene(qreal x, qreal y, qreal width, qreal
    #      height, QObject *parent)
    parent5 = QObject()
    made = QGraphicsScene(1.5, 0.25, 3.0, -2.5, parent5)
    self.assertAnswer(made.sceneRect(), QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(made.width(), 3.0)
    self.assertAnswer(made.height(), -2.5)
    parent6 = QObject()
    made = QGraphicsScene(0.25, 3.0, -2.5, 1.5, parent6)
    self.assertAnswer(made.sceneRect(), QRectF(0.25, 3.0, -2.5, 1.5))
    self.assertAnswer(made.width(), -2.5)
    self.assertAnswer(made.height(), 1.5)
    made = QGraphicsScene(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(made.sceneRect(), QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(made.width(), 3.0)
    self.assertAnswer(made.height(), -2.5)

  def test_render(self) -> None:
    """What 'render' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::render(QPainter *painter, const QRectF &target,
    #      const QRectF &source, Qt::AspectRatioMode aspectRatioMode)
    painter = QPainter(QPixmap(40, 30))
    one.render(
        painter,
        QRectF(1.5, 2.0, 40.0, 30.5),
        QRectF(-5.25, 10.0, 25.0, 15.0),
        Qt.AspectRatioMode.KeepAspectRatio)
    painter2 = QPainter(QPixmap(40, 30))
    other.render(
        painter2,
        QRectF(-5.25, 10.0, 25.0, 15.0),
        QRectF(20.0, 8.5, 12.25, 60.0),
        Qt.AspectRatioMode.KeepAspectRatioByExpanding)
    painter3 = QPainter(QPixmap(40, 30))
    one.render(painter3)
    painter4 = QPainter(QPixmap(40, 30))
    one.render(painter4, QRectF(1.5, 2.0, 40.0, 30.5))
    painter5 = QPainter(QPixmap(40, 30))
    one.render(
        painter5,
        QRectF(1.5, 2.0, 40.0, 30.5),
        QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_create_item_group(self) -> None:
    """What 'createItemGroup' answers."""
    one, other = self.one, self.other
    #  QGraphicsItemGroup *QGraphicsScene::createItemGroup(const
    #      QList<QGraphicsItem *> &items)
    self.assertIsNotNone(
        one.createItemGroup(
            QList[QGraphicsItem](
                [QGraphicsItemGroup(), QGraphicsItemGroup()])))
    self.assertIsNotNone(
        other.createItemGroup(
            QList[QGraphicsItem](
                [QGraphicsItemGroup(), QGraphicsItemGroup()])))

  def test_add_item(self) -> None:
    """What 'addItem' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::addItem(QGraphicsItem *item)
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.addItem(item)
    self.assertAnswer(one.sceneRect(), QRectF(1.0, -2.5, 41.0, 31.5))
    self.assertAnswer(one.width(), 41.0)
    self.assertAnswer(one.height(), 31.5)
    self.assertAnswer(one.itemsBoundingRect(), QRectF(1.0, -2.5, 41.0, 31.5))
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.addItem(item2)
    self.assertAnswer(other.sceneRect(), QRectF(-0.5, -0.5, 10.0, 2.0))
    self.assertAnswer(other.width(), 10.0)
    self.assertAnswer(other.height(), 2.0)
    self.assertAnswer(
        other.itemsBoundingRect(), QRectF(-0.5, -0.5, 10.0, 2.0))

  def test_add_ellipse(self) -> None:
    """What 'addEllipse' answers."""
    one, other = self.one, self.other
    #  QGraphicsEllipseItem *QGraphicsScene::addEllipse(const QRectF &rect,
    #      const QPen &pen, const QBrush &brush)
    self.assertIsNotNone(
        one.addEllipse(
            QRectF(1.5, 2.0, 40.0, 30.5),
            QPen(QBrush(QColor(12, 34, 56)), 2.5),
            QBrush(QColor(12, 34, 56))))
    self.assertAnswer(one.sceneRect(), QRectF(0.25, 0.75, 42.5, 33.0))
    self.assertAnswer(one.width(), 42.5)
    self.assertAnswer(one.height(), 33.0)
    self.assertAnswer(
        one.itemsBoundingRect(), QRectF(0.25, 0.75, 42.5, 33.0))
    self.assertIsNotNone(
        other.addEllipse(
            QRectF(-5.25, 10.0, 25.0, 15.0),
            QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine),
            QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern)))
    self.assertAnswer(other.sceneRect(), QRectF(-5.75, 9.5, 26.0, 16.0))
    self.assertAnswer(other.width(), 26.0)
    self.assertAnswer(other.height(), 16.0)
    self.assertAnswer(
        other.itemsBoundingRect(), QRectF(-5.75, 9.5, 26.0, 16.0))
    self.assertIsNotNone(one.addEllipse(QRectF(1.5, 2.0, 40.0, 30.5)))
    self.assertIsNotNone(
        one.addEllipse(
            QRectF(1.5, 2.0, 40.0, 30.5),
            QPen(QBrush(QColor(12, 34, 56)), 2.5)))
    #  QGraphicsEllipseItem *QGraphicsScene::addEllipse(qreal x, qreal y,
    #      qreal w, qreal h, const QPen &pen, const QBrush &brush)
    self.assertIsNotNone(
        one.addEllipse(
            1.5,
            0.25,
            3.0,
            -2.5,
            QPen(QBrush(QColor(12, 34, 56)), 2.5),
            QBrush(QColor(12, 34, 56))))
    self.assertAnswer(one.sceneRect(), QRectF(0.25, -3.5, 42.5, 37.25))
    self.assertAnswer(one.height(), 37.25)
    self.assertAnswer(
        one.itemsBoundingRect(), QRectF(0.25, -3.5, 42.5, 37.25))
    self.assertIsNotNone(
        other.addEllipse(
            0.25,
            3.0,
            -2.5,
            1.5,
            QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine),
            QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern)))
    self.assertAnswer(other.sceneRect(), QRectF(-5.75, 2.5, 26.0, 23.0))
    self.assertAnswer(other.height(), 23.0)
    self.assertAnswer(
        other.itemsBoundingRect(), QRectF(-5.75, 2.5, 26.0, 23.0))
    self.assertIsNotNone(one.addEllipse(1.5, 0.25, 3.0, -2.5))
    self.assertIsNotNone(
        one.addEllipse(
            1.5, 0.25, 3.0, -2.5, QPen(QBrush(QColor(12, 34, 56)), 2.5)))

  def test_add_line(self) -> None:
    """What 'addLine' answers."""
    one, other = self.one, self.other
    #  QGraphicsLineItem *QGraphicsScene::addLine(const QLineF &line, const
    #      QPen &pen)
    self.assertIsNotNone(
        one.addLine(
            QLineF(1.5, -2.0, 4.5, 2.0),
            QPen(QBrush(QColor(12, 34, 56)), 2.5)))
    self.assertAnswer(one.sceneRect(), QRectF(-0.25, -3.75, 6.5, 7.5))
    self.assertAnswer(one.width(), 6.5)
    self.assertAnswer(one.height(), 7.5)
    self.assertAnswer(
        one.itemsBoundingRect(), QRectF(-0.25, -3.75, 6.5, 7.5))
    self.assertIsNotNone(
        other.addLine(
            QLineF(0.25, 3.0, -1.0, 0.5),
            QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine)))
    self.assertAnswer(
        other.sceneRect(),
        QRectF(
            -1.6708203932499368,
            -0.17082039324993709,
            2.5916407864998736,
            3.841640786499874))
    self.assertAnswer(other.width(), 2.5916407864998736)
    self.assertAnswer(other.height(), 3.841640786499874)
    self.assertAnswer(
        other.itemsBoundingRect(),
        QRectF(
            -1.6708203932499368,
            -0.17082039324993709,
            2.5916407864998736,
            3.841640786499874))
    self.assertIsNotNone(one.addLine(QLineF(1.5, -2.0, 4.5, 2.0)))
    #  QGraphicsLineItem *QGraphicsScene::addLine(qreal x1, qreal y1, qreal
    #      x2, qreal y2, const QPen &pen)
    self.assertIsNotNone(
        one.addLine(
            1.5, 0.25, 3.0, -2.5, QPen(QBrush(QColor(12, 34, 56)), 2.5)))
    self.assertAnswer(
        one.sceneRect(),
        QRectF(-0.25, -4.195934629493697, 6.5, 7.945934629493697))
    self.assertAnswer(one.height(), 7.945934629493697)
    self.assertAnswer(
        one.itemsBoundingRect(),
        QRectF(-0.25, -4.195934629493697, 6.5, 7.945934629493697))
    self.assertIsNotNone(
        other.addLine(
            0.25,
            3.0,
            -2.5,
            1.5,
            QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine)))
    self.assertAnswer(
        other.sceneRect(),
        QRectF(
            -3.178373851797479,
            -0.17082039324993709,
            4.106747703594958,
            3.8491942450474155))
    self.assertAnswer(other.width(), 4.106747703594958)
    self.assertAnswer(other.height(), 3.8491942450474155)
    self.assertAnswer(
        other.itemsBoundingRect(),
        QRectF(
            -3.178373851797479,
            -0.17082039324993709,
            4.106747703594958,
            3.8491942450474155))
    self.assertIsNotNone(one.addLine(1.5, 0.25, 3.0, -2.5))

  def test_add_path(self) -> None:
    """What 'addPath' answers."""
    one, other = self.one, self.other
    #  QGraphicsPathItem *QGraphicsScene::addPath(const QPainterPath &path,
    #      const QPen &pen, const QBrush &brush)
    self.assertIsNotNone(
        one.addPath(
            QPainterPath(QPointF(1.5, -2.0)),
            QPen(QBrush(QColor(12, 34, 56)), 2.5),
            QBrush(QColor(12, 34, 56))))
    self.assertIsNotNone(
        other.addPath(
            QPainterPath(QPointF(4.0, 0.5)),
            QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine),
            QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern)))
    self.assertIsNotNone(one.addPath(QPainterPath(QPointF(1.5, -2.0))))
    self.assertIsNotNone(
        one.addPath(
            QPainterPath(QPointF(1.5, -2.0)),
            QPen(QBrush(QColor(12, 34, 56)), 2.5)))

  def test_add_pixmap(self) -> None:
    """What 'addPixmap' answers."""
    one, other = self.one, self.other
    #  QGraphicsPixmapItem *QGraphicsScene::addPixmap(const QPixmap &pixmap)
    self.assertIsNotNone(
        one.addPixmap(
            QPixmap.fromImage(
                QImage.fromData(
                    QByteArray(
                        b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 2'
                        b'00 100 50 9 8 7 ')))))
    self.assertAnswer(one.sceneRect(), QRectF(0.0, 0.0, 3.0, 2.0))
    self.assertAnswer(one.width(), 3.0)
    self.assertAnswer(one.height(), 2.0)
    self.assertAnswer(one.itemsBoundingRect(), QRectF(0.0, 0.0, 3.0, 2.0))
    self.assertIsNotNone(
        other.addPixmap(
            QPixmap.fromImage(
                QImage.fromData(
                    QByteArray(
                        b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))))
    self.assertAnswer(other.sceneRect(), QRectF(0.0, 0.0, 2.0, 2.0))
    self.assertAnswer(other.width(), 2.0)
    self.assertAnswer(other.height(), 2.0)
    self.assertAnswer(other.itemsBoundingRect(), QRectF(0.0, 0.0, 2.0, 2.0))

  def test_add_polygon(self) -> None:
    """What 'addPolygon' answers."""
    one, other = self.one, self.other
    #  QGraphicsPolygonItem *QGraphicsScene::addPolygon(const QPolygonF
    #      &polygon, const QPen &pen, const QBrush &brush)
    self.assertIsNotNone(
        one.addPolygon(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)]),
            QPen(QBrush(QColor(12, 34, 56)), 2.5),
            QBrush(QColor(12, 34, 56))))
    self.assertAnswer(
        one.sceneRect(),
        QRectF(
            0.14555191041991744,
            0.6455519104199177,
            30.879606782456563,
            27.094833777486663))
    self.assertAnswer(one.width(), 30.879606782456563)
    self.assertAnswer(one.height(), 27.094833777486663)
    self.assertAnswer(
        one.itemsBoundingRect(),
        QRectF(
            0.14555191041991744,
            0.6455519104199177,
            30.879606782456563,
            27.094833777486663))
    self.assertIsNotNone(
        other.addPolygon(
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]),
            QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine),
            QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern)))
    self.assertAnswer(
        other.sceneRect(),
        QRectF(
            -0.5521576303742333,
            -0.5521576303742326,
            10.050430509496673,
            8.091953249423543))
    self.assertAnswer(other.width(), 10.050430509496673)
    self.assertAnswer(other.height(), 8.091953249423543)
    self.assertAnswer(
        other.itemsBoundingRect(),
        QRectF(
            -0.5521576303742333,
            -0.5521576303742326,
            10.050430509496673,
            8.091953249423543))
    self.assertIsNotNone(
        one.addPolygon(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)])))
    self.assertIsNotNone(
        one.addPolygon(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)]),
            QPen(QBrush(QColor(12, 34, 56)), 2.5)))

  def test_add_rect(self) -> None:
    """What 'addRect' answers."""
    one, other = self.one, self.other
    #  QGraphicsRectItem *QGraphicsScene::addRect(const QRectF &rect, const
    #      QPen &pen, const QBrush &brush)
    self.assertIsNotNone(
        one.addRect(
            QRectF(1.5, 2.0, 40.0, 30.5),
            QPen(QBrush(QColor(12, 34, 56)), 2.5),
            QBrush(QColor(12, 34, 56))))
    self.assertAnswer(one.sceneRect(), QRectF(0.25, 0.75, 42.5, 33.0))
    self.assertAnswer(one.width(), 42.5)
    self.assertAnswer(one.height(), 33.0)
    self.assertAnswer(
        one.itemsBoundingRect(), QRectF(0.25, 0.75, 42.5, 33.0))
    self.assertIsNotNone(
        other.addRect(
            QRectF(-5.25, 10.0, 25.0, 15.0),
            QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine),
            QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern)))
    self.assertAnswer(other.sceneRect(), QRectF(-5.75, 9.5, 26.0, 16.0))
    self.assertAnswer(other.width(), 26.0)
    self.assertAnswer(other.height(), 16.0)
    self.assertAnswer(
        other.itemsBoundingRect(), QRectF(-5.75, 9.5, 26.0, 16.0))
    self.assertIsNotNone(one.addRect(QRectF(1.5, 2.0, 40.0, 30.5)))
    self.assertIsNotNone(
        one.addRect(
            QRectF(1.5, 2.0, 40.0, 30.5),
            QPen(QBrush(QColor(12, 34, 56)), 2.5)))
    #  QGraphicsRectItem *QGraphicsScene::addRect(qreal x, qreal y, qreal w,
    #      qreal h, const QPen &pen, const QBrush &brush)
    self.assertIsNotNone(
        one.addRect(
            1.5,
            0.25,
            3.0,
            -2.5,
            QPen(QBrush(QColor(12, 34, 56)), 2.5),
            QBrush(QColor(12, 34, 56))))
    self.assertAnswer(one.sceneRect(), QRectF(0.25, -1.0, 42.5, 34.75))
    self.assertAnswer(one.height(), 34.75)
    self.assertAnswer(
        one.itemsBoundingRect(), QRectF(0.25, -1.0, 42.5, 34.75))
    self.assertIsNotNone(
        other.addRect(
            0.25,
            3.0,
            -2.5,
            1.5,
            QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine),
            QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern)))
    self.assertAnswer(other.sceneRect(), QRectF(-5.75, 2.5, 26.0, 23.0))
    self.assertAnswer(other.height(), 23.0)
    self.assertAnswer(
        other.itemsBoundingRect(), QRectF(-5.75, 2.5, 26.0, 23.0))
    self.assertIsNotNone(one.addRect(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(one.sceneRect(), QRectF(0.25, -1.75, 42.5, 35.5))
    self.assertAnswer(one.height(), 35.5)
    self.assertAnswer(
        one.itemsBoundingRect(), QRectF(0.25, -1.75, 42.5, 35.5))
    self.assertIsNotNone(
        one.addRect(
            1.5, 0.25, 3.0, -2.5, QPen(QBrush(QColor(12, 34, 56)), 2.5)))

  def test_add_text(self) -> None:
    """What 'addText' answers."""
    one, other = self.one, self.other
    #  QGraphicsTextItem *QGraphicsScene::addText(const QString &text, const
    #      QFont &font)
    self.assertIs(
        type(one.addText('Hello World', QFont('Hello World', 12))),
        QGraphicsTextItem)
    self.assertIs(
        type(other.addText('abcdefgh', QFont('abcdefgh', 9, 75))),
        QGraphicsTextItem)
    self.assertIs(type(one.addText('Hello World')), QGraphicsTextItem)

  def test_add_simple_text(self) -> None:
    """What 'addSimpleText' answers."""
    one, other = self.one, self.other
    #  QGraphicsSimpleTextItem *QGraphicsScene::addSimpleText(const QString
    #      &text, const QFont &font)
    self.assertIsNotNone(
        one.addSimpleText('Hello World', QFont('Hello World', 12)))
    self.assertIsNotNone(
        other.addSimpleText('abcdefgh', QFont('abcdefgh', 9, 75)))
    self.assertAnswer(other.height(), 12.0)
    self.assertIsNotNone(one.addSimpleText('Hello World'))

  def test_add_widget(self) -> None:
    """What 'addWidget' answers."""
    one, other = self.one, self.other
    #  QGraphicsProxyWidget *QGraphicsScene::addWidget(QWidget *widget,
    #      Qt::WindowFlags wFlags)
    widget = QWidget()
    self.assertIs(
        type(one.addWidget(widget, Qt.WindowFlags.Window)),
        QGraphicsProxyWidget)
    self.assertAnswer(one.width(), 648.0)
    widget2 = QWidget()
    self.assertIs(
        type(
            other.addWidget(
                widget2, Qt.WindowFlags.WindowFullscreenButtonHint)),
        QGraphicsProxyWidget)
    self.assertAnswer(other.sceneRect(), QRectF(0.0, 0.0, 640.0, 480.0))
    self.assertAnswer(other.width(), 640.0)
    self.assertAnswer(other.height(), 480.0)
    self.assertAnswer(
        other.itemsBoundingRect(), QRectF(0.0, 0.0, 640.0, 480.0))
    widget3 = QWidget()
    self.assertIs(type(one.addWidget(widget3)), QGraphicsProxyWidget)

  def test_remove_item(self) -> None:
    """What 'removeItem' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::removeItem(QGraphicsItem *item)
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.removeItem(item)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.removeItem(item2)

  def test_clear_focus(self) -> None:
    """What 'clearFocus' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::clearFocus()
    one.clearFocus()
    other.clearFocus()

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::update(qreal x, qreal y, qreal w, qreal h)
    one.update(1.5, 0.25, 3.0, -2.5)
    other.update(0.25, 3.0, -2.5, 1.5)
    #  void QGraphicsScene::update(const QRectF &rect)
    one.update(QRectF(1.5, 2.0, 40.0, 30.5))
    other.update(QRectF(-5.25, 10.0, 25.0, 15.0))
    one.update()

  def test_invalidate(self) -> None:
    """What 'invalidate' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::invalidate(qreal x, qreal y, qreal w, qreal h,
    #      SceneLayers layers)
    one.invalidate(
        1.5, 0.25, 3.0, -2.5, QGraphicsScene.SceneLayers.ItemLayer)
    other.invalidate(
        0.25, 3.0, -2.5, 1.5, QGraphicsScene.SceneLayers.AllLayers)
    one.invalidate(1.5, 0.25, 3.0, -2.5)
    #  void QGraphicsScene::invalidate(const QRectF &rect, SceneLayers
    #      layers)
    one.invalidate(
        QRectF(1.5, 2.0, 40.0, 30.5), QGraphicsScene.SceneLayers.ItemLayer)
    other.invalidate(
        QRectF(-5.25, 10.0, 25.0, 15.0),
        QGraphicsScene.SceneLayers.AllLayers)
    one.invalidate()
    one.invalidate(QRectF(1.5, 2.0, 40.0, 30.5))

  def test_send_event(self) -> None:
    """What 'sendEvent' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsScene::sendEvent(QGraphicsItem *item, QEvent *event)
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.sendEvent(item, event), False)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.sendEvent(item2, event), False)
    item3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.sendEvent(item3, event), False)
    item4 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.sendEvent(item4, event), False)

  def test_advance(self) -> None:
    """What 'advance' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::advance()
    one.advance()
    other.advance()

  def test_clear_selection(self) -> None:
    """What 'clearSelection' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::clearSelection()
    one.clearSelection()
    other.clearSelection()

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::clear()
    one.clear()
    other.clear()

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsScene::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_event_filter(self) -> None:
    """What 'eventFilter' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsScene::eventFilter(QObject *watched, QEvent *event)
    watched = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(watched, event), False)
    watched2 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(watched2, event), False)
    watched3 = QObject()
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.eventFilter(watched3, event), False)
    watched4 = QObject()
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.eventFilter(watched4, event), False)

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::contextMenuEvent(QGraphicsSceneContextMenuEvent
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
    #  void QGraphicsScene::dragEnterEvent(QGraphicsSceneDragDropEvent
    #      *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dragEnterEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dragEnterEvent(event)

  def test_drag_move_event(self) -> None:
    """What 'dragMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::dragMoveEvent(QGraphicsSceneDragDropEvent *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dragMoveEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dragMoveEvent(event)

  def test_drag_leave_event(self) -> None:
    """What 'dragLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::dragLeaveEvent(QGraphicsSceneDragDropEvent
    #      *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dragLeaveEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dragLeaveEvent(event)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::dropEvent(QGraphicsSceneDragDropEvent *event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    one.dropEvent(event)
    event = QGraphicsSceneDragDropEvent(QEvent.Type.GraphicsSceneDragEnter)
    other.dropEvent(event)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::focusInEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(event)
    self.assertAnswer(one.hasFocus(), True)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(event)
    self.assertAnswer(other.hasFocus(), True)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::focusOutEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(event)

  def test_help_event(self) -> None:
    """What 'helpEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::helpEvent(QGraphicsSceneHelpEvent *event)
    event = QGraphicsSceneHelpEvent(QEvent.Type.GraphicsSceneHelp)
    one.helpEvent(event)
    event = QGraphicsSceneHelpEvent(QEvent.Type.GraphicsSceneHelp)
    other.helpEvent(event)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::keyPressEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(event)

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::keyReleaseEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(event)

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::mousePressEvent(QGraphicsSceneMouseEvent *event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    one.mousePressEvent(event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMouseRelease)
    other.mousePressEvent(event)

  def test_mouse_move_event(self) -> None:
    """What 'mouseMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::mouseMoveEvent(QGraphicsSceneMouseEvent *event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    one.mouseMoveEvent(event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMouseRelease)
    other.mouseMoveEvent(event)

  def test_mouse_release_event(self) -> None:
    """What 'mouseReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::mouseReleaseEvent(QGraphicsSceneMouseEvent
    #      *event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    one.mouseReleaseEvent(event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMouseRelease)
    other.mouseReleaseEvent(event)

  def test_mouse_double_click_event(self) -> None:
    """What 'mouseDoubleClickEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::mouseDoubleClickEvent(QGraphicsSceneMouseEvent
    #      *event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMousePress)
    one.mouseDoubleClickEvent(event)
    event = QGraphicsSceneMouseEvent(QEvent.Type.GraphicsSceneMouseRelease)
    other.mouseDoubleClickEvent(event)

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::wheelEvent(QGraphicsSceneWheelEvent *event)
    event = QGraphicsSceneWheelEvent(QEvent.Type.GraphicsSceneWheel)
    one.wheelEvent(event)
    event = QGraphicsSceneWheelEvent(QEvent.Type.GraphicsSceneWheel)
    other.wheelEvent(event)

  def test_input_method_event(self) -> None:
    """What 'inputMethodEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::inputMethodEvent(QInputMethodEvent *event)
    event = QInputMethodEvent()
    one.inputMethodEvent(event)
    event = QInputMethodEvent()
    other.inputMethodEvent(event)

  def test_draw_background(self) -> None:
    """What 'drawBackground' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::drawBackground(QPainter *painter, const QRectF
    #      &rect)
    painter = QPainter(QPixmap(40, 30))
    one.drawBackground(painter, QRectF(1.5, 2.0, 40.0, 30.5))
    painter2 = QPainter(QPixmap(40, 30))
    other.drawBackground(painter2, QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_draw_foreground(self) -> None:
    """What 'drawForeground' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::drawForeground(QPainter *painter, const QRectF
    #      &rect)
    painter = QPainter(QPixmap(40, 30))
    one.drawForeground(painter, QRectF(1.5, 2.0, 40.0, 30.5))
    painter2 = QPainter(QPixmap(40, 30))
    other.drawForeground(painter2, QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_focus_next_prev_child(self) -> None:
    """What 'focusNextPrevChild' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsScene::focusNextPrevChild(bool next)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)

  def test_changed(self) -> None:
    """What 'changed' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::changed(const QList<QRectF> &region)
    self.assertEmits(
        one.changed,
        (
            QList[QRectF](
                [
                    QRectF(1.5, 2.0, 40.0, 30.5),
                    QRectF(-5.25, 10.0, 25.0, 15.0),
                    QRectF(20.0, 8.5, 12.25, 60.0)]),),
        (
            QList[QRectF](
                [
                    QRectF(1.5, 2.0, 40.0, 30.5),
                    QRectF(-5.25, 10.0, 25.0, 15.0),
                    QRectF(20.0, 8.5, 12.25, 60.0)]),))
    self.assertEmits(
        other.changed,
        (
            QList[QRectF](
                [
                    QRectF(-5.25, 10.0, 25.0, 15.0),
                    QRectF(20.0, 8.5, 12.25, 60.0),
                    QRectF(1.5, 2.0, 40.0, 30.5)]),),
        (
            QList[QRectF](
                [
                    QRectF(-5.25, 10.0, 25.0, 15.0),
                    QRectF(20.0, 8.5, 12.25, 60.0),
                    QRectF(1.5, 2.0, 40.0, 30.5)]),))

  def test_scene_rect_changed(self) -> None:
    """What 'sceneRectChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::sceneRectChanged(const QRectF &rect)
    self.assertEmits(
        one.sceneRectChanged,
        (QRectF(1.5, 2.0, 40.0, 30.5),),
        (QRectF(1.5, 2.0, 40.0, 30.5),))
    self.assertEmits(
        other.sceneRectChanged,
        (QRectF(-5.25, 10.0, 25.0, 15.0),),
        (QRectF(-5.25, 10.0, 25.0, 15.0),))

  def test_selection_changed(self) -> None:
    """What 'selectionChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::selectionChanged()
    self.assertEmits(one.selectionChanged, (), ())
    self.assertEmits(other.selectionChanged, (), ())

  def test_focus_item_changed(self) -> None:
    """What 'focusItemChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsScene::focusItemChanged(QGraphicsItem *newFocus,
    #      QGraphicsItem *oldFocus, Qt::FocusReason reason)
    newFocus = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    oldFocus = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    self.assertEmits(
        one.focusItemChanged,
        (newFocus, oldFocus, Qt.FocusReason.TabFocusReason),
        (newFocus, oldFocus, Qt.FocusReason.TabFocusReason))
    newFocus2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    oldFocus2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    self.assertEmits(
        other.focusItemChanged,
        (newFocus2, oldFocus2, Qt.FocusReason.NoFocusReason),
        (newFocus2, oldFocus2, Qt.FocusReason.NoFocusReason))

class TestQGraphicsSceneOfQt(TestQGraphicsScene):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
