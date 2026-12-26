"""
TestQPainter asks each function of QPainter what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QLine, QLineF, QList, QPoint
from cutienator.QtCore import QPointF, QRect, QRectF, Qt
from cutienator.QtGui import QBrush, QColor, QFont, QFontInfo, QFontMetrics
from cutienator.QtGui import QGlyphRun, QGradient, QGuiApplication, QImage
from cutienator.QtGui import QPainter, QPainterPath, QPen, QPicture, QPixmap
from cutienator.QtGui import QPolygon, QPolygonF, QRegion, QStaticText
from cutienator.QtGui import QTextOption, QTransform

from tests.charon_test import CharonTest


class TestQPainter(CharonTest):
  """The functions of QPainter."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPainter()
    self.other = QPainter()

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  QPaintDevice *QPainter::device() const
    self.assertIsNone(one.device())
    self.assertIsNone(other.device())

  def test_is_active(self) -> None:
    """What 'isActive' answers."""
    one, other = self.one, self.other
    #  bool QPainter::isActive() const
    self.assertAnswer(one.isActive(), False)
    self.assertAnswer(other.isActive(), False)

  def test_composition_mode(self) -> None:
    """What 'compositionMode' answers."""
    one, other = self.one, self.other
    #  CompositionMode QPainter::compositionMode() const
    self.assertAnswer(
        one.compositionMode(),
        QPainter.CompositionMode.CompositionMode_SourceOver)
    self.assertAnswer(
        other.compositionMode(),
        QPainter.CompositionMode.CompositionMode_SourceOver)

  def test_font_metrics(self) -> None:
    """What 'fontMetrics' answers."""
    one, other = self.one, self.other
    #  QFontMetrics QPainter::fontMetrics() const
    given = one.fontMetrics()
    self.assertIs(type(given), QFontMetrics)
    self.assertAnswer(given.height(), 12)
    self.assertAnswer(given.lineWidth(), 1)
    self.assertAnswer(given.fontDpi(), 96.0)
    given = other.fontMetrics()
    self.assertIs(type(given), QFontMetrics)
    self.assertAnswer(given.height(), 12)
    self.assertAnswer(given.lineWidth(), 1)
    self.assertAnswer(given.fontDpi(), 96.0)

  def test_font_info(self) -> None:
    """What 'fontInfo' answers."""
    one, other = self.one, self.other
    #  QFontInfo QPainter::fontInfo() const
    given = one.fontInfo()
    self.assertIs(type(given), QFontInfo)
    self.assertAnswer(given.italic(), False)
    self.assertAnswer(given.style(), QFont.Style.StyleNormal)
    self.assertAnswer(given.weight(), 400)
    self.assertAnswer(given.bold(), False)
    self.assertAnswer(given.underline(), False)
    self.assertAnswer(given.overline(), False)
    self.assertAnswer(given.strikeOut(), False)
    self.assertAnswer(given.styleHint(), QFont.StyleHint.AnyStyle)
    self.assertEqual(len(given.variableAxes()), 0)
    self.assertAnswer(given.legacyWeight(), 50)
    self.assertAnswer(given.exactMatch(), False)
    given = other.fontInfo()
    self.assertIs(type(given), QFontInfo)
    self.assertAnswer(given.italic(), False)
    self.assertAnswer(given.style(), QFont.Style.StyleNormal)
    self.assertAnswer(given.weight(), 400)
    self.assertAnswer(given.bold(), False)
    self.assertAnswer(given.underline(), False)
    self.assertAnswer(given.overline(), False)
    self.assertAnswer(given.strikeOut(), False)
    self.assertAnswer(given.styleHint(), QFont.StyleHint.AnyStyle)
    self.assertEqual(len(given.variableAxes()), 0)
    self.assertAnswer(given.legacyWeight(), 50)
    self.assertAnswer(given.exactMatch(), False)

  def test_pen(self) -> None:
    """What 'pen' answers."""
    one, other = self.one, self.other
    #  const QPen &QPainter::pen() const
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_brush(self) -> None:
    """What 'brush' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPainter::brush() const
    self.assertAnswer(
        one.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_background_mode(self) -> None:
    """What 'backgroundMode' answers."""
    one, other = self.one, self.other
    #  Qt::BGMode QPainter::backgroundMode() const
    self.assertAnswer(one.backgroundMode(), Qt.BGMode.TransparentMode)
    self.assertAnswer(other.backgroundMode(), Qt.BGMode.TransparentMode)

  def test_brush_origin(self) -> None:
    """What 'brushOrigin' answers."""
    one, other = self.one, self.other
    #  QPoint QPainter::brushOrigin() const
    self.assertAnswer(one.brushOrigin(), QPoint(0, 0))
    self.assertAnswer(other.brushOrigin(), QPoint(0, 0))

  def test_brush_origin_f(self) -> None:
    """What 'brushOriginF' answers."""
    one, other = self.one, self.other
    #  QPointF QPainter::brushOriginF() const
    self.assertAnswer(one.brushOriginF(), QPointF(0.0, 0.0))
    self.assertAnswer(other.brushOriginF(), QPointF(0.0, 0.0))

  def test_background(self) -> None:
    """What 'background' answers."""
    one, other = self.one, self.other
    #  const QBrush &QPainter::background() const
    self.assertAnswer(
        one.background(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.background(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_opacity(self) -> None:
    """What 'opacity' answers."""
    one, other = self.one, self.other
    #  qreal QPainter::opacity() const
    self.assertAnswer(one.opacity(), 1.0)
    self.assertAnswer(other.opacity(), 1.0)

  def test_clip_region(self) -> None:
    """What 'clipRegion' answers."""
    one, other = self.one, self.other
    #  QRegion QPainter::clipRegion() const
    self.assertAnswer(one.clipRegion(), QRegion())
    self.assertAnswer(other.clipRegion(), QRegion())

  def test_clip_path(self) -> None:
    """What 'clipPath' answers."""
    one, other = self.one, self.other
    #  QPainterPath QPainter::clipPath() const
    given = one.clipPath()
    self.assertIs(type(given), QPainterPath)
    given = other.clipPath()
    self.assertIs(type(given), QPainterPath)

  def test_has_clipping(self) -> None:
    """What 'hasClipping' answers."""
    one, other = self.one, self.other
    #  bool QPainter::hasClipping() const
    self.assertAnswer(one.hasClipping(), False)
    self.assertAnswer(other.hasClipping(), False)

  def test_clip_bounding_rect(self) -> None:
    """What 'clipBoundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QPainter::clipBoundingRect() const
    self.assertAnswer(one.clipBoundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.clipBoundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_transform(self) -> None:
    """What 'transform' answers."""
    one, other = self.one, self.other
    #  const QTransform &QPainter::transform() const
    self.assertAnswer(
        one.transform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        other.transform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))

  def test_device_transform(self) -> None:
    """What 'deviceTransform' answers."""
    one, other = self.one, self.other
    #  const QTransform &QPainter::deviceTransform() const
    self.assertAnswer(
        one.deviceTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        other.deviceTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))

  def test_world_transform(self) -> None:
    """What 'worldTransform' answers."""
    one, other = self.one, self.other
    #  const QTransform &QPainter::worldTransform() const
    self.assertAnswer(
        one.worldTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        other.worldTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))

  def test_combined_transform(self) -> None:
    """What 'combinedTransform' answers."""
    one, other = self.one, self.other
    #  QTransform QPainter::combinedTransform() const
    self.assertAnswer(
        one.combinedTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        other.combinedTransform(),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))

  def test_world_matrix_enabled(self) -> None:
    """What 'worldMatrixEnabled' answers."""
    one, other = self.one, self.other
    #  bool QPainter::worldMatrixEnabled() const
    self.assertAnswer(one.worldMatrixEnabled(), False)
    self.assertAnswer(other.worldMatrixEnabled(), False)

  def test_window(self) -> None:
    """What 'window' answers."""
    one, other = self.one, self.other
    #  QRect QPainter::window() const
    self.assertAnswer(one.window(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.window(), QRect(0, 0, 0, 0))

  def test_viewport(self) -> None:
    """What 'viewport' answers."""
    one, other = self.one, self.other
    #  QRect QPainter::viewport() const
    self.assertAnswer(one.viewport(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.viewport(), QRect(0, 0, 0, 0))

  def test_view_transform_enabled(self) -> None:
    """What 'viewTransformEnabled' answers."""
    one, other = self.one, self.other
    #  bool QPainter::viewTransformEnabled() const
    self.assertAnswer(one.viewTransformEnabled(), False)
    self.assertAnswer(other.viewTransformEnabled(), False)

  def test_layout_direction(self) -> None:
    """What 'layoutDirection' answers."""
    one, other = self.one, self.other
    #  Qt::LayoutDirection QPainter::layoutDirection() const
    self.assertAnswer(
        one.layoutDirection(), Qt.LayoutDirection.LayoutDirectionAuto)
    self.assertAnswer(
        other.layoutDirection(), Qt.LayoutDirection.LayoutDirectionAuto)

  def test_render_hints(self) -> None:
    """What 'renderHints' answers."""
    one, other = self.one, self.other
    #  RenderHints QPainter::renderHints() const
    self.assertAnswer(one.renderHints(), QPainter.RenderHints(0))
    self.assertAnswer(other.renderHints(), QPainter.RenderHints(0))

  def test_test_render_hint(self) -> None:
    """What 'testRenderHint' answers."""
    one, other = self.one, self.other
    #  bool QPainter::testRenderHint(RenderHint hint) const
    self.assertAnswer(
        one.testRenderHint(QPainter.RenderHint.Antialiasing), False)
    self.assertAnswer(
        other.testRenderHint(QPainter.RenderHint.NonCosmeticBrushPatterns),
        False)
    self.assertAnswer(
        one.testRenderHint(QPainter.RenderHint.VerticalSubpixelPositioning),
        False)
    self.assertAnswer(
        other.testRenderHint(QPainter.RenderHint.SmoothPixmapTransform),
        False)

  def test_paint_engine(self) -> None:
    """What 'paintEngine' answers."""
    one, other = self.one, self.other
    #  QPaintEngine *QPainter::paintEngine() const
    self.assertIsNone(one.paintEngine())
    self.assertIsNone(other.paintEngine())

  def test_set_composition_mode(self) -> None:
    """What 'setCompositionMode' answers."""
    one, other = self.one, self.other
    #  void QPainter::setCompositionMode(CompositionMode mode)
    one.setCompositionMode(
        QPainter.CompositionMode.CompositionMode_DestinationOver)
    other.setCompositionMode(
        QPainter.CompositionMode.RasterOp_NotDestination)

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void QPainter::setFont(const QFont &f)
    one.setFont(QFont('Hello World', 12))
    other.setFont(QFont('abcdefgh', 9, 75))

  def test_set_pen(self) -> None:
    """What 'setPen' answers."""
    one, other = self.one, self.other
    #  void QPainter::setPen(const QColor &color)
    one.setPen(QColor(12, 34, 56))
    other.setPen(QColor(200, 100, 50, 128))
    #  void QPainter::setPen(const QPen &pen)
    one.setPen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    other.setPen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    #  void QPainter::setPen(Qt::PenStyle style)
    one.setPen(Qt.PenStyle.SolidLine)
    other.setPen(Qt.PenStyle.MPenStyle)

  def test_set_brush(self) -> None:
    """What 'setBrush' answers."""
    one, other = self.one, self.other
    #  void QPainter::setBrush(const QBrush &brush)
    one.setBrush(QBrush(QColor(12, 34, 56)))
    other.setBrush(QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    #  void QPainter::setBrush(Qt::BrushStyle style)
    one.setBrush(Qt.BrushStyle.SolidPattern)
    other.setBrush(Qt.BrushStyle.TexturePattern)
    #  void QPainter::setBrush(QColor color)
    one.setBrush(QColor(12, 34, 56))
    other.setBrush(QColor(200, 100, 50, 128))
    #  void QPainter::setBrush(Qt::GlobalColor color)
    one.setBrush(Qt.GlobalColor.color1)
    other.setBrush(Qt.GlobalColor.transparent)

  def test_set_background_mode(self) -> None:
    """What 'setBackgroundMode' answers."""
    one, other = self.one, self.other
    #  void QPainter::setBackgroundMode(Qt::BGMode mode)
    one.setBackgroundMode(Qt.BGMode.OpaqueMode)
    other.setBackgroundMode(Qt.BGMode.OpaqueMode)

  def test_set_brush_origin(self) -> None:
    """What 'setBrushOrigin' answers."""
    one, other = self.one, self.other
    #  void QPainter::setBrushOrigin(int x, int y)
    one.setBrushOrigin(2, 3)
    other.setBrushOrigin(3, 5)
    #  void QPainter::setBrushOrigin(const QPoint &a0)
    one.setBrushOrigin(QPoint(3, -4))
    other.setBrushOrigin(QPoint(-7, 5))
    #  void QPainter::setBrushOrigin(const QPointF &a0)
    one.setBrushOrigin(QPointF(1.5, -2.0))
    other.setBrushOrigin(QPointF(-0.75, 3.25))

  def test_set_background(self) -> None:
    """What 'setBackground' answers."""
    one, other = self.one, self.other
    #  void QPainter::setBackground(const QBrush &bg)
    one.setBackground(QBrush(QColor(12, 34, 56)))
    other.setBackground(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))

  def test_set_opacity(self) -> None:
    """What 'setOpacity' answers."""
    one, other = self.one, self.other
    #  void QPainter::setOpacity(qreal opacity)
    one.setOpacity(1.5)
    other.setOpacity(0.25)

  def test_set_clip_rect(self) -> None:
    """What 'setClipRect' answers."""
    one, other = self.one, self.other
    #  void QPainter::setClipRect(const QRectF &a0, Qt::ClipOperation op)
    one.setClipRect(
        QRectF(1.5, 2.0, 40.0, 30.5), Qt.ClipOperation.ReplaceClip)
    other.setClipRect(
        QRectF(-5.25, 10.0, 25.0, 15.0), Qt.ClipOperation.IntersectClip)
    one.setClipRect(QRectF(1.5, 2.0, 40.0, 30.5))
    #  void QPainter::setClipRect(const QRect &a0, Qt::ClipOperation op)
    one.setClipRect(QRect(2, 3, 40, 30), Qt.ClipOperation.ReplaceClip)
    other.setClipRect(QRect(-5, 10, 25, 15), Qt.ClipOperation.IntersectClip)
    one.setClipRect(QRect(2, 3, 40, 30))
    #  void QPainter::setClipRect(int x, int y, int w, int h,
    #      Qt::ClipOperation op)
    one.setClipRect(2, 3, 5, 7, Qt.ClipOperation.ReplaceClip)
    other.setClipRect(3, 5, 7, 2, Qt.ClipOperation.IntersectClip)
    one.setClipRect(2, 3, 5, 7)

  def test_set_clip_region(self) -> None:
    """What 'setClipRegion' answers."""
    one, other = self.one, self.other
    #  void QPainter::setClipRegion(const QRegion &a0, Qt::ClipOperation op)
    one.setClipRegion(
        QRegion(QRect(2, 3, 40, 30)), Qt.ClipOperation.ReplaceClip)
    other.setClipRegion(
        QRegion(QRect(-5, 10, 25, 15)), Qt.ClipOperation.IntersectClip)
    one.setClipRegion(QRegion(QRect(2, 3, 40, 30)))

  def test_set_clip_path(self) -> None:
    """What 'setClipPath' answers."""
    one, other = self.one, self.other
    #  void QPainter::setClipPath(const QPainterPath &path, Qt::ClipOperation
    #      op)
    one.setClipPath(
        QPainterPath(QPointF(1.5, -2.0)), Qt.ClipOperation.ReplaceClip)
    other.setClipPath(
        QPainterPath(QPointF(4.0, 0.5)), Qt.ClipOperation.IntersectClip)
    one.setClipPath(QPainterPath(QPointF(1.5, -2.0)))

  def test_set_clipping(self) -> None:
    """What 'setClipping' answers."""
    one, other = self.one, self.other
    #  void QPainter::setClipping(bool enable)
    one.setClipping(True)
    other.setClipping(False)

  def test_set_transform(self) -> None:
    """What 'setTransform' answers."""
    one, other = self.one, self.other
    #  void QPainter::setTransform(const QTransform &transform, bool combine)
    one.setTransform(
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0), True)
    other.setTransform(
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0), False)
    one.setTransform(
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))

  def test_set_world_transform(self) -> None:
    """What 'setWorldTransform' answers."""
    one, other = self.one, self.other
    #  void QPainter::setWorldTransform(const QTransform &matrix, bool
    #      combine)
    one.setWorldTransform(
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0), True)
    other.setWorldTransform(
        QTransform(0.5, 0.0, 0.0, 0.0, 4.0, 0.0, 10.0, 20.0, 1.0), False)
    one.setWorldTransform(
        QTransform(1.0, 0.5, 0.0, -0.25, 2.0, 0.0, 3.0, -1.5, 1.0))

  def test_set_world_matrix_enabled(self) -> None:
    """What 'setWorldMatrixEnabled' answers."""
    one, other = self.one, self.other
    #  void QPainter::setWorldMatrixEnabled(bool enabled)
    one.setWorldMatrixEnabled(True)
    other.setWorldMatrixEnabled(False)

  def test_set_window(self) -> None:
    """What 'setWindow' answers."""
    one, other = self.one, self.other
    #  void QPainter::setWindow(const QRect &window)
    one.setWindow(QRect(2, 3, 40, 30))
    other.setWindow(QRect(-5, 10, 25, 15))
    #  void QPainter::setWindow(int x, int y, int w, int h)
    one.setWindow(2, 3, 5, 7)
    other.setWindow(3, 5, 7, 2)

  def test_set_viewport(self) -> None:
    """What 'setViewport' answers."""
    one, other = self.one, self.other
    #  void QPainter::setViewport(const QRect &viewport)
    one.setViewport(QRect(2, 3, 40, 30))
    other.setViewport(QRect(-5, 10, 25, 15))
    #  void QPainter::setViewport(int x, int y, int w, int h)
    one.setViewport(2, 3, 5, 7)
    other.setViewport(3, 5, 7, 2)

  def test_set_view_transform_enabled(self) -> None:
    """What 'setViewTransformEnabled' answers."""
    one, other = self.one, self.other
    #  void QPainter::setViewTransformEnabled(bool enable)
    one.setViewTransformEnabled(True)
    other.setViewTransformEnabled(False)

  def test_set_layout_direction(self) -> None:
    """What 'setLayoutDirection' answers."""
    one, other = self.one, self.other
    #  void QPainter::setLayoutDirection(Qt::LayoutDirection direction)
    one.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
    other.setLayoutDirection(Qt.LayoutDirection.LayoutDirectionAuto)

  def test_set_render_hint(self) -> None:
    """What 'setRenderHint' answers."""
    one, other = self.one, self.other
    #  void QPainter::setRenderHint(RenderHint hint, bool on)
    one.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    other.setRenderHint(QPainter.RenderHint.NonCosmeticBrushPatterns, False)
    one.setRenderHint(QPainter.RenderHint.Antialiasing)

  def test_set_render_hints(self) -> None:
    """What 'setRenderHints' answers."""
    one, other = self.one, self.other
    #  void QPainter::setRenderHints(RenderHints hints, bool on)
    one.setRenderHints(QPainter.RenderHints.Antialiasing, True)
    other.setRenderHints(
        QPainter.RenderHints.NonCosmeticBrushPatterns, False)
    one.setRenderHints(QPainter.RenderHints.Antialiasing)

  def test_made(self) -> None:
    """What a new QPainter answers."""
    #  QPainter::QPainter()
    made = QPainter()
    #  QPainter::QPainter(QPaintDevice *a0)
    a03 = QPicture()
    made = QPainter(a03)
    self.assertAnswer(made.isActive(), True)
    self.assertAnswer(
        made.background(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.renderHints(), QPainter.RenderHints.TextAntialiasing)
    a04 = QPicture()
    made = QPainter(a04)
    self.assertAnswer(made.isActive(), True)
    self.assertAnswer(
        made.background(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        made.renderHints(), QPainter.RenderHints.TextAntialiasing)

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other = self.one, self.other
    #  bool QPainter::begin(QPaintDevice *a0)
    a0 = QPicture()
    self.assertAnswer(one.begin(a0), True)
    self.assertAnswer(one.isActive(), True)
    self.assertAnswer(
        one.background(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        one.renderHints(), QPainter.RenderHints.TextAntialiasing)
    a02 = QPicture()
    self.assertAnswer(other.begin(a02), True)
    self.assertAnswer(other.isActive(), True)
    self.assertAnswer(
        other.background(),
        QBrush(QColor(255, 255, 255, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.renderHints(), QPainter.RenderHints.TextAntialiasing)
    a03 = QPicture()
    self.assertAnswer(one.begin(a03), False)
    a04 = QPicture()
    self.assertAnswer(other.begin(a04), False)

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other = self.one, self.other
    #  bool QPainter::end()
    self.assertAnswer(one.end(), False)
    self.assertAnswer(other.end(), False)

  def test_save(self) -> None:
    """What 'save' answers."""
    one, other = self.one, self.other
    #  void QPainter::save()
    one.save()
    other.save()

  def test_restore(self) -> None:
    """What 'restore' answers."""
    one, other = self.one, self.other
    #  void QPainter::restore()
    one.restore()
    other.restore()

  def test_reset_transform(self) -> None:
    """What 'resetTransform' answers."""
    one, other = self.one, self.other
    #  void QPainter::resetTransform()
    one.resetTransform()
    other.resetTransform()

  def test_scale(self) -> None:
    """What 'scale' answers."""
    one, other = self.one, self.other
    #  void QPainter::scale(qreal sx, qreal sy)
    one.scale(1.5, 0.25)
    other.scale(0.25, 3.0)

  def test_shear(self) -> None:
    """What 'shear' answers."""
    one, other = self.one, self.other
    #  void QPainter::shear(qreal sh, qreal sv)
    one.shear(1.5, 0.25)
    other.shear(0.25, 3.0)

  def test_rotate(self) -> None:
    """What 'rotate' answers."""
    one, other = self.one, self.other
    #  void QPainter::rotate(qreal a)
    one.rotate(1.5)
    other.rotate(0.25)

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QPainter::translate(const QPointF &offset)
    one.translate(QPointF(1.5, -2.0))
    other.translate(QPointF(-0.75, 3.25))
    #  void QPainter::translate(const QPoint &offset)
    one.translate(QPoint(3, -4))
    other.translate(QPoint(-7, 5))
    #  void QPainter::translate(qreal dx, qreal dy)
    one.translate(1.5, 0.25)
    other.translate(0.25, 3.0)

  def test_stroke_path(self) -> None:
    """What 'strokePath' answers."""
    one, other = self.one, self.other
    #  void QPainter::strokePath(const QPainterPath &path, const QPen &pen)
    one.strokePath(
        QPainterPath(QPointF(1.5, -2.0)),
        QPen(QBrush(QColor(12, 34, 56)), 2.5))
    other.strokePath(
        QPainterPath(QPointF(4.0, 0.5)),
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))

  def test_fill_path(self) -> None:
    """What 'fillPath' answers."""
    one, other = self.one, self.other
    #  void QPainter::fillPath(const QPainterPath &path, const QBrush &brush)
    one.fillPath(
        QPainterPath(QPointF(1.5, -2.0)), QBrush(QColor(12, 34, 56)))
    other.fillPath(
        QPainterPath(QPointF(4.0, 0.5)),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))

  def test_draw_path(self) -> None:
    """What 'drawPath' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawPath(const QPainterPath &path)
    one.drawPath(QPainterPath(QPointF(1.5, -2.0)))
    other.drawPath(QPainterPath(QPointF(4.0, 0.5)))

  def test_draw_point(self) -> None:
    """What 'drawPoint' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawPoint(const QPointF &pt)
    one.drawPoint(QPointF(1.5, -2.0))
    other.drawPoint(QPointF(-0.75, 3.25))
    #  void QPainter::drawPoint(const QPoint &p)
    one.drawPoint(QPoint(3, -4))
    other.drawPoint(QPoint(-7, 5))
    #  void QPainter::drawPoint(int x, int y)
    one.drawPoint(2, 3)
    other.drawPoint(3, 5)

  def test_draw_points(self) -> None:
    """What 'drawPoints' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawPoints(const QList<QPointF> &points)
    one.drawPoints(
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    other.drawPoints(
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))
    #  void QPainter::drawPoints(const QPolygonF &points)
    one.drawPoints(
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    other.drawPoints(
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    #  void QPainter::drawPoints(const QList<QPoint> &points)
    one.drawPoints(
        QList[QPoint](
            [
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5)]))
    other.drawPoints(
        QList[QPoint](
            [
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9)]))
    #  void QPainter::drawPoints(const QPolygon &points)
    one.drawPoints(QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)]))
    other.drawPoints(
        QPolygon([QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(-1, 5)]))

  def test_draw_line(self) -> None:
    """What 'drawLine' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawLine(const QLineF &line)
    one.drawLine(QLineF(1.5, -2.0, 4.5, 2.0))
    other.drawLine(QLineF(0.25, 3.0, -1.0, 0.5))
    #  void QPainter::drawLine(const QLine &line)
    one.drawLine(QLine(1, -2, 4, 2))
    other.drawLine(QLine(0, 3, -6, 5))
    #  void QPainter::drawLine(int x1, int y1, int x2, int y2)
    one.drawLine(2, 3, 5, 7)
    other.drawLine(3, 5, 7, 2)
    #  void QPainter::drawLine(const QPoint &p1, const QPoint &p2)
    one.drawLine(QPoint(3, -4), QPoint(-7, 5))
    other.drawLine(QPoint(-7, 5), QPoint(12, 9))
    #  void QPainter::drawLine(const QPointF &p1, const QPointF &p2)
    one.drawLine(QPointF(1.5, -2.0), QPointF(-0.75, 3.25))
    other.drawLine(QPointF(-0.75, 3.25), QPointF(4.0, 0.5))

  def test_draw_lines(self) -> None:
    """What 'drawLines' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawLines(const QList<QLineF> &lines)
    one.drawLines(
        QList[QLineF](
            [
                QLineF(1.5, -2.0, 4.5, 2.0),
                QLineF(0.25, 3.0, -1.0, 0.5),
                QLineF(-2.0, 1.0, 6.0, 7.5)]))
    other.drawLines(
        QList[QLineF](
            [
                QLineF(0.25, 3.0, -1.0, 0.5),
                QLineF(-2.0, 1.0, 6.0, 7.5),
                QLineF(1.5, -2.0, 4.5, 2.0)]))
    #  void QPainter::drawLines(const QList<QPointF> &pointPairs)
    one.drawLines(
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    other.drawLines(
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))
    #  void QPainter::drawLines(const QList<QLine> &lines)
    one.drawLines(
        QList[QLine](
            [QLine(1, -2, 4, 2), QLine(0, 3, -6, 5), QLine(7, 1, 2, 8)]))
    other.drawLines(
        QList[QLine](
            [QLine(0, 3, -6, 5), QLine(7, 1, 2, 8), QLine(1, -2, 4, 2)]))
    #  void QPainter::drawLines(const QList<QPoint> &pointPairs)
    one.drawLines(
        QList[QPoint](
            [
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5)]))
    other.drawLines(
        QList[QPoint](
            [
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9)]))

  def test_draw_rect(self) -> None:
    """What 'drawRect' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawRect(const QRectF &rect)
    one.drawRect(QRectF(1.5, 2.0, 40.0, 30.5))
    other.drawRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    #  void QPainter::drawRect(int x1, int y1, int w, int h)
    one.drawRect(2, 3, 5, 7)
    other.drawRect(3, 5, 7, 2)
    #  void QPainter::drawRect(const QRect &rect)
    one.drawRect(QRect(2, 3, 40, 30))
    other.drawRect(QRect(-5, 10, 25, 15))

  def test_draw_rects(self) -> None:
    """What 'drawRects' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawRects(const QList<QRectF> &rects)
    one.drawRects(
        QList[QRectF](
            [
                QRectF(1.5, 2.0, 40.0, 30.5),
                QRectF(-5.25, 10.0, 25.0, 15.0),
                QRectF(20.0, 8.5, 12.25, 60.0)]))
    other.drawRects(
        QList[QRectF](
            [
                QRectF(-5.25, 10.0, 25.0, 15.0),
                QRectF(20.0, 8.5, 12.25, 60.0),
                QRectF(1.5, 2.0, 40.0, 30.5)]))
    #  void QPainter::drawRects(const QList<QRect> &rects)
    one.drawRects(
        QList[QRect](
            [
                QRect(2, 3, 40, 30),
                QRect(-5, 10, 25, 15),
                QRect(20, 8, 12, 60)]))
    other.drawRects(
        QList[QRect](
            [
                QRect(-5, 10, 25, 15),
                QRect(20, 8, 12, 60),
                QRect(2, 3, 40, 30)]))

  def test_draw_ellipse(self) -> None:
    """What 'drawEllipse' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawEllipse(const QRectF &r)
    one.drawEllipse(QRectF(1.5, 2.0, 40.0, 30.5))
    other.drawEllipse(QRectF(-5.25, 10.0, 25.0, 15.0))
    #  void QPainter::drawEllipse(const QRect &r)
    one.drawEllipse(QRect(2, 3, 40, 30))
    other.drawEllipse(QRect(-5, 10, 25, 15))
    #  void QPainter::drawEllipse(int x, int y, int w, int h)
    one.drawEllipse(2, 3, 5, 7)
    other.drawEllipse(3, 5, 7, 2)
    #  void QPainter::drawEllipse(const QPointF &center, qreal rx, qreal ry)
    one.drawEllipse(QPointF(1.5, -2.0), 1.5, 0.25)
    other.drawEllipse(QPointF(-0.75, 3.25), 0.25, 3.0)
    #  void QPainter::drawEllipse(const QPoint &center, int rx, int ry)
    one.drawEllipse(QPoint(3, -4), 2, 3)
    other.drawEllipse(QPoint(-7, 5), 3, 5)

  def test_draw_polyline(self) -> None:
    """What 'drawPolyline' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawPolyline(const QList<QPointF> &points)
    one.drawPolyline(
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    other.drawPolyline(
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))
    #  void QPainter::drawPolyline(const QPolygonF &polyline)
    one.drawPolyline(
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    other.drawPolyline(
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    #  void QPainter::drawPolyline(const QList<QPoint> &points)
    one.drawPolyline(
        QList[QPoint](
            [
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5)]))
    other.drawPolyline(
        QList[QPoint](
            [
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9)]))
    #  void QPainter::drawPolyline(const QPolygon &polygon)
    one.drawPolyline(QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)]))
    other.drawPolyline(
        QPolygon([QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(-1, 5)]))

  def test_draw_polygon(self) -> None:
    """What 'drawPolygon' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawPolygon(const QList<QPointF> &points, Qt::FillRule
    #      fillRule)
    one.drawPolygon(
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]),
        Qt.FillRule.WindingFill)
    other.drawPolygon(
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]),
        Qt.FillRule.WindingFill)
    one.drawPolygon(
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    #  void QPainter::drawPolygon(const QPolygonF &polygon, Qt::FillRule
    #      fillRule)
    one.drawPolygon(
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]),
        Qt.FillRule.WindingFill)
    other.drawPolygon(
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]),
        Qt.FillRule.WindingFill)
    one.drawPolygon(
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    #  void QPainter::drawPolygon(const QList<QPoint> &points, Qt::FillRule
    #      fillRule)
    one.drawPolygon(
        QList[QPoint](
            [
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5)]),
        Qt.FillRule.WindingFill)
    other.drawPolygon(
        QList[QPoint](
            [
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9)]),
        Qt.FillRule.WindingFill)
    one.drawPolygon(
        QList[QPoint](
            [
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5)]))
    #  void QPainter::drawPolygon(const QPolygon &polygon, Qt::FillRule
    #      fillRule)
    one.drawPolygon(
        QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)]),
        Qt.FillRule.WindingFill)
    other.drawPolygon(
        QPolygon([QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(-1, 5)]),
        Qt.FillRule.WindingFill)
    one.drawPolygon(QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)]))

  def test_draw_convex_polygon(self) -> None:
    """What 'drawConvexPolygon' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawConvexPolygon(const QList<QPointF> &points)
    one.drawConvexPolygon(
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    other.drawConvexPolygon(
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))
    #  void QPainter::drawConvexPolygon(const QPolygonF &polygon)
    one.drawConvexPolygon(
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    other.drawConvexPolygon(
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    #  void QPainter::drawConvexPolygon(const QList<QPoint> &points)
    one.drawConvexPolygon(
        QList[QPoint](
            [
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5)]))
    other.drawConvexPolygon(
        QList[QPoint](
            [
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9)]))
    #  void QPainter::drawConvexPolygon(const QPolygon &polygon)
    one.drawConvexPolygon(
        QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)]))
    other.drawConvexPolygon(
        QPolygon([QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(-1, 5)]))

  def test_draw_arc(self) -> None:
    """What 'drawArc' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawArc(const QRectF &rect, int a, int alen)
    one.drawArc(QRectF(1.5, 2.0, 40.0, 30.5), 2, 3)
    other.drawArc(QRectF(-5.25, 10.0, 25.0, 15.0), 3, 5)
    #  void QPainter::drawArc(const QRect &a0, int a, int alen)
    one.drawArc(QRect(2, 3, 40, 30), 2, 3)
    other.drawArc(QRect(-5, 10, 25, 15), 3, 5)
    #  void QPainter::drawArc(int x, int y, int w, int h, int a, int alen)
    one.drawArc(2, 3, 5, 7, 2, 3)
    other.drawArc(3, 5, 7, 2, 3, 5)

  def test_draw_pie(self) -> None:
    """What 'drawPie' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawPie(const QRectF &rect, int a, int alen)
    one.drawPie(QRectF(1.5, 2.0, 40.0, 30.5), 2, 3)
    other.drawPie(QRectF(-5.25, 10.0, 25.0, 15.0), 3, 5)
    #  void QPainter::drawPie(int x, int y, int w, int h, int a, int alen)
    one.drawPie(2, 3, 5, 7, 2, 3)
    other.drawPie(3, 5, 7, 2, 3, 5)
    #  void QPainter::drawPie(const QRect &a0, int a, int alen)
    one.drawPie(QRect(2, 3, 40, 30), 2, 3)
    other.drawPie(QRect(-5, 10, 25, 15), 3, 5)

  def test_draw_chord(self) -> None:
    """What 'drawChord' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawChord(const QRectF &rect, int a, int alen)
    one.drawChord(QRectF(1.5, 2.0, 40.0, 30.5), 2, 3)
    other.drawChord(QRectF(-5.25, 10.0, 25.0, 15.0), 3, 5)
    #  void QPainter::drawChord(int x, int y, int w, int h, int a, int alen)
    one.drawChord(2, 3, 5, 7, 2, 3)
    other.drawChord(3, 5, 7, 2, 3, 5)
    #  void QPainter::drawChord(const QRect &a0, int a, int alen)
    one.drawChord(QRect(2, 3, 40, 30), 2, 3)
    other.drawChord(QRect(-5, 10, 25, 15), 3, 5)

  def test_draw_rounded_rect(self) -> None:
    """What 'drawRoundedRect' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawRoundedRect(const QRectF &rect, qreal xRadius,
    #      qreal yRadius, Qt::SizeMode mode)
    one.drawRoundedRect(
        QRectF(1.5, 2.0, 40.0, 30.5), 1.5, 0.25, Qt.SizeMode.RelativeSize)
    other.drawRoundedRect(
        QRectF(-5.25, 10.0, 25.0, 15.0), 0.25, 3.0, Qt.SizeMode.RelativeSize)
    one.drawRoundedRect(QRectF(1.5, 2.0, 40.0, 30.5), 1.5, 0.25)
    #  void QPainter::drawRoundedRect(int x, int y, int w, int h, qreal
    #      xRadius, qreal yRadius, Qt::SizeMode mode)
    one.drawRoundedRect(2, 3, 5, 7, 1.5, 0.25, Qt.SizeMode.RelativeSize)
    other.drawRoundedRect(3, 5, 7, 2, 0.25, 3.0, Qt.SizeMode.RelativeSize)
    one.drawRoundedRect(2, 3, 5, 7, 1.5, 0.25)
    #  void QPainter::drawRoundedRect(const QRect &rect, qreal xRadius, qreal
    #      yRadius, Qt::SizeMode mode)
    one.drawRoundedRect(
        QRect(2, 3, 40, 30), 1.5, 0.25, Qt.SizeMode.RelativeSize)
    other.drawRoundedRect(
        QRect(-5, 10, 25, 15), 0.25, 3.0, Qt.SizeMode.RelativeSize)
    one.drawRoundedRect(QRect(2, 3, 40, 30), 1.5, 0.25)

  def test_draw_tiled_pixmap(self) -> None:
    """What 'drawTiledPixmap' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawTiledPixmap(const QRectF &rect, const QPixmap &pm,
    #      const QPointF &offset)
    one.drawTiledPixmap(
        QRectF(1.5, 2.0, 40.0, 30.5),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        QPointF(1.5, -2.0))
    other.drawTiledPixmap(
        QRectF(-5.25, 10.0, 25.0, 15.0),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        QPointF(-0.75, 3.25))
    one.drawTiledPixmap(
        QRectF(1.5, 2.0, 40.0, 30.5),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    #  void QPainter::drawTiledPixmap(int x, int y, int w, int h, const
    #      QPixmap &a4, int sx, int sy)
    one.drawTiledPixmap(
        2,
        3,
        5,
        7,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        2,
        3)
    other.drawTiledPixmap(
        3,
        5,
        7,
        2,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        3,
        5)
    one.drawTiledPixmap(
        2,
        3,
        5,
        7,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    one.drawTiledPixmap(
        2,
        3,
        5,
        7,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        2)
    #  void QPainter::drawTiledPixmap(const QRect &a0, const QPixmap &a1,
    #      const QPoint &a2)
    one.drawTiledPixmap(
        QRect(2, 3, 40, 30),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        QPoint(3, -4))
    other.drawTiledPixmap(
        QRect(-5, 10, 25, 15),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        QPoint(-7, 5))
    one.drawTiledPixmap(
        QRect(2, 3, 40, 30),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))

  def test_draw_picture(self) -> None:
    """What 'drawPicture' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawPicture(const QPointF &p, const QPicture &picture)
    one.drawPicture(QPointF(1.5, -2.0), QPicture())
    other.drawPicture(QPointF(-0.75, 3.25), QPicture())
    #  void QPainter::drawPicture(int x, int y, const QPicture &picture)
    one.drawPicture(2, 3, QPicture())
    other.drawPicture(3, 5, QPicture())
    #  void QPainter::drawPicture(const QPoint &p, const QPicture &picture)
    one.drawPicture(QPoint(3, -4), QPicture())
    other.drawPicture(QPoint(-7, 5), QPicture())

  def test_draw_pixmap(self) -> None:
    """What 'drawPixmap' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawPixmap(const QRectF &targetRect, const QPixmap
    #      &pixmap, const QRectF &sourceRect)
    one.drawPixmap(
        QRectF(1.5, 2.0, 40.0, 30.5),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        QRectF(-5.25, 10.0, 25.0, 15.0))
    other.drawPixmap(
        QRectF(-5.25, 10.0, 25.0, 15.0),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        QRectF(20.0, 8.5, 12.25, 60.0))
    #  void QPainter::drawPixmap(const QRect &targetRect, const QPixmap
    #      &pixmap, const QRect &sourceRect)
    one.drawPixmap(
        QRect(2, 3, 40, 30),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        QRect(-5, 10, 25, 15))
    other.drawPixmap(
        QRect(-5, 10, 25, 15),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        QRect(20, 8, 12, 60))
    #  void QPainter::drawPixmap(int x, int y, int w, int h, const QPixmap
    #      &pm, int sx, int sy, int sw, int sh)
    one.drawPixmap(
        2,
        3,
        5,
        7,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        2,
        3,
        5,
        7)
    other.drawPixmap(
        3,
        5,
        7,
        2,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        3,
        5,
        7,
        2)
    #  void QPainter::drawPixmap(int x, int y, const QPixmap &pm, int sx, int
    #      sy, int sw, int sh)
    one.drawPixmap(
        2,
        3,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        5,
        7,
        2,
        3)
    other.drawPixmap(
        3,
        5,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        7,
        2,
        3,
        5)
    #  void QPainter::drawPixmap(const QPointF &p, const QPixmap &pm, const
    #      QRectF &sr)
    one.drawPixmap(
        QPointF(1.5, -2.0),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        QRectF(1.5, 2.0, 40.0, 30.5))
    other.drawPixmap(
        QPointF(-0.75, 3.25),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        QRectF(-5.25, 10.0, 25.0, 15.0))
    #  void QPainter::drawPixmap(const QPoint &p, const QPixmap &pm, const
    #      QRect &sr)
    one.drawPixmap(
        QPoint(3, -4),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        QRect(2, 3, 40, 30))
    other.drawPixmap(
        QPoint(-7, 5),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        QRect(-5, 10, 25, 15))
    #  void QPainter::drawPixmap(const QPointF &p, const QPixmap &pm)
    one.drawPixmap(
        QPointF(1.5, -2.0),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    other.drawPixmap(
        QPointF(-0.75, 3.25),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))
    #  void QPainter::drawPixmap(const QPoint &p, const QPixmap &pm)
    one.drawPixmap(
        QPoint(3, -4),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    other.drawPixmap(
        QPoint(-7, 5),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))
    #  void QPainter::drawPixmap(int x, int y, const QPixmap &pm)
    one.drawPixmap(
        2,
        3,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    other.drawPixmap(
        3,
        5,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))
    #  void QPainter::drawPixmap(const QRect &r, const QPixmap &pm)
    one.drawPixmap(
        QRect(2, 3, 40, 30),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    other.drawPixmap(
        QRect(-5, 10, 25, 15),
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))
    #  void QPainter::drawPixmap(int x, int y, int w, int h, const QPixmap
    #      &pm)
    one.drawPixmap(
        2,
        3,
        5,
        7,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    other.drawPixmap(
        3,
        5,
        7,
        2,
        QPixmap.fromImage(
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))

  def test_draw_image(self) -> None:
    """What 'drawImage' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawImage(const QRectF &targetRect, const QImage
    #      &image, const QRectF &sourceRect, Qt::ImageConversionFlags flags)
    one.drawImage(
        QRectF(1.5, 2.0, 40.0, 30.5),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        QRectF(-5.25, 10.0, 25.0, 15.0),
        Qt.ImageConversionFlags.ColorMode_Mask)
    other.drawImage(
        QRectF(-5.25, 10.0, 25.0, 15.0),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),
        QRectF(20.0, 8.5, 12.25, 60.0),
        Qt.ImageConversionFlags.NoFormatConversion)
    one.drawImage(
        QRectF(1.5, 2.0, 40.0, 30.5),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        QRectF(-5.25, 10.0, 25.0, 15.0))
    #  void QPainter::drawImage(const QRect &targetRect, const QImage &image,
    #      const QRect &sourceRect, Qt::ImageConversionFlags flags)
    one.drawImage(
        QRect(2, 3, 40, 30),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        QRect(-5, 10, 25, 15),
        Qt.ImageConversionFlags.ColorMode_Mask)
    other.drawImage(
        QRect(-5, 10, 25, 15),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),
        QRect(20, 8, 12, 60),
        Qt.ImageConversionFlags.NoFormatConversion)
    one.drawImage(
        QRect(2, 3, 40, 30),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        QRect(-5, 10, 25, 15))
    #  void QPainter::drawImage(const QPointF &p, const QImage &image, const
    #      QRectF &sr, Qt::ImageConversionFlags flags)
    one.drawImage(
        QPointF(1.5, -2.0),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        QRectF(1.5, 2.0, 40.0, 30.5),
        Qt.ImageConversionFlags.ColorMode_Mask)
    other.drawImage(
        QPointF(-0.75, 3.25),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),
        QRectF(-5.25, 10.0, 25.0, 15.0),
        Qt.ImageConversionFlags.NoFormatConversion)
    one.drawImage(
        QPointF(1.5, -2.0),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        QRectF(1.5, 2.0, 40.0, 30.5))
    #  void QPainter::drawImage(const QPoint &p, const QImage &image, const
    #      QRect &sr, Qt::ImageConversionFlags flags)
    one.drawImage(
        QPoint(3, -4),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        QRect(2, 3, 40, 30),
        Qt.ImageConversionFlags.ColorMode_Mask)
    other.drawImage(
        QPoint(-7, 5),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),
        QRect(-5, 10, 25, 15),
        Qt.ImageConversionFlags.NoFormatConversion)
    one.drawImage(
        QPoint(3, -4),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        QRect(2, 3, 40, 30))
    #  void QPainter::drawImage(const QRectF &r, const QImage &image)
    one.drawImage(
        QRectF(1.5, 2.0, 40.0, 30.5),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.drawImage(
        QRectF(-5.25, 10.0, 25.0, 15.0),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    #  void QPainter::drawImage(const QRect &r, const QImage &image)
    one.drawImage(
        QRect(2, 3, 40, 30),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.drawImage(
        QRect(-5, 10, 25, 15),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    #  void QPainter::drawImage(const QPointF &p, const QImage &image)
    one.drawImage(
        QPointF(1.5, -2.0),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.drawImage(
        QPointF(-0.75, 3.25),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    #  void QPainter::drawImage(const QPoint &p, const QImage &image)
    one.drawImage(
        QPoint(3, -4),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.drawImage(
        QPoint(-7, 5),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    #  void QPainter::drawImage(int x, int y, const QImage &image, int sx,
    #      int sy, int sw, int sh, Qt::ImageConversionFlags flags)
    one.drawImage(
        2,
        3,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        5,
        7,
        2,
        3,
        Qt.ImageConversionFlags.ColorMode_Mask)
    other.drawImage(
        3,
        5,
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')),
        7,
        2,
        3,
        5,
        Qt.ImageConversionFlags.NoFormatConversion)
    one.drawImage(
        2,
        3,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    one.drawImage(
        2,
        3,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        5)
    one.drawImage(
        2,
        3,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        5,
        7)
    one.drawImage(
        2,
        3,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        5,
        7,
        2)
    one.drawImage(
        2,
        3,
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')),
        5,
        7,
        2,
        3)

  def test_draw_glyph_run(self) -> None:
    """What 'drawGlyphRun' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawGlyphRun(const QPointF &position, const QGlyphRun
    #      &glyphRun)
    one.drawGlyphRun(QPointF(1.5, -2.0), QGlyphRun())
    other.drawGlyphRun(QPointF(-0.75, 3.25), QGlyphRun())

  def test_draw_static_text(self) -> None:
    """What 'drawStaticText' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawStaticText(const QPointF &topLeftPosition, const
    #      QStaticText &staticText)
    one.drawStaticText(QPointF(1.5, -2.0), QStaticText('Hello World'))
    other.drawStaticText(QPointF(-0.75, 3.25), QStaticText())
    #  void QPainter::drawStaticText(const QPoint &topLeftPosition, const
    #      QStaticText &staticText)
    one.drawStaticText(QPoint(3, -4), QStaticText('Hello World'))
    other.drawStaticText(QPoint(-7, 5), QStaticText())
    #  void QPainter::drawStaticText(int left, int top, const QStaticText
    #      &staticText)
    one.drawStaticText(2, 3, QStaticText('Hello World'))
    other.drawStaticText(3, 5, QStaticText())

  def test_draw_text(self) -> None:
    """What 'drawText' answers."""
    one, other = self.one, self.other
    #  void QPainter::drawText(const QPointF &p, const QString &s)
    one.drawText(QPointF(1.5, -2.0), 'Hello World')
    other.drawText(QPointF(-0.75, 3.25), 'abcdefgh')
    #  void QPainter::drawText(const QPoint &p, const QString &s)
    one.drawText(QPoint(3, -4), 'Hello World')
    other.drawText(QPoint(-7, 5), 'abcdefgh')
    #  void QPainter::drawText(int x, int y, const QString &s)
    one.drawText(2, 3, 'Hello World')
    other.drawText(3, 5, 'abcdefgh')
    #  void QPainter::drawText(const QPointF &p, const QString &str, int tf,
    #      int justificationPadding)
    one.drawText(QPointF(1.5, -2.0), 'Hello World', 2, 3)
    other.drawText(QPointF(-0.75, 3.25), 'abcdefgh', 3, 5)
    #  void QPainter::drawText(const QRectF &r, int flags, const QString
    #      &text, QRectF *br)
    br = QRectF(-5.25, 10.0, 25.0, 15.0)
    one.drawText(QRectF(1.5, 2.0, 40.0, 30.5), 2, 'Hello World', br)
    self.assertAnswer(br, QRectF(-5.25, 10.0, 25.0, 15.0))
    br = QRectF(20.0, 8.5, 12.25, 60.0)
    other.drawText(QRectF(-5.25, 10.0, 25.0, 15.0), 3, 'abcdefgh', br)
    self.assertAnswer(br, QRectF(20.0, 8.5, 12.25, 60.0))
    one.drawText(QRectF(1.5, 2.0, 40.0, 30.5), 2, 'Hello World')
    #  void QPainter::drawText(const QRect &r, int flags, const QString
    #      &text, QRect *br)
    br = QRect(-5, 10, 25, 15)
    one.drawText(QRect(2, 3, 40, 30), 2, 'Hello World', br)
    self.assertAnswer(br, QRect(-5, 10, 25, 15))
    br = QRect(20, 8, 12, 60)
    other.drawText(QRect(-5, 10, 25, 15), 3, 'abcdefgh', br)
    self.assertAnswer(br, QRect(20, 8, 12, 60))
    one.drawText(QRect(2, 3, 40, 30), 2, 'Hello World')
    #  void QPainter::drawText(int x, int y, int w, int h, int flags, const
    #      QString &text, QRect *br)
    br = QRect(2, 3, 40, 30)
    one.drawText(2, 3, 5, 7, 2, 'Hello World', br)
    self.assertAnswer(br, QRect(2, 3, 40, 30))
    br = QRect(-5, 10, 25, 15)
    other.drawText(3, 5, 7, 2, 3, 'abcdefgh', br)
    self.assertAnswer(br, QRect(-5, 10, 25, 15))
    one.drawText(2, 3, 5, 7, 2, 'Hello World')
    #  void QPainter::drawText(const QRectF &r, const QString &text, const
    #      QTextOption &o)
    one.drawText(
        QRectF(1.5, 2.0, 40.0, 30.5),
        'Hello World',
        QTextOption(Qt.AlignmentFlag.AlignRight))
    other.drawText(
        QRectF(-5.25, 10.0, 25.0, 15.0),
        'abcdefgh',
        QTextOption(Qt.AlignmentFlag.AlignHCenter))
    one.drawText(QRectF(1.5, 2.0, 40.0, 30.5), 'Hello World')

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other = self.one, self.other
    #  QRectF QPainter::boundingRect(const QRectF &rect, int flags, const
    #      QString &text)
    self.assertAnswer(
        one.boundingRect(QRectF(1.5, 2.0, 40.0, 30.5), 2, 'Hello World'),
        QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(
        other.boundingRect(QRectF(-5.25, 10.0, 25.0, 15.0), 3, 'abcdefgh'),
        QRectF(0.0, 0.0, 0.0, 0.0))
    #  QRect QPainter::boundingRect(const QRect &rect, int flags, const
    #      QString &text)
    self.assertAnswer(
        one.boundingRect(QRect(2, 3, 40, 30), 2, 'Hello World'),
        QRect(0, 0, 0, 0))
    self.assertAnswer(
        other.boundingRect(QRect(-5, 10, 25, 15), 3, 'abcdefgh'),
        QRect(0, 0, 0, 0))
    #  QRect QPainter::boundingRect(int x, int y, int w, int h, int flags,
    #      const QString &text)
    self.assertAnswer(
        one.boundingRect(2, 3, 5, 7, 2, 'Hello World'), QRect(0, 0, 0, 0))
    self.assertAnswer(
        other.boundingRect(3, 5, 7, 2, 3, 'abcdefgh'), QRect(0, 0, 0, 0))
    #  QRectF QPainter::boundingRect(const QRectF &rect, const QString &text,
    #      const QTextOption &o)
    self.assertAnswer(
        one.boundingRect(
            QRectF(1.5, 2.0, 40.0, 30.5),
            'Hello World',
            QTextOption(Qt.AlignmentFlag.AlignRight)),
        QRectF(1.5, 2.0, 0.0, 0.0))
    self.assertAnswer(
        other.boundingRect(
            QRectF(-5.25, 10.0, 25.0, 15.0),
            'abcdefgh',
            QTextOption(Qt.AlignmentFlag.AlignHCenter)),
        QRectF(-5.25, 10.0, 0.0, 0.0))
    self.assertAnswer(
        one.boundingRect(QRectF(1.5, 2.0, 40.0, 30.5), 'Hello World'),
        QRectF(1.5, 2.0, 0.0, 0.0))

  def test_fill_rect(self) -> None:
    """What 'fillRect' answers."""
    one, other = self.one, self.other
    #  void QPainter::fillRect(const QRectF &a0, const QBrush &a1)
    one.fillRect(QRectF(1.5, 2.0, 40.0, 30.5), QBrush(QColor(12, 34, 56)))
    other.fillRect(
        QRectF(-5.25, 10.0, 25.0, 15.0),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    #  void QPainter::fillRect(int x, int y, int w, int h, const QBrush &a4)
    one.fillRect(2, 3, 5, 7, QBrush(QColor(12, 34, 56)))
    other.fillRect(
        3,
        5,
        7,
        2,
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    #  void QPainter::fillRect(const QRect &a0, const QBrush &a1)
    one.fillRect(QRect(2, 3, 40, 30), QBrush(QColor(12, 34, 56)))
    other.fillRect(
        QRect(-5, 10, 25, 15),
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    #  void QPainter::fillRect(const QRectF &a0, const QColor &color)
    one.fillRect(QRectF(1.5, 2.0, 40.0, 30.5), QColor(12, 34, 56))
    other.fillRect(
        QRectF(-5.25, 10.0, 25.0, 15.0), QColor(200, 100, 50, 128))
    #  void QPainter::fillRect(int x, int y, int w, int h, const QColor
    #      &color)
    one.fillRect(2, 3, 5, 7, QColor(12, 34, 56))
    other.fillRect(3, 5, 7, 2, QColor(200, 100, 50, 128))
    #  void QPainter::fillRect(const QRect &a0, const QColor &color)
    one.fillRect(QRect(2, 3, 40, 30), QColor(12, 34, 56))
    other.fillRect(QRect(-5, 10, 25, 15), QColor(200, 100, 50, 128))
    #  void QPainter::fillRect(int x, int y, int w, int h, Qt::GlobalColor c)
    one.fillRect(2, 3, 5, 7, Qt.GlobalColor.color1)
    other.fillRect(3, 5, 7, 2, Qt.GlobalColor.transparent)
    #  void QPainter::fillRect(const QRect &r, Qt::GlobalColor c)
    one.fillRect(QRect(2, 3, 40, 30), Qt.GlobalColor.color1)
    other.fillRect(QRect(-5, 10, 25, 15), Qt.GlobalColor.transparent)
    #  void QPainter::fillRect(const QRectF &r, Qt::GlobalColor c)
    one.fillRect(QRectF(1.5, 2.0, 40.0, 30.5), Qt.GlobalColor.color1)
    other.fillRect(
        QRectF(-5.25, 10.0, 25.0, 15.0), Qt.GlobalColor.transparent)
    #  void QPainter::fillRect(int x, int y, int w, int h, Qt::BrushStyle
    #      style)
    one.fillRect(2, 3, 5, 7, Qt.BrushStyle.SolidPattern)
    other.fillRect(3, 5, 7, 2, Qt.BrushStyle.TexturePattern)
    #  void QPainter::fillRect(const QRect &r, Qt::BrushStyle style)
    one.fillRect(QRect(2, 3, 40, 30), Qt.BrushStyle.SolidPattern)
    other.fillRect(QRect(-5, 10, 25, 15), Qt.BrushStyle.TexturePattern)
    #  void QPainter::fillRect(const QRectF &r, Qt::BrushStyle style)
    one.fillRect(QRectF(1.5, 2.0, 40.0, 30.5), Qt.BrushStyle.SolidPattern)
    other.fillRect(
        QRectF(-5.25, 10.0, 25.0, 15.0), Qt.BrushStyle.TexturePattern)
    #  void QPainter::fillRect(int x, int y, int w, int h, QGradient::Preset
    #      preset)
    one.fillRect(2, 3, 5, 7, QGradient.Preset.WarmFlame)
    other.fillRect(3, 5, 7, 2, QGradient.Preset.PerfectBlue)
    #  void QPainter::fillRect(const QRect &r, QGradient::Preset preset)
    one.fillRect(QRect(2, 3, 40, 30), QGradient.Preset.WarmFlame)
    other.fillRect(QRect(-5, 10, 25, 15), QGradient.Preset.PerfectBlue)
    #  void QPainter::fillRect(const QRectF &r, QGradient::Preset preset)
    one.fillRect(QRectF(1.5, 2.0, 40.0, 30.5), QGradient.Preset.WarmFlame)
    other.fillRect(
        QRectF(-5.25, 10.0, 25.0, 15.0), QGradient.Preset.PerfectBlue)

  def test_erase_rect(self) -> None:
    """What 'eraseRect' answers."""
    one, other = self.one, self.other
    #  void QPainter::eraseRect(const QRectF &a0)
    one.eraseRect(QRectF(1.5, 2.0, 40.0, 30.5))
    other.eraseRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    #  void QPainter::eraseRect(int x, int y, int w, int h)
    one.eraseRect(2, 3, 5, 7)
    other.eraseRect(3, 5, 7, 2)
    #  void QPainter::eraseRect(const QRect &a0)
    one.eraseRect(QRect(2, 3, 40, 30))
    other.eraseRect(QRect(-5, 10, 25, 15))

  def test_begin_native_painting(self) -> None:
    """What 'beginNativePainting' answers."""
    one, other = self.one, self.other
    #  void QPainter::beginNativePainting()
    one.beginNativePainting()
    other.beginNativePainting()

  def test_end_native_painting(self) -> None:
    """What 'endNativePainting' answers."""
    one, other = self.one, self.other
    #  void QPainter::endNativePainting()
    one.endNativePainting()
    other.endNativePainting()
