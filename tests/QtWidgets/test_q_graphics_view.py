"""
TestQGraphicsView asks each function of QGraphicsView what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QList, QMimeData, QPoint, QPointF
from cutienator.QtCore import QRect, QRectF, QSize, QVariant, Qt
from cutienator.QtGui import QBrush, QColor, QContextMenuEvent
from cutienator.QtGui import QDragEnterEvent, QDragLeaveEvent, QDragMoveEvent
from cutienator.QtGui import QDropEvent, QFocusEvent, QInputMethodEvent
from cutienator.QtGui import QKeyEvent, QMouseEvent, QPaintEvent, QPainter
from cutienator.QtGui import QPainterPath, QPixmap, QPolygon, QPolygonF
from cutienator.QtGui import QResizeEvent, QShowEvent, QTransform
from cutienator.QtGui import QWheelEvent
from cutienator.QtWidgets import QApplication, QGraphicsRectItem
from cutienator.QtWidgets import QGraphicsScene, QGraphicsView, QWidget

from tests.charon_test import CharonTest


class TestQGraphicsView(CharonTest):
  """The functions of QGraphicsView."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsView()
    self.other = QGraphicsView()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsView::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphicsView.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsView.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsView.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsView.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsView::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_size_hint(self) -> None:
    """What 'sizeHint' answers."""
    one, other = self.one, self.other
    #  QSize QGraphicsView::sizeHint() const
    self.assertAnswer(one.sizeHint(), QSize(256, 192))
    self.assertAnswer(other.sizeHint(), QSize(256, 192))

  def test_render_hints(self) -> None:
    """What 'renderHints' answers."""
    one, other = self.one, self.other
    #  QPainter::RenderHints QGraphicsView::renderHints() const
    self.assertAnswer(
        one.renderHints(), QPainter.RenderHints.TextAntialiasing)
    self.assertAnswer(
        other.renderHints(), QPainter.RenderHints.TextAntialiasing)

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QGraphicsView::alignment() const
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignCenter)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignCenter)

  def test_transformation_anchor(self) -> None:
    """What 'transformationAnchor' answers."""
    one, other = self.one, self.other
    #  ViewportAnchor QGraphicsView::transformationAnchor() const
    self.assertAnswer(
        one.transformationAnchor(),
        QGraphicsView.ViewportAnchor.AnchorViewCenter)
    self.assertAnswer(
        other.transformationAnchor(),
        QGraphicsView.ViewportAnchor.AnchorViewCenter)

  def test_resize_anchor(self) -> None:
    """What 'resizeAnchor' answers."""
    one, other = self.one, self.other
    #  ViewportAnchor QGraphicsView::resizeAnchor() const
    self.assertAnswer(
        one.resizeAnchor(), QGraphicsView.ViewportAnchor.NoAnchor)
    self.assertAnswer(
        other.resizeAnchor(), QGraphicsView.ViewportAnchor.NoAnchor)

  def test_viewport_update_mode(self) -> None:
    """What 'viewportUpdateMode' answers."""
    one, other = self.one, self.other
    #  ViewportUpdateMode QGraphicsView::viewportUpdateMode() const
    self.assertAnswer(
        one.viewportUpdateMode(),
        QGraphicsView.ViewportUpdateMode.MinimalViewportUpdate)
    self.assertAnswer(
        other.viewportUpdateMode(),
        QGraphicsView.ViewportUpdateMode.MinimalViewportUpdate)

  def test_optimization_flags(self) -> None:
    """What 'optimizationFlags' answers."""
    one, other = self.one, self.other
    #  OptimizationFlags QGraphicsView::optimizationFlags() const
    self.assertAnswer(
        one.optimizationFlags(), QGraphicsView.OptimizationFlags(0))
    self.assertAnswer(
        other.optimizationFlags(), QGraphicsView.OptimizationFlags(0))

  def test_drag_mode(self) -> None:
    """What 'dragMode' answers."""
    one, other = self.one, self.other
    #  DragMode QGraphicsView::dragMode() const
    self.assertAnswer(one.dragMode(), QGraphicsView.DragMode.NoDrag)
    self.assertAnswer(other.dragMode(), QGraphicsView.DragMode.NoDrag)

  def test_rubber_band_selection_mode(self) -> None:
    """What 'rubberBandSelectionMode' answers."""
    one, other = self.one, self.other
    #  Qt::ItemSelectionMode QGraphicsView::rubberBandSelectionMode() const
    self.assertAnswer(
        one.rubberBandSelectionMode(),
        Qt.ItemSelectionMode.IntersectsItemShape)
    self.assertAnswer(
        other.rubberBandSelectionMode(),
        Qt.ItemSelectionMode.IntersectsItemShape)

  def test_rubber_band_rect(self) -> None:
    """What 'rubberBandRect' answers."""
    one, other = self.one, self.other
    #  QRect QGraphicsView::rubberBandRect() const
    self.assertAnswer(one.rubberBandRect(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.rubberBandRect(), QRect(0, 0, 0, 0))

  def test_cache_mode(self) -> None:
    """What 'cacheMode' answers."""
    one, other = self.one, self.other
    #  CacheMode QGraphicsView::cacheMode() const
    self.assertAnswer(one.cacheMode(), QGraphicsView.CacheMode.CacheNone)
    self.assertAnswer(other.cacheMode(), QGraphicsView.CacheMode.CacheNone)

  def test_is_interactive(self) -> None:
    """What 'isInteractive' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsView::isInteractive() const
    self.assertAnswer(one.isInteractive(), True)
    self.assertAnswer(other.isInteractive(), True)

  def test_scene(self) -> None:
    """What 'scene' answers."""
    one, other = self.one, self.other
    #  QGraphicsScene *QGraphicsView::scene() const
    self.assertIsNone(one.scene())
    self.assertIsNone(other.scene())

  def test_scene_rect(self) -> None:
    """What 'sceneRect' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsView::sceneRect() const
    self.assertAnswer(one.sceneRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.sceneRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_transform(self) -> None:
    """What 'transform' answers."""
    one, other = self.one, self.other
    #  QTransform QGraphicsView::transform() const
    self.assertAnswer(
        one.transform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        other.transform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))

  def test_viewport_transform(self) -> None:
    """What 'viewportTransform' answers."""
    one, other = self.one, self.other
    #  QTransform QGraphicsView::viewportTransform() const
    self.assertAnswer(
        one.viewportTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        other.viewportTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))

  def test_is_transformed(self) -> None:
    """What 'isTransformed' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsView::isTransformed() const
    self.assertAnswer(one.isTransformed(), False)
    self.assertAnswer(other.isTransformed(), False)

  def test_items(self) -> None:
    """What 'items' answers."""
    one, other = self.one, self.other
    #  QList<QGraphicsItem *> QGraphicsView::items() const
    self.assertEqual(len(one.items()), 0)
    self.assertEqual(len(other.items()), 0)
    #  QList<QGraphicsItem *> QGraphicsView::items(const QPoint &pos) const
    self.assertEqual(len(one.items(QPoint(3, -4))), 0)
    self.assertEqual(len(other.items(QPoint(-7, 5))), 0)
    #  QList<QGraphicsItem *> QGraphicsView::items(int x, int y) const
    self.assertEqual(len(one.items(2, 3)), 0)
    self.assertEqual(len(other.items(3, 5)), 0)
    #  QList<QGraphicsItem *> QGraphicsView::items(const QRect &rect,
    #      Qt::ItemSelectionMode mode) const
    self.assertEqual(
        len(
            one.items(
                QRect(2, 3, 40, 30),
                Qt.ItemSelectionMode.IntersectsItemShape)),
        0)
    self.assertEqual(
        len(
            other.items(
                QRect(-5, 10, 25, 15),
                Qt.ItemSelectionMode.IntersectsItemBoundingRect)),
        0)
    self.assertEqual(len(one.items(QRect(2, 3, 40, 30))), 0)
    #  QList<QGraphicsItem *> QGraphicsView::items(int x, int y, int w, int
    #      h, Qt::ItemSelectionMode mode) const
    self.assertEqual(
        len(one.items(2, 3, 5, 7, Qt.ItemSelectionMode.IntersectsItemShape)),
        0)
    self.assertEqual(
        len(
            other.items(
                3,
                5,
                7,
                2,
                Qt.ItemSelectionMode.IntersectsItemBoundingRect)),
        0)
    self.assertEqual(len(one.items(2, 3, 5, 7)), 0)
    #  QList<QGraphicsItem *> QGraphicsView::items(const QPolygon &polygon,
    #      Qt::ItemSelectionMode mode) const
    self.assertEqual(
        len(
            one.items(
                QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)]),
                Qt.ItemSelectionMode.IntersectsItemShape)),
        0)
    self.assertEqual(
        len(
            other.items(
                QPolygon(
                    [
                        QPoint(0, 0),
                        QPoint(9, 1),
                        QPoint(8, 7),
                        QPoint(-1, 5)]),
                Qt.ItemSelectionMode.IntersectsItemBoundingRect)),
        0)
    self.assertEqual(
        len(
            one.items(
                QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)]))),
        0)
    #  QList<QGraphicsItem *> QGraphicsView::items(const QPainterPath &path,
    #      Qt::ItemSelectionMode mode) const
    self.assertEqual(
        len(
            one.items(
                QPainterPath(QPointF(1.5, -2.0)),
                Qt.ItemSelectionMode.IntersectsItemShape)),
        0)
    self.assertEqual(
        len(
            other.items(
                QPainterPath(QPointF(4.0, 0.5)),
                Qt.ItemSelectionMode.IntersectsItemBoundingRect)),
        0)
    self.assertEqual(len(one.items(QPainterPath(QPointF(1.5, -2.0)))), 0)

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QGraphicsItem *QGraphicsView::itemAt(const QPoint &pos) const
    self.assertIsNone(one.itemAt(QPoint(3, -4)))
    self.assertIsNone(other.itemAt(QPoint(-7, 5)))
    #  QGraphicsItem *QGraphicsView::itemAt(int x, int y) const
    self.assertIsNone(one.itemAt(2, 3))
    self.assertIsNone(other.itemAt(3, 5))

  def test_map_to_scene(self) -> None:
    """What 'mapToScene' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsView::mapToScene(const QPoint &point) const
    self.assertAnswer(one.mapToScene(QPoint(3, -4)), QPointF(3.0, -4.0))
    self.assertAnswer(other.mapToScene(QPoint(-7, 5)), QPointF(-7.0, 5.0))
    #  QPolygonF QGraphicsView::mapToScene(const QRect &rect) const
    self.assertAnswer(
        one.mapToScene(QRect(2, 3, 40, 30)),
        QPolygonF(
            [
                QPointF(2.0, 3.0),
                QPointF(42.0, 3.0),
                QPointF(42.0, 33.0),
                QPointF(2.0, 33.0)]))
    self.assertAnswer(
        other.mapToScene(QRect(-5, 10, 25, 15)),
        QPolygonF(
            [
                QPointF(-5.0, 10.0),
                QPointF(20.0, 10.0),
                QPointF(20.0, 25.0),
                QPointF(-5.0, 25.0)]))
    #  QPolygonF QGraphicsView::mapToScene(const QPolygon &polygon) const
    self.assertAnswer(
        one.mapToScene(
            QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)])),
        QPolygonF(
            [QPointF(1.0, 2.0), QPointF(30.0, 4.0), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        other.mapToScene(
            QPolygon(
                [QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(-1, 5)])),
        QPolygonF(
            [
                QPointF(0.0, 0.0),
                QPointF(9.0, 1.0),
                QPointF(8.0, 7.0),
                QPointF(-1.0, 5.0)]))
    #  QPainterPath QGraphicsView::mapToScene(const QPainterPath &path) const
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
    #  QPointF QGraphicsView::mapToScene(int x, int y) const
    self.assertAnswer(one.mapToScene(2, 3), QPointF(2.0, 3.0))
    self.assertAnswer(other.mapToScene(3, 5), QPointF(3.0, 5.0))
    #  QPolygonF QGraphicsView::mapToScene(int x, int y, int w, int h) const
    self.assertAnswer(
        one.mapToScene(2, 3, 5, 7),
        QPolygonF(
            [
                QPointF(2.0, 3.0),
                QPointF(7.0, 3.0),
                QPointF(7.0, 10.0),
                QPointF(2.0, 10.0)]))
    self.assertAnswer(
        other.mapToScene(3, 5, 7, 2),
        QPolygonF(
            [
                QPointF(3.0, 5.0),
                QPointF(10.0, 5.0),
                QPointF(10.0, 7.0),
                QPointF(3.0, 7.0)]))

  def test_map_from_scene(self) -> None:
    """What 'mapFromScene' answers."""
    one, other = self.one, self.other
    #  QPoint QGraphicsView::mapFromScene(const QPointF &point) const
    self.assertAnswer(one.mapFromScene(QPointF(1.5, -2.0)), QPoint(2, -2))
    self.assertAnswer(
        other.mapFromScene(QPointF(-0.75, 3.25)), QPoint(-1, 3))
    #  QPolygon QGraphicsView::mapFromScene(const QRectF &rect) const
    self.assertAnswer(
        one.mapFromScene(QRectF(1.5, 2.0, 40.0, 30.5)),
        QPolygon(
            [QPoint(2, 2), QPoint(42, 2), QPoint(42, 33), QPoint(2, 33)]))
    self.assertAnswer(
        other.mapFromScene(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QPolygon(
            [
                QPoint(-5, 10),
                QPoint(20, 10),
                QPoint(20, 25),
                QPoint(-5, 25)]))
    #  QPolygon QGraphicsView::mapFromScene(const QPolygonF &polygon) const
    self.assertAnswer(
        one.mapFromScene(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)])),
        QPolygon([QPoint(2, 2), QPoint(30, 5), QPoint(15, 26)]))
    self.assertAnswer(
        other.mapFromScene(
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)])),
        QPolygon([QPoint(0, 0), QPoint(9, 1), QPoint(9, 7)]))
    #  QPainterPath QGraphicsView::mapFromScene(const QPainterPath &path)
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
    #  QPoint QGraphicsView::mapFromScene(qreal x, qreal y) const
    self.assertAnswer(one.mapFromScene(1.5, 0.25), QPoint(2, 0))
    self.assertAnswer(other.mapFromScene(0.25, 3.0), QPoint(0, 3))
    #  QPolygon QGraphicsView::mapFromScene(qreal x, qreal y, qreal w, qreal
    #      h) const
    self.assertAnswer(
        one.mapFromScene(1.5, 0.25, 3.0, -2.5),
        QPolygon([QPoint(2, 0), QPoint(5, 0), QPoint(5, -2), QPoint(2, -2)]))
    self.assertAnswer(
        other.mapFromScene(0.25, 3.0, -2.5, 1.5),
        QPolygon([QPoint(0, 3), QPoint(-2, 3), QPoint(-2, 5), QPoint(0, 5)]))

  def test_input_method_query(self) -> None:
    """What 'inputMethodQuery' answers."""
    one, other = self.one, self.other
    #  QVariant QGraphicsView::inputMethodQuery(Qt::InputMethodQuery query)
    #      const
    self.assertAnswer(
        one.inputMethodQuery(Qt.InputMethodQuery.ImEnabled), QVariant())
    self.assertAnswer(
        other.inputMethodQuery(Qt.InputMethodQuery.ImQueryAll), QVariant())

  def test_background_brush(self) -> None:
    """What 'backgroundBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QGraphicsView::backgroundBrush() const
    self.assertAnswer(
        one.backgroundBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.backgroundBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_foreground_brush(self) -> None:
    """What 'foregroundBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QGraphicsView::foregroundBrush() const
    self.assertAnswer(
        one.foregroundBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.foregroundBrush(),
        QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_set_render_hint(self) -> None:
    """What 'setRenderHint' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setRenderHint(QPainter::RenderHint hint, bool
    #      enabled)
    one.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    other.setRenderHint(QPainter.RenderHint.NonCosmeticBrushPatterns, False)
    one.setRenderHint(QPainter.RenderHint.Antialiasing)

  def test_set_render_hints(self) -> None:
    """What 'setRenderHints' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setRenderHints(QPainter::RenderHints hints)
    one.setRenderHints(QPainter.RenderHints.Antialiasing)
    other.setRenderHints(QPainter.RenderHints.NonCosmeticBrushPatterns)

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setAlignment(Qt::Alignment alignment)
    one.setAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    self.assertAnswer(one.isTransformed(), True)
    other.setAlignment(Qt.Alignment.AlignCenter)

  def test_set_transformation_anchor(self) -> None:
    """What 'setTransformationAnchor' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setTransformationAnchor(ViewportAnchor anchor)
    one.setTransformationAnchor(
        QGraphicsView.ViewportAnchor.AnchorViewCenter)
    other.setTransformationAnchor(
        QGraphicsView.ViewportAnchor.AnchorUnderMouse)
    self.assertAnswer(
        other.transformationAnchor(),
        QGraphicsView.ViewportAnchor.AnchorUnderMouse)

  def test_set_resize_anchor(self) -> None:
    """What 'setResizeAnchor' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setResizeAnchor(ViewportAnchor anchor)
    one.setResizeAnchor(QGraphicsView.ViewportAnchor.AnchorViewCenter)
    self.assertAnswer(
        one.resizeAnchor(), QGraphicsView.ViewportAnchor.AnchorViewCenter)
    other.setResizeAnchor(QGraphicsView.ViewportAnchor.AnchorUnderMouse)
    self.assertAnswer(
        other.resizeAnchor(), QGraphicsView.ViewportAnchor.AnchorUnderMouse)

  def test_set_viewport_update_mode(self) -> None:
    """What 'setViewportUpdateMode' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setViewportUpdateMode(ViewportUpdateMode mode)
    one.setViewportUpdateMode(
        QGraphicsView.ViewportUpdateMode.MinimalViewportUpdate)
    other.setViewportUpdateMode(
        QGraphicsView.ViewportUpdateMode.BoundingRectViewportUpdate)
    self.assertAnswer(
        other.viewportUpdateMode(),
        QGraphicsView.ViewportUpdateMode.BoundingRectViewportUpdate)

  def test_set_optimization_flag(self) -> None:
    """What 'setOptimizationFlag' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setOptimizationFlag(OptimizationFlag flag, bool
    #      enabled)
    one.setOptimizationFlag(
        QGraphicsView.OptimizationFlag.DontSavePainterState, True)
    self.assertAnswer(
        one.optimizationFlags(),
        QGraphicsView.OptimizationFlags.DontSavePainterState)
    other.setOptimizationFlag(
        QGraphicsView.OptimizationFlag.IndirectPainting, False)
    one.setOptimizationFlag(
        QGraphicsView.OptimizationFlag.DontSavePainterState)

  def test_set_optimization_flags(self) -> None:
    """What 'setOptimizationFlags' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setOptimizationFlags(OptimizationFlags flags)
    one.setOptimizationFlags(
        QGraphicsView.OptimizationFlags.DontSavePainterState)
    self.assertAnswer(
        one.optimizationFlags(),
        QGraphicsView.OptimizationFlags.DontSavePainterState)
    other.setOptimizationFlags(
        QGraphicsView.OptimizationFlags.IndirectPainting)
    self.assertAnswer(
        other.optimizationFlags(),
        QGraphicsView.OptimizationFlags.IndirectPainting)

  def test_set_drag_mode(self) -> None:
    """What 'setDragMode' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setDragMode(DragMode mode)
    one.setDragMode(QGraphicsView.DragMode.ScrollHandDrag)
    self.assertAnswer(one.dragMode(), QGraphicsView.DragMode.ScrollHandDrag)
    other.setDragMode(QGraphicsView.DragMode.RubberBandDrag)
    self.assertAnswer(
        other.dragMode(), QGraphicsView.DragMode.RubberBandDrag)

  def test_set_rubber_band_selection_mode(self) -> None:
    """What 'setRubberBandSelectionMode' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setRubberBandSelectionMode(Qt::ItemSelectionMode
    #      mode)
    one.setRubberBandSelectionMode(Qt.ItemSelectionMode.IntersectsItemShape)
    other.setRubberBandSelectionMode(
        Qt.ItemSelectionMode.IntersectsItemBoundingRect)
    self.assertAnswer(
        other.rubberBandSelectionMode(),
        Qt.ItemSelectionMode.IntersectsItemBoundingRect)

  def test_set_cache_mode(self) -> None:
    """What 'setCacheMode' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setCacheMode(CacheMode mode)
    one.setCacheMode(QGraphicsView.CacheMode.CacheBackground)
    self.assertAnswer(
        one.cacheMode(), QGraphicsView.CacheMode.CacheBackground)
    other.setCacheMode(QGraphicsView.CacheMode.CacheBackground)
    self.assertAnswer(
        other.cacheMode(), QGraphicsView.CacheMode.CacheBackground)

  def test_set_interactive(self) -> None:
    """What 'setInteractive' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setInteractive(bool allowed)
    one.setInteractive(True)
    other.setInteractive(False)
    self.assertAnswer(other.isInteractive(), False)

  def test_set_scene(self) -> None:
    """What 'setScene' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setScene(QGraphicsScene *scene)
    scene = QGraphicsScene()
    one.setScene(scene)
    self.assertAnswer(one.isTransformed(), True)
    scene2 = QGraphicsScene()
    other.setScene(scene2)
    self.assertAnswer(other.isTransformed(), True)

  def test_set_scene_rect(self) -> None:
    """What 'setSceneRect' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setSceneRect(const QRectF &rect)
    one.setSceneRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.sceneRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.isTransformed(), True)
    other.setSceneRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.sceneRect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.isTransformed(), True)
    #  void QGraphicsView::setSceneRect(qreal x, qreal y, qreal w, qreal h)
    one.setSceneRect(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.sceneRect(), QRectF(1.5, 0.25, 3.0, -2.5))
    other.setSceneRect(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.sceneRect(), QRectF(0.25, 3.0, -2.5, 1.5))

  def test_set_transform(self) -> None:
    """What 'setTransform' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setTransform(const QTransform &matrix, bool
    #      combine)
    one.setTransform(
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0), True)
    self.assertAnswer(
        one.transform(),
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    self.assertAnswer(
        one.viewportTransform(),
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))
    self.assertAnswer(one.isTransformed(), True)
    other.setTransform(
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0), False)
    self.assertAnswer(
        other.transform(),
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    self.assertAnswer(
        other.viewportTransform(),
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0))
    self.assertAnswer(other.isTransformed(), True)
    one.setTransform(
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))

  def test_set_background_brush(self) -> None:
    """What 'setBackgroundBrush' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setBackgroundBrush(const QBrush &brush)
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
    #  void QGraphicsView::setForegroundBrush(const QBrush &brush)
    one.setForegroundBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.foregroundBrush(),
        QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setForegroundBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.foregroundBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_made(self) -> None:
    """What a new QGraphicsView answers."""
    #  QGraphicsView::QGraphicsView(QWidget *parent)
    parent = QWidget()
    made = QGraphicsView(parent)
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
    made = QGraphicsView(parent2)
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
    made = QGraphicsView()
    #  QGraphicsView::QGraphicsView(QGraphicsScene *scene, QWidget *parent)
    scene3 = QGraphicsScene()
    parent3 = QWidget()
    made = QGraphicsView(scene3, parent3)
    self.assertAnswer(made.isTransformed(), True)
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
    scene4 = QGraphicsScene()
    parent4 = QWidget()
    made = QGraphicsView(scene4, parent4)
    self.assertAnswer(made.isTransformed(), True)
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
    scene5 = QGraphicsScene()
    made = QGraphicsView(scene5)
    self.assertAnswer(made.isTransformed(), True)

  def test_reset_cached_content(self) -> None:
    """What 'resetCachedContent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::resetCachedContent()
    one.resetCachedContent()
    other.resetCachedContent()

  def test_reset_transform(self) -> None:
    """What 'resetTransform' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::resetTransform()
    one.resetTransform()
    other.resetTransform()

  def test_rotate(self) -> None:
    """What 'rotate' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::rotate(qreal angle)
    one.rotate(1.5)
    self.assertAnswer(
        one.transform(),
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
    self.assertAnswer(
        one.viewportTransform(),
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
    self.assertAnswer(one.isTransformed(), True)
    other.rotate(0.25)
    self.assertAnswer(
        other.transform(),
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
    self.assertAnswer(
        other.viewportTransform(),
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
    self.assertAnswer(other.isTransformed(), True)

  def test_scale(self) -> None:
    """What 'scale' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::scale(qreal sx, qreal sy)
    one.scale(1.5, 0.25)
    self.assertAnswer(
        one.transform(),
        QTransform(1.5, 0.0, 0.0, 0.0, 0.25, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        one.viewportTransform(),
        QTransform(1.5, 0.0, 0.0, 0.0, 0.25, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(one.isTransformed(), True)
    other.scale(0.25, 3.0)
    self.assertAnswer(
        other.transform(),
        QTransform(0.25, 0.0, 0.0, 0.0, 3.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        other.viewportTransform(),
        QTransform(0.25, 0.0, 0.0, 0.0, 3.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(other.isTransformed(), True)

  def test_shear(self) -> None:
    """What 'shear' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::shear(qreal sh, qreal sv)
    one.shear(1.5, 0.25)
    self.assertAnswer(
        one.transform(),
        QTransform(1.0, 0.25, 0.0, 1.5, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        one.viewportTransform(),
        QTransform(1.0, 0.25, 0.0, 1.5, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(one.isTransformed(), True)
    other.shear(0.25, 3.0)
    self.assertAnswer(
        other.transform(),
        QTransform(1.0, 3.0, 0.0, 0.25, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        other.viewportTransform(),
        QTransform(1.0, 3.0, 0.0, 0.25, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(other.isTransformed(), True)

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::translate(qreal dx, qreal dy)
    one.translate(1.5, 0.25)
    self.assertAnswer(
        one.transform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 1.5, 0.25, 1.0))
    self.assertAnswer(
        one.viewportTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 1.5, 0.25, 1.0))
    self.assertAnswer(one.isTransformed(), True)
    other.translate(0.25, 3.0)
    self.assertAnswer(
        other.transform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.25, 3.0, 1.0))
    self.assertAnswer(
        other.viewportTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.25, 3.0, 1.0))
    self.assertAnswer(other.isTransformed(), True)

  def test_center_on(self) -> None:
    """What 'centerOn' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::centerOn(const QPointF &pos)
    one.centerOn(QPointF(1.5, -2.0))
    other.centerOn(QPointF(-0.75, 3.25))
    #  void QGraphicsView::centerOn(qreal x, qreal y)
    one.centerOn(1.5, 0.25)
    other.centerOn(0.25, 3.0)
    #  void QGraphicsView::centerOn(const QGraphicsItem *item)
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.centerOn(item)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.centerOn(item2)

  def test_ensure_visible(self) -> None:
    """What 'ensureVisible' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::ensureVisible(const QRectF &rect, int xmargin, int
    #      ymargin)
    one.ensureVisible(QRectF(1.5, 2.0, 40.0, 30.5), 2, 3)
    other.ensureVisible(QRectF(-5.25, 10.0, 25.0, 15.0), 3, 5)
    one.ensureVisible(QRectF(1.5, 2.0, 40.0, 30.5))
    one.ensureVisible(QRectF(1.5, 2.0, 40.0, 30.5), 2)
    #  void QGraphicsView::ensureVisible(qreal x, qreal y, qreal w, qreal h,
    #      int xmargin, int ymargin)
    one.ensureVisible(1.5, 0.25, 3.0, -2.5, 2, 3)
    other.ensureVisible(0.25, 3.0, -2.5, 1.5, 3, 5)
    one.ensureVisible(1.5, 0.25, 3.0, -2.5)
    one.ensureVisible(1.5, 0.25, 3.0, -2.5, 2)
    #  void QGraphicsView::ensureVisible(const QGraphicsItem *item, int
    #      xmargin, int ymargin)
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.ensureVisible(item, 2, 3)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.ensureVisible(item2, 3, 5)
    item3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.ensureVisible(item3)
    item4 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.ensureVisible(item4, 2)

  def test_fit_in_view(self) -> None:
    """What 'fitInView' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::fitInView(const QRectF &rect, Qt::AspectRatioMode
    #      aspectRadioMode)
    one.fitInView(
        QRectF(1.5, 2.0, 40.0, 30.5), Qt.AspectRatioMode.KeepAspectRatio)
    other.fitInView(
        QRectF(-5.25, 10.0, 25.0, 15.0),
        Qt.AspectRatioMode.KeepAspectRatioByExpanding)
    one.fitInView(QRectF(1.5, 2.0, 40.0, 30.5))
    #  void QGraphicsView::fitInView(qreal x, qreal y, qreal w, qreal h,
    #      Qt::AspectRatioMode aspectRadioMode)
    one.fitInView(1.5, 0.25, 3.0, -2.5, Qt.AspectRatioMode.KeepAspectRatio)
    other.fitInView(
        0.25, 3.0, -2.5, 1.5, Qt.AspectRatioMode.KeepAspectRatioByExpanding)
    one.fitInView(1.5, 0.25, 3.0, -2.5)
    #  void QGraphicsView::fitInView(const QGraphicsItem *item,
    #      Qt::AspectRatioMode aspectRadioMode)
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.fitInView(item, Qt.AspectRatioMode.KeepAspectRatio)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.fitInView(item2, Qt.AspectRatioMode.KeepAspectRatioByExpanding)
    item3 = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.fitInView(item3)

  def test_render(self) -> None:
    """What 'render' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::render(QPainter *painter, const QRectF &target,
    #      const QRect &source, Qt::AspectRatioMode aspectRatioMode)
    painter = QPainter(QPixmap(40, 30))
    one.render(
        painter,
        QRectF(1.5, 2.0, 40.0, 30.5),
        QRect(2, 3, 40, 30),
        Qt.AspectRatioMode.KeepAspectRatio)
    painter2 = QPainter(QPixmap(40, 30))
    other.render(
        painter2,
        QRectF(-5.25, 10.0, 25.0, 15.0),
        QRect(-5, 10, 25, 15),
        Qt.AspectRatioMode.KeepAspectRatioByExpanding)
    painter3 = QPainter(QPixmap(40, 30))
    one.render(painter3)
    painter4 = QPainter(QPixmap(40, 30))
    one.render(painter4, QRectF(1.5, 2.0, 40.0, 30.5))
    painter5 = QPainter(QPixmap(40, 30))
    one.render(painter5, QRectF(1.5, 2.0, 40.0, 30.5), QRect(2, 3, 40, 30))

  def test_update_scene(self) -> None:
    """What 'updateScene' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::updateScene(const QList<QRectF> &rects)
    one.updateScene(
        QList[QRectF](
            [
                QRectF(1.5, 2.0, 40.0, 30.5),
                QRectF(-5.25, 10.0, 25.0, 15.0),
                QRectF(20.0, 8.5, 12.25, 60.0)]))
    other.updateScene(
        QList[QRectF](
            [
                QRectF(-5.25, 10.0, 25.0, 15.0),
                QRectF(20.0, 8.5, 12.25, 60.0),
                QRectF(1.5, 2.0, 40.0, 30.5)]))

  def test_invalidate_scene(self) -> None:
    """What 'invalidateScene' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::invalidateScene(const QRectF &rect,
    #      QGraphicsScene::SceneLayers layers)
    one.invalidateScene(
        QRectF(1.5, 2.0, 40.0, 30.5), QGraphicsScene.SceneLayers.ItemLayer)
    other.invalidateScene(
        QRectF(-5.25, 10.0, 25.0, 15.0),
        QGraphicsScene.SceneLayers.AllLayers)
    one.invalidateScene()
    one.invalidateScene(QRectF(1.5, 2.0, 40.0, 30.5))

  def test_update_scene_rect(self) -> None:
    """What 'updateSceneRect' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::updateSceneRect(const QRectF &rect)
    one.updateSceneRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.isTransformed(), True)
    other.updateSceneRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.isTransformed(), True)

  def test_rubber_band_changed(self) -> None:
    """What 'rubberBandChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::rubberBandChanged(QRect viewportRect, QPointF
    #      fromScenePoint, QPointF toScenePoint)
    self.assertEmits(
        one.rubberBandChanged,
        (QRect(2, 3, 40, 30), QPointF(1.5, -2.0), QPointF(-0.75, 3.25)),
        (QRect(2, 3, 40, 30), QPointF(1.5, -2.0), QPointF(-0.75, 3.25)))
    self.assertEmits(
        other.rubberBandChanged,
        (QRect(-5, 10, 25, 15), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)),
        (QRect(-5, 10, 25, 15), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)))

  def test_setup_viewport(self) -> None:
    """What 'setupViewport' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::setupViewport(QWidget *widget)
    widget = QWidget()
    one.setupViewport(widget)
    widget2 = QWidget()
    other.setupViewport(widget2)

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsView::event(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(event), True)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(event), True)

  def test_viewport_event(self) -> None:
    """What 'viewportEvent' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsView::viewportEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.viewportEvent(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.viewportEvent(event), False)
    event = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.viewportEvent(event), False)
    event = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.viewportEvent(event), False)

  def test_context_menu_event(self) -> None:
    """What 'contextMenuEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::contextMenuEvent(QContextMenuEvent *event)
    event = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    one.contextMenuEvent(event)
    event = QContextMenuEvent(
        QContextMenuEvent.Reason.Keyboard, QPoint(4, 3), QPoint(14, 13))
    other.contextMenuEvent(event)

  def test_drag_enter_event(self) -> None:
    """What 'dragEnterEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::dragEnterEvent(QDragEnterEvent *event)
    event = QDragEnterEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dragEnterEvent(event)
    event = QDragEnterEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dragEnterEvent(event)

  def test_drag_leave_event(self) -> None:
    """What 'dragLeaveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::dragLeaveEvent(QDragLeaveEvent *event)
    event = QDragLeaveEvent()
    one.dragLeaveEvent(event)
    event = QDragLeaveEvent()
    other.dragLeaveEvent(event)

  def test_drag_move_event(self) -> None:
    """What 'dragMoveEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::dragMoveEvent(QDragMoveEvent *event)
    event = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dragMoveEvent(event)
    event = QDragMoveEvent(
        QPoint(3, 4),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dragMoveEvent(event)

  def test_drop_event(self) -> None:
    """What 'dropEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::dropEvent(QDropEvent *event)
    event = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    one.dropEvent(event)
    event = QDropEvent(
        QPointF(1.5, 2.0),
        Qt.DropAction.CopyAction,
        QMimeData(),
        Qt.MouseButton.LeftButton,
        Qt.KeyboardModifier.NoModifier)
    other.dropEvent(event)

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::focusInEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(event)

  def test_focus_next_prev_child(self) -> None:
    """What 'focusNextPrevChild' answers."""
    one, other = self.one, self.other
    #  bool QGraphicsView::focusNextPrevChild(bool next)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)
    self.assertAnswer(one.focusNextPrevChild(True), False)
    self.assertAnswer(other.focusNextPrevChild(False), False)

  def test_focus_out_event(self) -> None:
    """What 'focusOutEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::focusOutEvent(QFocusEvent *event)
    event = QFocusEvent(QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusOutEvent(event)
    event = QFocusEvent(QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusOutEvent(event)

  def test_key_press_event(self) -> None:
    """What 'keyPressEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::keyPressEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyPressEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyPressEvent(event)

  def test_key_release_event(self) -> None:
    """What 'keyReleaseEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::keyReleaseEvent(QKeyEvent *event)
    event = QKeyEvent(
        QEvent.Type.KeyPress, 32, Qt.KeyboardModifier.NoModifier, ' ')
    one.keyReleaseEvent(event)
    event = QKeyEvent(
        QEvent.Type.KeyRelease, 65, Qt.KeyboardModifier.ShiftModifier, 'A')
    other.keyReleaseEvent(event)

  def test_mouse_double_click_event(self) -> None:
    """What 'mouseDoubleClickEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::mouseDoubleClickEvent(QMouseEvent *event)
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

  def test_mouse_press_event(self) -> None:
    """What 'mousePressEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::mousePressEvent(QMouseEvent *event)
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
    #  void QGraphicsView::mouseMoveEvent(QMouseEvent *event)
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
    #  void QGraphicsView::mouseReleaseEvent(QMouseEvent *event)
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

  def test_wheel_event(self) -> None:
    """What 'wheelEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::wheelEvent(QWheelEvent *event)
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

  def test_paint_event(self) -> None:
    """What 'paintEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::paintEvent(QPaintEvent *event)
    event = QPaintEvent(QRect(1, 2, 30, 20))
    one.paintEvent(event)
    event = QPaintEvent(QRect(0, 0, 5, 4))
    other.paintEvent(event)

  def test_resize_event(self) -> None:
    """What 'resizeEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::resizeEvent(QResizeEvent *event)
    event = QResizeEvent(QSize(40, 30), QSize(20, 10))
    one.resizeEvent(event)
    self.assertAnswer(one.isTransformed(), True)
    event = QResizeEvent(QSize(25, 15), QSize(40, 30))
    other.resizeEvent(event)
    self.assertAnswer(other.isTransformed(), True)

  def test_scroll_contents_by(self) -> None:
    """What 'scrollContentsBy' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::scrollContentsBy(int dx, int dy)
    one.scrollContentsBy(2, 3)
    other.scrollContentsBy(3, 5)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::showEvent(QShowEvent *event)
    event = QShowEvent()
    one.showEvent(event)
    self.assertAnswer(one.isTransformed(), True)
    event = QShowEvent()
    other.showEvent(event)
    self.assertAnswer(other.isTransformed(), True)

  def test_input_method_event(self) -> None:
    """What 'inputMethodEvent' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::inputMethodEvent(QInputMethodEvent *event)
    event = QInputMethodEvent()
    one.inputMethodEvent(event)
    event = QInputMethodEvent()
    other.inputMethodEvent(event)

  def test_draw_background(self) -> None:
    """What 'drawBackground' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::drawBackground(QPainter *painter, const QRectF
    #      &rect)
    painter = QPainter(QPixmap(40, 30))
    one.drawBackground(painter, QRectF(1.5, 2.0, 40.0, 30.5))
    painter2 = QPainter(QPixmap(40, 30))
    other.drawBackground(painter2, QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_draw_foreground(self) -> None:
    """What 'drawForeground' answers."""
    one, other = self.one, self.other
    #  void QGraphicsView::drawForeground(QPainter *painter, const QRectF
    #      &rect)
    painter = QPainter(QPixmap(40, 30))
    one.drawForeground(painter, QRectF(1.5, 2.0, 40.0, 30.5))
    painter2 = QPainter(QPixmap(40, 30))
    other.drawForeground(painter2, QRectF(-5.25, 10.0, 25.0, 15.0))

class TestQGraphicsViewOfQt(TestQGraphicsView):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
