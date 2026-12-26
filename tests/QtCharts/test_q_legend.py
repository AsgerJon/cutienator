"""
TestQLegend asks each function of QLegend what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAreaSeries, QChart, QLegend
from cutienator.QtCore import QRectF, QSizeF, Qt
from cutienator.QtGui import QBrush, QColor, QFont, QHideEvent, QPainter
from cutienator.QtGui import QPen, QPixmap, QShowEvent
from cutienator.QtWidgets import QApplication, QStyleOptionGraphicsItem
from cutienator.QtWidgets import QWidget

from tests.charon_test import CharonTest


class TestQLegend(CharonTest):
  """The functions of QLegend."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QChart()
    otherHolder = self.otherHolder = QChart()
    self.one = oneHolder.legend()
    self.other = otherHolder.legend()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QLegend::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QLegend.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QLegend.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLegend.tr('Hello World'), 'Hello World')
    self.assertAnswer(QLegend.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QLegend::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_pen(self) -> None:
    """What 'pen' answers."""
    one, other = self.one, self.other
    #  QPen QLegend::pen() const
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(214, 214, 214, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(214, 214, 214, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_label_brush(self) -> None:
    """What 'labelBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QLegend::labelBrush() const
    self.assertAnswer(
        one.labelBrush(), QBrush(QColor(64, 64, 68, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.labelBrush(),
        QBrush(QColor(64, 64, 68, 255), Qt.BrushStyle(1)))

  def test_label_color(self) -> None:
    """What 'labelColor' answers."""
    one, other = self.one, self.other
    #  QColor QLegend::labelColor() const
    self.assertAnswer(one.labelColor(), QColor(64, 64, 68, 255))
    self.assertAnswer(other.labelColor(), QColor(64, 64, 68, 255))

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QLegend::alignment() const
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignTop)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignTop)

  def test_is_background_visible(self) -> None:
    """What 'isBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  bool QLegend::isBackgroundVisible() const
    self.assertAnswer(one.isBackgroundVisible(), False)
    self.assertAnswer(other.isBackgroundVisible(), False)

  def test_markers(self) -> None:
    """What 'markers' answers."""
    one, other = self.one, self.other
    #  QList<QLegendMarker *> QLegend::markers(QAbstractSeries *series) const
    series = QAreaSeries()
    self.assertEqual(len(one.markers(series)), 0)
    series2 = QAreaSeries()
    self.assertEqual(len(other.markers(series2)), 0)
    self.assertEqual(len(one.markers()), 0)

  def test_show_tool_tips(self) -> None:
    """What 'showToolTips' answers."""
    one, other = self.one, self.other
    #  bool QLegend::showToolTips() const
    self.assertAnswer(one.showToolTips(), False)
    self.assertAnswer(other.showToolTips(), False)

  def test_is_interactive(self) -> None:
    """What 'isInteractive' answers."""
    one, other = self.one, self.other
    #  bool QLegend::isInteractive() const
    self.assertAnswer(one.isInteractive(), False)
    self.assertAnswer(other.isInteractive(), False)

  def test_marker_shape(self) -> None:
    """What 'markerShape' answers."""
    one, other = self.one, self.other
    #  MarkerShape QLegend::markerShape() const
    self.assertAnswer(
        one.markerShape(), QLegend.MarkerShape.MarkerShapeRectangle)
    self.assertAnswer(
        other.markerShape(), QLegend.MarkerShape.MarkerShapeRectangle)

  def test_set_brush(self) -> None:
    """What 'setBrush' answers."""
    one, other = self.one, self.other
    #  void QLegend::setBrush(const QBrush &brush)
    one.setBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.brush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setBrush(QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.brush(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QLegend::setColor(QColor color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.brush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.brush(), QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))

  def test_set_pen(self) -> None:
    """What 'setPen' answers."""
    one, other = self.one, self.other
    #  void QLegend::setPen(const QPen &pen)
    one.setPen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setPen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_border_color(self) -> None:
    """What 'setBorderColor' answers."""
    one, other = self.one, self.other
    #  void QLegend::setBorderColor(QColor color)
    one.setBorderColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setBorderColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_font(self) -> None:
    """What 'setFont' answers."""
    one, other = self.one, self.other
    #  void QLegend::setFont(const QFont &font)
    one.setFont(QFont('Hello World', 12))
    self.assertAnswer(one.font(), QFont('Hello World', 12, 400, False))
    other.setFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.font(), QFont('abcdefgh', 9, 75, False))

  def test_set_label_brush(self) -> None:
    """What 'setLabelBrush' answers."""
    one, other = self.one, self.other
    #  void QLegend::setLabelBrush(const QBrush &brush)
    one.setLabelBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.labelBrush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(one.labelColor(), QColor(12, 34, 56, 255))
    other.setLabelBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.labelBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(other.labelColor(), QColor(200, 100, 50, 255))

  def test_set_label_color(self) -> None:
    """What 'setLabelColor' answers."""
    one, other = self.one, self.other
    #  void QLegend::setLabelColor(QColor color)
    one.setLabelColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.labelBrush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(one.labelColor(), QColor(12, 34, 56, 255))
    other.setLabelColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.labelBrush(),
        QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))
    self.assertAnswer(other.labelColor(), QColor(200, 100, 50, 128))

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QLegend::setAlignment(Qt::Alignment alignment)
    one.setAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    other.setAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignCenter)

  def test_set_background_visible(self) -> None:
    """What 'setBackgroundVisible' answers."""
    one, other = self.one, self.other
    #  void QLegend::setBackgroundVisible(bool visible)
    one.setBackgroundVisible(True)
    self.assertAnswer(one.isBackgroundVisible(), True)
    other.setBackgroundVisible(False)
    one.setBackgroundVisible()

  def test_set_reverse_markers(self) -> None:
    """What 'setReverseMarkers' answers."""
    one, other = self.one, self.other
    #  void QLegend::setReverseMarkers(bool reverseMarkers)
    one.setReverseMarkers(True)
    other.setReverseMarkers(False)
    one.setReverseMarkers()

  def test_set_show_tool_tips(self) -> None:
    """What 'setShowToolTips' answers."""
    one, other = self.one, self.other
    #  void QLegend::setShowToolTips(bool show)
    one.setShowToolTips(True)
    self.assertAnswer(one.showToolTips(), True)
    other.setShowToolTips(False)

  def test_set_interactive(self) -> None:
    """What 'setInteractive' answers."""
    one, other = self.one, self.other
    #  void QLegend::setInteractive(bool interactive)
    one.setInteractive(True)
    self.assertAnswer(one.isInteractive(), True)
    other.setInteractive(False)

  def test_set_marker_shape(self) -> None:
    """What 'setMarkerShape' answers."""
    one, other = self.one, self.other
    #  void QLegend::setMarkerShape(MarkerShape shape)
    one.setMarkerShape(QLegend.MarkerShape.MarkerShapeRectangle)
    other.setMarkerShape(QLegend.MarkerShape.MarkerShapePentagon)
    self.assertAnswer(
        other.markerShape(), QLegend.MarkerShape.MarkerShapePentagon)

  def test_paint(self) -> None:
    """What 'paint' answers."""
    one, other = self.one, self.other
    #  void QLegend::paint(QPainter *painter, const QStyleOptionGraphicsItem
    #      *option, QWidget *widget)
    painter = QPainter(QPixmap(40, 30))
    widget = QWidget()
    one.paint(painter, QStyleOptionGraphicsItem(), widget)
    painter2 = QPainter(QPixmap(40, 30))
    widget2 = QWidget()
    other.paint(painter2, QStyleOptionGraphicsItem(), widget2)
    painter3 = QPainter(QPixmap(40, 30))
    one.paint(painter3, QStyleOptionGraphicsItem())

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QLegend::color()
    self.assertAnswer(one.color(), QColor())
    self.assertAnswer(other.color(), QColor())

  def test_border_color(self) -> None:
    """What 'borderColor' answers."""
    one, other = self.one, self.other
    #  QColor QLegend::borderColor()
    self.assertAnswer(one.borderColor(), QColor(214, 214, 214, 255))
    self.assertAnswer(other.borderColor(), QColor(214, 214, 214, 255))

  def test_detach_from_chart(self) -> None:
    """What 'detachFromChart' answers."""
    one, other = self.one, self.other
    #  void QLegend::detachFromChart()
    one.detachFromChart()
    self.assertAnswer(one.size(), QSizeF(18.0, 18.0))
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(
        one.windowFrameGeometry(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(one.windowFrameRect(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(one.boundingRect(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(one.sceneBoundingRect(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(one.geometry(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(one.contentsRect(), QRectF(0.0, 0.0, 18.0, 18.0))
    other.detachFromChart()
    self.assertAnswer(other.size(), QSizeF(18.0, 18.0))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(
        other.windowFrameGeometry(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(other.windowFrameRect(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(other.geometry(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 18.0, 18.0))

  def test_attach_to_chart(self) -> None:
    """What 'attachToChart' answers."""
    one, other = self.one, self.other
    #  void QLegend::attachToChart()
    one.attachToChart()
    other.attachToChart()

  def test_is_attached_to_chart(self) -> None:
    """What 'isAttachedToChart' answers."""
    one, other = self.one, self.other
    #  bool QLegend::isAttachedToChart()
    self.assertAnswer(one.isAttachedToChart(), True)
    self.assertAnswer(other.isAttachedToChart(), True)

  def test_reverse_markers(self) -> None:
    """What 'reverseMarkers' answers."""
    one, other = self.one, self.other
    #  bool QLegend::reverseMarkers()
    self.assertAnswer(one.reverseMarkers(), False)
    self.assertAnswer(other.reverseMarkers(), False)

  def test_hide_event(self) -> None:
    """What 'hideEvent' answers."""
    one, other = self.one, self.other
    #  void QLegend::hideEvent(QHideEvent *event)
    event = QHideEvent()
    one.hideEvent(event)
    event = QHideEvent()
    other.hideEvent(event)

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void QLegend::showEvent(QShowEvent *event)
    event = QShowEvent()
    one.showEvent(event)
    event = QShowEvent()
    other.showEvent(event)

  def test_background_visible_changed(self) -> None:
    """What 'backgroundVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QLegend::backgroundVisibleChanged(bool visible)
    self.assertEmits(one.backgroundVisibleChanged, (True,), (True,))
    self.assertEmits(other.backgroundVisibleChanged, (False,), (False,))

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void QLegend::colorChanged(QColor color)
    self.assertEmits(
        one.colorChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_border_color_changed(self) -> None:
    """What 'borderColorChanged' answers."""
    one, other = self.one, self.other
    #  void QLegend::borderColorChanged(QColor color)
    self.assertEmits(
        one.borderColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.borderColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_font_changed(self) -> None:
    """What 'fontChanged' answers."""
    one, other = self.one, self.other
    #  void QLegend::fontChanged(QFont font)
    self.assertEmits(
        one.fontChanged,
        (QFont('Hello World', 12),),
        (QFont('Hello World', 12, 400, False),))
    self.assertEmits(
        other.fontChanged,
        (QFont('abcdefgh', 9, 75),),
        (QFont('abcdefgh', 9, 75, False),))

  def test_label_color_changed(self) -> None:
    """What 'labelColorChanged' answers."""
    one, other = self.one, self.other
    #  void QLegend::labelColorChanged(QColor color)
    self.assertEmits(
        one.labelColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.labelColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_reverse_markers_changed(self) -> None:
    """What 'reverseMarkersChanged' answers."""
    one, other = self.one, self.other
    #  void QLegend::reverseMarkersChanged(bool reverseMarkers)
    self.assertEmits(one.reverseMarkersChanged, (True,), (True,))
    self.assertEmits(other.reverseMarkersChanged, (False,), (False,))

  def test_show_tool_tips_changed(self) -> None:
    """What 'showToolTipsChanged' answers."""
    one, other = self.one, self.other
    #  void QLegend::showToolTipsChanged(bool showToolTips)
    self.assertEmits(one.showToolTipsChanged, (True,), (True,))
    self.assertEmits(other.showToolTipsChanged, (False,), (False,))

  def test_marker_shape_changed(self) -> None:
    """What 'markerShapeChanged' answers."""
    one, other = self.one, self.other
    #  void QLegend::markerShapeChanged(MarkerShape shape)
    self.assertEmits(
        one.markerShapeChanged,
        (QLegend.MarkerShape.MarkerShapeRectangle,),
        (QLegend.MarkerShape.MarkerShapeRectangle,))
    self.assertEmits(
        other.markerShapeChanged,
        (QLegend.MarkerShape.MarkerShapePentagon,),
        (QLegend.MarkerShape.MarkerShapePentagon,))

  def test_attached_to_chart_changed(self) -> None:
    """What 'attachedToChartChanged' answers."""
    one, other = self.one, self.other
    #  void QLegend::attachedToChartChanged(bool attachedToChart)
    self.assertEmits(one.attachedToChartChanged, (True,), (True,))
    self.assertEmits(other.attachedToChartChanged, (False,), (False,))
    self.assertAnswer(other.size(), QSizeF(18.0, 18.0))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(
        other.windowFrameGeometry(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(other.windowFrameRect(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(
        other.sceneBoundingRect(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(other.geometry(), QRectF(0.0, 0.0, 18.0, 18.0))
    self.assertAnswer(other.contentsRect(), QRectF(0.0, 0.0, 18.0, 18.0))

  def test_interactive_changed(self) -> None:
    """What 'interactiveChanged' answers."""
    one, other = self.one, self.other
    #  void QLegend::interactiveChanged(bool interactive)
    self.assertEmits(one.interactiveChanged, (True,), (True,))
    self.assertEmits(other.interactiveChanged, (False,), (False,))
    self.assertAnswer(other.acceptHoverEvents(), False)
