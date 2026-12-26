"""
TestQAbstractAxis asks each function of QAbstractAxis what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractAxis, QBarCategoryAxis
from cutienator.QtCore import Qt
from cutienator.QtGui import QBrush, QColor, QFont, QPen
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQAbstractAxis(CharonTest):
  """The functions of QAbstractAxis."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBarCategoryAxis()
    self.other = QBarCategoryAxis()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractAxis::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractAxis.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractAxis.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractAxis.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractAxis.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractAxis::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  AxisType QAbstractAxis::type() const
    self.assertAnswer(one.type(), QAbstractAxis.AxisType.AxisTypeBarCategory)
    self.assertAnswer(
        other.type(), QAbstractAxis.AxisType.AxisTypeBarCategory)

  def test_is_visible(self) -> None:
    """What 'isVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::isVisible() const
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(other.isVisible(), True)

  def test_is_line_visible(self) -> None:
    """What 'isLineVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::isLineVisible() const
    self.assertAnswer(one.isLineVisible(), True)
    self.assertAnswer(other.isLineVisible(), True)

  def test_line_pen(self) -> None:
    """What 'linePen' answers."""
    one, other = self.one, self.other
    #  QPen QAbstractAxis::linePen() const
    self.assertAnswer(
        one.linePen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.linePen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_line_pen_color(self) -> None:
    """What 'linePenColor' answers."""
    one, other = self.one, self.other
    #  QColor QAbstractAxis::linePenColor() const
    self.assertAnswer(one.linePenColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.linePenColor(), QColor(0, 0, 0, 255))

  def test_is_grid_line_visible(self) -> None:
    """What 'isGridLineVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::isGridLineVisible() const
    self.assertAnswer(one.isGridLineVisible(), True)
    self.assertAnswer(other.isGridLineVisible(), True)

  def test_grid_line_pen(self) -> None:
    """What 'gridLinePen' answers."""
    one, other = self.one, self.other
    #  QPen QAbstractAxis::gridLinePen() const
    self.assertAnswer(
        one.gridLinePen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.gridLinePen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_is_minor_grid_line_visible(self) -> None:
    """What 'isMinorGridLineVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::isMinorGridLineVisible() const
    self.assertAnswer(one.isMinorGridLineVisible(), True)
    self.assertAnswer(other.isMinorGridLineVisible(), True)

  def test_minor_grid_line_pen(self) -> None:
    """What 'minorGridLinePen' answers."""
    one, other = self.one, self.other
    #  QPen QAbstractAxis::minorGridLinePen() const
    self.assertAnswer(
        one.minorGridLinePen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.minorGridLinePen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_labels_visible(self) -> None:
    """What 'labelsVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::labelsVisible() const
    self.assertAnswer(one.labelsVisible(), True)
    self.assertAnswer(other.labelsVisible(), True)

  def test_labels_brush(self) -> None:
    """What 'labelsBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QAbstractAxis::labelsBrush() const
    self.assertAnswer(
        one.labelsBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.labelsBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_labels_angle(self) -> None:
    """What 'labelsAngle' answers."""
    one, other = self.one, self.other
    #  int QAbstractAxis::labelsAngle() const
    self.assertAnswer(one.labelsAngle(), 0)
    self.assertAnswer(other.labelsAngle(), 0)

  def test_labels_color(self) -> None:
    """What 'labelsColor' answers."""
    one, other = self.one, self.other
    #  QColor QAbstractAxis::labelsColor() const
    self.assertAnswer(one.labelsColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.labelsColor(), QColor(0, 0, 0, 255))

  def test_is_title_visible(self) -> None:
    """What 'isTitleVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::isTitleVisible() const
    self.assertAnswer(one.isTitleVisible(), True)
    self.assertAnswer(other.isTitleVisible(), True)

  def test_title_brush(self) -> None:
    """What 'titleBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QAbstractAxis::titleBrush() const
    self.assertAnswer(
        one.titleBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.titleBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_title_text(self) -> None:
    """What 'titleText' answers."""
    one, other = self.one, self.other
    #  QString QAbstractAxis::titleText() const
    self.assertAnswer(one.titleText(), '')
    self.assertAnswer(other.titleText(), '')

  def test_shades_visible(self) -> None:
    """What 'shadesVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::shadesVisible() const
    self.assertAnswer(one.shadesVisible(), False)
    self.assertAnswer(other.shadesVisible(), False)

  def test_shades_pen(self) -> None:
    """What 'shadesPen' answers."""
    one, other = self.one, self.other
    #  QPen QAbstractAxis::shadesPen() const
    self.assertAnswer(
        one.shadesPen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.shadesPen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_shades_brush(self) -> None:
    """What 'shadesBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QAbstractAxis::shadesBrush() const
    self.assertAnswer(
        one.shadesBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))
    self.assertAnswer(
        other.shadesBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)))

  def test_shades_color(self) -> None:
    """What 'shadesColor' answers."""
    one, other = self.one, self.other
    #  QColor QAbstractAxis::shadesColor() const
    self.assertAnswer(one.shadesColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.shadesColor(), QColor(0, 0, 0, 255))

  def test_shades_border_color(self) -> None:
    """What 'shadesBorderColor' answers."""
    one, other = self.one, self.other
    #  QColor QAbstractAxis::shadesBorderColor() const
    self.assertAnswer(one.shadesBorderColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.shadesBorderColor(), QColor(0, 0, 0, 255))

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QAbstractAxis::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation(0))
    self.assertAnswer(other.orientation(), Qt.Orientation(0))

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QAbstractAxis::alignment() const
    self.assertAnswer(one.alignment(), Qt.Alignment(0))
    self.assertAnswer(other.alignment(), Qt.Alignment(0))

  def test_is_reverse(self) -> None:
    """What 'isReverse' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::isReverse() const
    self.assertAnswer(one.isReverse(), False)
    self.assertAnswer(other.isReverse(), False)

  def test_labels_editable(self) -> None:
    """What 'labelsEditable' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::labelsEditable() const
    self.assertAnswer(one.labelsEditable(), False)
    self.assertAnswer(other.labelsEditable(), False)

  def test_labels_truncated(self) -> None:
    """What 'labelsTruncated' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::labelsTruncated() const
    self.assertAnswer(one.labelsTruncated(), False)
    self.assertAnswer(other.labelsTruncated(), False)

  def test_truncate_labels(self) -> None:
    """What 'truncateLabels' answers."""
    one, other = self.one, self.other
    #  bool QAbstractAxis::truncateLabels() const
    self.assertAnswer(one.truncateLabels(), True)
    self.assertAnswer(other.truncateLabels(), True)

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setVisible(bool visible)
    one.setVisible(True)
    other.setVisible(False)
    self.assertAnswer(other.isVisible(), False)
    one.setVisible()

  def test_set_line_visible(self) -> None:
    """What 'setLineVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setLineVisible(bool visible)
    one.setLineVisible(True)
    other.setLineVisible(False)
    self.assertAnswer(other.isLineVisible(), False)
    one.setLineVisible()

  def test_set_line_pen(self) -> None:
    """What 'setLinePen' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setLinePen(const QPen &pen)
    one.setLinePen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(
        one.linePen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(one.linePenColor(), QColor(12, 34, 56, 255))
    other.setLinePen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(
        other.linePen(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(other.linePenColor(), QColor(200, 100, 50, 255))

  def test_set_line_pen_color(self) -> None:
    """What 'setLinePenColor' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setLinePenColor(QColor color)
    one.setLinePenColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.linePen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(one.linePenColor(), QColor(12, 34, 56, 255))
    other.setLinePenColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.linePen(),
        QPen(
            QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(other.linePenColor(), QColor(200, 100, 50, 128))

  def test_set_grid_line_visible(self) -> None:
    """What 'setGridLineVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setGridLineVisible(bool visible)
    one.setGridLineVisible(True)
    other.setGridLineVisible(False)
    self.assertAnswer(other.isGridLineVisible(), False)
    one.setGridLineVisible()

  def test_set_grid_line_pen(self) -> None:
    """What 'setGridLinePen' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setGridLinePen(const QPen &pen)
    one.setGridLinePen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(
        one.gridLinePen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setGridLinePen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(
        other.gridLinePen(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_minor_grid_line_visible(self) -> None:
    """What 'setMinorGridLineVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setMinorGridLineVisible(bool visible)
    one.setMinorGridLineVisible(True)
    other.setMinorGridLineVisible(False)
    self.assertAnswer(other.isMinorGridLineVisible(), False)
    one.setMinorGridLineVisible()

  def test_set_minor_grid_line_pen(self) -> None:
    """What 'setMinorGridLinePen' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setMinorGridLinePen(const QPen &pen)
    one.setMinorGridLinePen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(
        one.minorGridLinePen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setMinorGridLinePen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(
        other.minorGridLinePen(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_grid_line_color(self) -> None:
    """What 'setGridLineColor' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setGridLineColor(const QColor &color)
    one.setGridLineColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.gridLinePen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setGridLineColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.gridLinePen(),
        QPen(
            QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_minor_grid_line_color(self) -> None:
    """What 'setMinorGridLineColor' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setMinorGridLineColor(const QColor &color)
    one.setMinorGridLineColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.minorGridLinePen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setMinorGridLineColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.minorGridLinePen(),
        QPen(
            QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_labels_visible(self) -> None:
    """What 'setLabelsVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setLabelsVisible(bool visible)
    one.setLabelsVisible(True)
    other.setLabelsVisible(False)
    self.assertAnswer(other.labelsVisible(), False)
    one.setLabelsVisible()

  def test_set_labels_brush(self) -> None:
    """What 'setLabelsBrush' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setLabelsBrush(const QBrush &brush)
    one.setLabelsBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.labelsBrush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(one.labelsColor(), QColor(12, 34, 56, 255))
    other.setLabelsBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.labelsBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(other.labelsColor(), QColor(200, 100, 50, 255))

  def test_set_labels_font(self) -> None:
    """What 'setLabelsFont' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setLabelsFont(const QFont &font)
    one.setLabelsFont(QFont('Hello World', 12))
    self.assertAnswer(one.labelsFont(), QFont('Hello World', 12, 400, False))
    other.setLabelsFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.labelsFont(), QFont('abcdefgh', 9, 75, False))

  def test_set_labels_angle(self) -> None:
    """What 'setLabelsAngle' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setLabelsAngle(int angle)
    one.setLabelsAngle(2)
    self.assertAnswer(one.labelsAngle(), 2)
    other.setLabelsAngle(3)
    self.assertAnswer(other.labelsAngle(), 3)

  def test_set_labels_color(self) -> None:
    """What 'setLabelsColor' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setLabelsColor(QColor color)
    one.setLabelsColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.labelsBrush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(0)))
    self.assertAnswer(one.labelsColor(), QColor(12, 34, 56, 255))
    other.setLabelsColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.labelsBrush(),
        QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(0)))
    self.assertAnswer(other.labelsColor(), QColor(200, 100, 50, 128))

  def test_set_title_visible(self) -> None:
    """What 'setTitleVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setTitleVisible(bool visible)
    one.setTitleVisible(True)
    other.setTitleVisible(False)
    self.assertAnswer(other.isTitleVisible(), False)
    one.setTitleVisible()

  def test_set_title_brush(self) -> None:
    """What 'setTitleBrush' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setTitleBrush(const QBrush &brush)
    one.setTitleBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.titleBrush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setTitleBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.titleBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_title_font(self) -> None:
    """What 'setTitleFont' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setTitleFont(const QFont &font)
    one.setTitleFont(QFont('Hello World', 12))
    self.assertAnswer(one.titleFont(), QFont('Hello World', 12, 400, False))
    other.setTitleFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.titleFont(), QFont('abcdefgh', 9, 75, False))

  def test_set_title_text(self) -> None:
    """What 'setTitleText' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setTitleText(const QString &title)
    one.setTitleText('Hello World')
    self.assertAnswer(one.titleText(), 'Hello World')
    other.setTitleText('abcdefgh')
    self.assertAnswer(other.titleText(), 'abcdefgh')

  def test_set_shades_visible(self) -> None:
    """What 'setShadesVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setShadesVisible(bool visible)
    one.setShadesVisible(True)
    self.assertAnswer(one.shadesVisible(), True)
    other.setShadesVisible(False)
    one.setShadesVisible()

  def test_set_shades_pen(self) -> None:
    """What 'setShadesPen' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setShadesPen(const QPen &pen)
    one.setShadesPen(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.assertAnswer(
        one.shadesPen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            2.5,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(one.shadesBorderColor(), QColor(12, 34, 56, 255))
    other.setShadesPen(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(
        other.shadesPen(),
        QPen(
            QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(2),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(other.shadesBorderColor(), QColor(200, 100, 50, 255))

  def test_set_shades_brush(self) -> None:
    """What 'setShadesBrush' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setShadesBrush(const QBrush &brush)
    one.setShadesBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.shadesBrush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(one.shadesColor(), QColor(12, 34, 56, 255))
    other.setShadesBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.shadesBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))
    self.assertAnswer(other.shadesColor(), QColor(200, 100, 50, 255))

  def test_set_shades_color(self) -> None:
    """What 'setShadesColor' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setShadesColor(QColor color)
    one.setShadesColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.shadesBrush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    self.assertAnswer(one.shadesColor(), QColor(12, 34, 56, 255))
    other.setShadesColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.shadesBrush(),
        QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))
    self.assertAnswer(other.shadesColor(), QColor(200, 100, 50, 128))

  def test_set_shades_border_color(self) -> None:
    """What 'setShadesBorderColor' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setShadesBorderColor(QColor color)
    one.setShadesBorderColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.shadesPen(),
        QPen(
            QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(one.shadesBorderColor(), QColor(12, 34, 56, 255))
    other.setShadesBorderColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.shadesPen(),
        QPen(
            QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)),
            1.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(other.shadesBorderColor(), QColor(200, 100, 50, 128))

  def test_set_reverse(self) -> None:
    """What 'setReverse' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setReverse(bool reverse)
    one.setReverse(True)
    other.setReverse(False)
    one.setReverse()

  def test_set_labels_editable(self) -> None:
    """What 'setLabelsEditable' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setLabelsEditable(bool editable)
    one.setLabelsEditable(True)
    self.assertAnswer(one.labelsEditable(), True)
    other.setLabelsEditable(False)
    one.setLabelsEditable()

  def test_set_truncate_labels(self) -> None:
    """What 'setTruncateLabels' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::setTruncateLabels(bool truncateLabels)
    one.setTruncateLabels(True)
    other.setTruncateLabels(False)
    self.assertAnswer(other.truncateLabels(), False)
    one.setTruncateLabels()

  def test_show(self) -> None:
    """What 'show' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::show()
    one.show()
    other.show()

  def test_hide(self) -> None:
    """What 'hide' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::hide()
    one.hide()
    self.assertAnswer(one.isVisible(), False)
    other.hide()
    self.assertAnswer(other.isVisible(), False)

  def test_grid_line_color(self) -> None:
    """What 'gridLineColor' answers."""
    one, other = self.one, self.other
    #  QColor QAbstractAxis::gridLineColor()
    self.assertAnswer(one.gridLineColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.gridLineColor(), QColor(0, 0, 0, 255))

  def test_minor_grid_line_color(self) -> None:
    """What 'minorGridLineColor' answers."""
    one, other = self.one, self.other
    #  QColor QAbstractAxis::minorGridLineColor()
    self.assertAnswer(one.minorGridLineColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.minorGridLineColor(), QColor(0, 0, 0, 255))

  def test_visible_changed(self) -> None:
    """What 'visibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::visibleChanged(bool visible)
    self.assertEmits(one.visibleChanged, (True,), (True,))
    self.assertEmits(other.visibleChanged, (False,), (False,))

  def test_line_pen_changed(self) -> None:
    """What 'linePenChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::linePenChanged(const QPen &pen)
    self.assertEmits(
        one.linePenChanged,
        (QPen(QBrush(QColor(12, 34, 56)), 2.5),),
        (
            QPen(
                QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
                2.5,
                Qt.PenStyle(1),
                Qt.PenCapStyle(16),
                Qt.PenJoinStyle(64)),))
    self.assertEmits(
        other.linePenChanged,
        (QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine),),
        (
            QPen(
                QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
                1.0,
                Qt.PenStyle(2),
                Qt.PenCapStyle(16),
                Qt.PenJoinStyle(64)),))

  def test_line_visible_changed(self) -> None:
    """What 'lineVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::lineVisibleChanged(bool visible)
    self.assertEmits(one.lineVisibleChanged, (True,), (True,))
    self.assertEmits(other.lineVisibleChanged, (False,), (False,))

  def test_labels_visible_changed(self) -> None:
    """What 'labelsVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::labelsVisibleChanged(bool visible)
    self.assertEmits(one.labelsVisibleChanged, (True,), (True,))
    self.assertEmits(other.labelsVisibleChanged, (False,), (False,))

  def test_labels_brush_changed(self) -> None:
    """What 'labelsBrushChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::labelsBrushChanged(const QBrush &brush)
    self.assertEmits(
        one.labelsBrushChanged,
        (QBrush(QColor(12, 34, 56)),),
        (QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),))
    self.assertEmits(
        other.labelsBrushChanged,
        (QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),),
        (QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)),))

  def test_labels_font_changed(self) -> None:
    """What 'labelsFontChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::labelsFontChanged(const QFont &pen)
    self.assertEmits(
        one.labelsFontChanged,
        (QFont('Hello World', 12),),
        (QFont('Hello World', 12, 400, False),))
    self.assertEmits(
        other.labelsFontChanged,
        (QFont('abcdefgh', 9, 75),),
        (QFont('abcdefgh', 9, 75, False),))

  def test_labels_angle_changed(self) -> None:
    """What 'labelsAngleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::labelsAngleChanged(int angle)
    self.assertEmits(one.labelsAngleChanged, (2,), (2,))
    self.assertEmits(other.labelsAngleChanged, (3,), (3,))

  def test_grid_line_pen_changed(self) -> None:
    """What 'gridLinePenChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::gridLinePenChanged(const QPen &pen)
    self.assertEmits(
        one.gridLinePenChanged,
        (QPen(QBrush(QColor(12, 34, 56)), 2.5),),
        (
            QPen(
                QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
                2.5,
                Qt.PenStyle(1),
                Qt.PenCapStyle(16),
                Qt.PenJoinStyle(64)),))
    self.assertEmits(
        other.gridLinePenChanged,
        (QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine),),
        (
            QPen(
                QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
                1.0,
                Qt.PenStyle(2),
                Qt.PenCapStyle(16),
                Qt.PenJoinStyle(64)),))

  def test_grid_visible_changed(self) -> None:
    """What 'gridVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::gridVisibleChanged(bool visible)
    self.assertEmits(one.gridVisibleChanged, (True,), (True,))
    self.assertEmits(other.gridVisibleChanged, (False,), (False,))

  def test_minor_grid_visible_changed(self) -> None:
    """What 'minorGridVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::minorGridVisibleChanged(bool visible)
    self.assertEmits(one.minorGridVisibleChanged, (True,), (True,))
    self.assertEmits(other.minorGridVisibleChanged, (False,), (False,))

  def test_minor_grid_line_pen_changed(self) -> None:
    """What 'minorGridLinePenChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::minorGridLinePenChanged(const QPen &pen)
    self.assertEmits(
        one.minorGridLinePenChanged,
        (QPen(QBrush(QColor(12, 34, 56)), 2.5),),
        (
            QPen(
                QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
                2.5,
                Qt.PenStyle(1),
                Qt.PenCapStyle(16),
                Qt.PenJoinStyle(64)),))
    self.assertEmits(
        other.minorGridLinePenChanged,
        (QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine),),
        (
            QPen(
                QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
                1.0,
                Qt.PenStyle(2),
                Qt.PenCapStyle(16),
                Qt.PenJoinStyle(64)),))

  def test_grid_line_color_changed(self) -> None:
    """What 'gridLineColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::gridLineColorChanged(const QColor &color)
    self.assertEmits(
        one.gridLineColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.gridLineColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_minor_grid_line_color_changed(self) -> None:
    """What 'minorGridLineColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::minorGridLineColorChanged(const QColor &color)
    self.assertEmits(
        one.minorGridLineColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.minorGridLineColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::colorChanged(QColor color)
    self.assertEmits(
        one.colorChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_labels_color_changed(self) -> None:
    """What 'labelsColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::labelsColorChanged(QColor color)
    self.assertEmits(
        one.labelsColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.labelsColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_title_text_changed(self) -> None:
    """What 'titleTextChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::titleTextChanged(const QString &title)
    self.assertEmits(
        one.titleTextChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.titleTextChanged, ('abcdefgh',), ('abcdefgh',))

  def test_title_brush_changed(self) -> None:
    """What 'titleBrushChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::titleBrushChanged(const QBrush &brush)
    self.assertEmits(
        one.titleBrushChanged,
        (QBrush(QColor(12, 34, 56)),),
        (QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),))
    self.assertEmits(
        other.titleBrushChanged,
        (QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),),
        (QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)),))

  def test_title_visible_changed(self) -> None:
    """What 'titleVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::titleVisibleChanged(bool visible)
    self.assertEmits(one.titleVisibleChanged, (True,), (True,))
    self.assertEmits(other.titleVisibleChanged, (False,), (False,))

  def test_title_font_changed(self) -> None:
    """What 'titleFontChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::titleFontChanged(const QFont &font)
    self.assertEmits(
        one.titleFontChanged,
        (QFont('Hello World', 12),),
        (QFont('Hello World', 12, 400, False),))
    self.assertEmits(
        other.titleFontChanged,
        (QFont('abcdefgh', 9, 75),),
        (QFont('abcdefgh', 9, 75, False),))

  def test_shades_visible_changed(self) -> None:
    """What 'shadesVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::shadesVisibleChanged(bool visible)
    self.assertEmits(one.shadesVisibleChanged, (True,), (True,))
    self.assertEmits(other.shadesVisibleChanged, (False,), (False,))

  def test_shades_color_changed(self) -> None:
    """What 'shadesColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::shadesColorChanged(QColor color)
    self.assertEmits(
        one.shadesColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.shadesColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_shades_border_color_changed(self) -> None:
    """What 'shadesBorderColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::shadesBorderColorChanged(QColor color)
    self.assertEmits(
        one.shadesBorderColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.shadesBorderColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_shades_pen_changed(self) -> None:
    """What 'shadesPenChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::shadesPenChanged(const QPen &pen)
    self.assertEmits(
        one.shadesPenChanged,
        (QPen(QBrush(QColor(12, 34, 56)), 2.5),),
        (
            QPen(
                QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),
                2.5,
                Qt.PenStyle(1),
                Qt.PenCapStyle(16),
                Qt.PenJoinStyle(64)),))
    self.assertEmits(
        other.shadesPenChanged,
        (QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine),),
        (
            QPen(
                QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(1)),
                1.0,
                Qt.PenStyle(2),
                Qt.PenCapStyle(16),
                Qt.PenJoinStyle(64)),))

  def test_shades_brush_changed(self) -> None:
    """What 'shadesBrushChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::shadesBrushChanged(const QBrush &brush)
    self.assertEmits(
        one.shadesBrushChanged,
        (QBrush(QColor(12, 34, 56)),),
        (QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)),))
    self.assertEmits(
        other.shadesBrushChanged,
        (QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern),),
        (QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)),))

  def test_reverse_changed(self) -> None:
    """What 'reverseChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::reverseChanged(bool reverse)
    self.assertEmits(one.reverseChanged, (True,), (True,))
    self.assertEmits(other.reverseChanged, (False,), (False,))

  def test_labels_editable_changed(self) -> None:
    """What 'labelsEditableChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::labelsEditableChanged(bool editable)
    self.assertEmits(one.labelsEditableChanged, (True,), (True,))
    self.assertEmits(other.labelsEditableChanged, (False,), (False,))

  def test_labels_truncated_changed(self) -> None:
    """What 'labelsTruncatedChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::labelsTruncatedChanged(bool labelsTruncated)
    self.assertEmits(one.labelsTruncatedChanged, (True,), (True,))
    self.assertEmits(other.labelsTruncatedChanged, (False,), (False,))

  def test_truncate_labels_changed(self) -> None:
    """What 'truncateLabelsChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractAxis::truncateLabelsChanged(bool truncateLabels)
    self.assertEmits(one.truncateLabelsChanged, (True,), (True,))
    self.assertEmits(other.truncateLabelsChanged, (False,), (False,))

class TestQAbstractAxisOfQt(TestQAbstractAxis):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
