"""
TestQPieSlice asks each function of QPieSlice what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QPieSlice
from cutienator.QtCore import QObject, Qt
from cutienator.QtGui import QBrush, QColor, QFont, QPen
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQPieSlice(CharonTest):
  """The functions of QPieSlice."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPieSlice()
    self.other = QPieSlice()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPieSlice::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPieSlice.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QPieSlice.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPieSlice.tr('Hello World'), 'Hello World')
    self.assertAnswer(QPieSlice.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPieSlice::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_label(self) -> None:
    """What 'label' answers."""
    one, other = self.one, self.other
    #  QString QPieSlice::label() const
    self.assertAnswer(one.label(), '')
    self.assertAnswer(other.label(), '')

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  qreal QPieSlice::value() const
    self.assertAnswer(one.value(), 0.0)
    self.assertAnswer(other.value(), 0.0)

  def test_is_label_visible(self) -> None:
    """What 'isLabelVisible' answers."""
    one, other = self.one, self.other
    #  bool QPieSlice::isLabelVisible() const
    self.assertAnswer(one.isLabelVisible(), False)
    self.assertAnswer(other.isLabelVisible(), False)

  def test_is_exploded(self) -> None:
    """What 'isExploded' answers."""
    one, other = self.one, self.other
    #  bool QPieSlice::isExploded() const
    self.assertAnswer(one.isExploded(), False)
    self.assertAnswer(other.isExploded(), False)

  def test_pen(self) -> None:
    """What 'pen' answers."""
    one, other = self.one, self.other
    #  QPen QPieSlice::pen() const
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
    #  QBrush QPieSlice::brush() const
    self.assertAnswer(
        one.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_label_brush(self) -> None:
    """What 'labelBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QPieSlice::labelBrush() const
    self.assertAnswer(
        one.labelBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.labelBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_label_font(self) -> None:
    """What 'labelFont' answers."""
    one, other = self.one, self.other
    #  QFont QPieSlice::labelFont() const
    given = one.labelFont()
    self.assertIs(type(given), QFont)
    given = other.labelFont()
    self.assertIs(type(given), QFont)

  def test_label_arm_length_factor(self) -> None:
    """What 'labelArmLengthFactor' answers."""
    one, other = self.one, self.other
    #  qreal QPieSlice::labelArmLengthFactor() const
    self.assertAnswer(one.labelArmLengthFactor(), 0.15)
    self.assertAnswer(other.labelArmLengthFactor(), 0.15)

  def test_explode_distance_factor(self) -> None:
    """What 'explodeDistanceFactor' answers."""
    one, other = self.one, self.other
    #  qreal QPieSlice::explodeDistanceFactor() const
    self.assertAnswer(one.explodeDistanceFactor(), 0.15)
    self.assertAnswer(other.explodeDistanceFactor(), 0.15)

  def test_percentage(self) -> None:
    """What 'percentage' answers."""
    one, other = self.one, self.other
    #  qreal QPieSlice::percentage() const
    self.assertAnswer(one.percentage(), 0.0)
    self.assertAnswer(other.percentage(), 0.0)

  def test_start_angle(self) -> None:
    """What 'startAngle' answers."""
    one, other = self.one, self.other
    #  qreal QPieSlice::startAngle() const
    self.assertAnswer(one.startAngle(), 0.0)
    self.assertAnswer(other.startAngle(), 0.0)

  def test_angle_span(self) -> None:
    """What 'angleSpan' answers."""
    one, other = self.one, self.other
    #  qreal QPieSlice::angleSpan() const
    self.assertAnswer(one.angleSpan(), 0.0)
    self.assertAnswer(other.angleSpan(), 0.0)

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QPieSeries *QPieSlice::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_set_label(self) -> None:
    """What 'setLabel' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setLabel(QString label)
    one.setLabel('Hello World')
    self.assertAnswer(one.label(), 'Hello World')
    other.setLabel('abcdefgh')
    self.assertAnswer(other.label(), 'abcdefgh')

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setValue(qreal value)
    one.setValue(1.5)
    self.assertAnswer(one.value(), 1.5)
    other.setValue(0.25)
    self.assertAnswer(other.value(), 0.25)

  def test_set_label_visible(self) -> None:
    """What 'setLabelVisible' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setLabelVisible(bool visible)
    one.setLabelVisible(True)
    self.assertAnswer(one.isLabelVisible(), True)
    other.setLabelVisible(False)
    one.setLabelVisible()

  def test_set_label_position(self) -> None:
    """What 'setLabelPosition' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setLabelPosition(LabelPosition position)
    one.setLabelPosition(QPieSlice.LabelPosition.LabelInsideHorizontal)
    other.setLabelPosition(QPieSlice.LabelPosition.LabelInsideNormal)

  def test_set_exploded(self) -> None:
    """What 'setExploded' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setExploded(bool exploded)
    one.setExploded(True)
    self.assertAnswer(one.isExploded(), True)
    other.setExploded(False)
    one.setExploded()

  def test_set_pen(self) -> None:
    """What 'setPen' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setPen(const QPen &pen)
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
    #  void QPieSlice::setBorderColor(QColor color)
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

  def test_set_border_width(self) -> None:
    """What 'setBorderWidth' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setBorderWidth(int width)
    one.setBorderWidth(2)
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            2.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    other.setBorderWidth(3)
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(1)),
            3.0,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_brush(self) -> None:
    """What 'setBrush' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setBrush(const QBrush &brush)
    one.setBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.brush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setBrush(QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.brush(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setColor(QColor color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.brush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.brush(), QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))

  def test_set_label_brush(self) -> None:
    """What 'setLabelBrush' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setLabelBrush(const QBrush &brush)
    one.setLabelBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.labelBrush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setLabelBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.labelBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_label_color(self) -> None:
    """What 'setLabelColor' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setLabelColor(QColor color)
    one.setLabelColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.labelBrush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(0)))
    other.setLabelColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.labelBrush(),
        QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(0)))

  def test_set_label_font(self) -> None:
    """What 'setLabelFont' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setLabelFont(const QFont &font)
    one.setLabelFont(QFont('Hello World', 12))
    other.setLabelFont(QFont('abcdefgh', 9, 75))

  def test_set_label_arm_length_factor(self) -> None:
    """What 'setLabelArmLengthFactor' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setLabelArmLengthFactor(qreal factor)
    one.setLabelArmLengthFactor(1.5)
    self.assertAnswer(one.labelArmLengthFactor(), 1.5)
    other.setLabelArmLengthFactor(0.25)
    self.assertAnswer(other.labelArmLengthFactor(), 0.25)

  def test_set_explode_distance_factor(self) -> None:
    """What 'setExplodeDistanceFactor' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setExplodeDistanceFactor(qreal factor)
    one.setExplodeDistanceFactor(1.5)
    self.assertAnswer(one.explodeDistanceFactor(), 1.5)
    other.setExplodeDistanceFactor(0.25)
    self.assertAnswer(other.explodeDistanceFactor(), 0.25)

  def test_made(self) -> None:
    """What a new QPieSlice answers."""
    #  QPieSlice::QPieSlice(QObject *parent)
    parent = QObject()
    made = QPieSlice(parent)
    parent2 = QObject()
    made = QPieSlice(parent2)
    made = QPieSlice()
    #  QPieSlice::QPieSlice(QString label, qreal value, QObject *parent)
    parent3 = QObject()
    made = QPieSlice('Hello World', 1.5, parent3)
    self.assertAnswer(made.label(), 'Hello World')
    self.assertAnswer(made.value(), 1.5)
    parent4 = QObject()
    made = QPieSlice('abcdefgh', 0.25, parent4)
    self.assertAnswer(made.label(), 'abcdefgh')
    self.assertAnswer(made.value(), 0.25)
    made = QPieSlice('Hello World', 1.5)
    self.assertAnswer(made.label(), 'Hello World')
    self.assertAnswer(made.value(), 1.5)

  def test_label_position(self) -> None:
    """What 'labelPosition' answers."""
    one, other = self.one, self.other
    #  LabelPosition QPieSlice::labelPosition()
    self.assertAnswer(
        one.labelPosition(), QPieSlice.LabelPosition.LabelOutside)
    self.assertAnswer(
        other.labelPosition(), QPieSlice.LabelPosition.LabelOutside)

  def test_border_color(self) -> None:
    """What 'borderColor' answers."""
    one, other = self.one, self.other
    #  QColor QPieSlice::borderColor()
    self.assertAnswer(one.borderColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.borderColor(), QColor(0, 0, 0, 255))

  def test_border_width(self) -> None:
    """What 'borderWidth' answers."""
    one, other = self.one, self.other
    #  int QPieSlice::borderWidth()
    self.assertAnswer(one.borderWidth(), 1)
    self.assertAnswer(other.borderWidth(), 1)

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QPieSlice::color()
    self.assertAnswer(one.color(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.color(), QColor(0, 0, 0, 255))

  def test_label_color(self) -> None:
    """What 'labelColor' answers."""
    one, other = self.one, self.other
    #  QColor QPieSlice::labelColor()
    self.assertAnswer(one.labelColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.labelColor(), QColor(0, 0, 0, 255))

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::clicked()
    self.assertEmits(one.clicked, (), ())
    self.assertEmits(other.clicked, (), ())

  def test_hovered(self) -> None:
    """What 'hovered' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::hovered(bool state)
    self.assertEmits(one.hovered, (True,), (True,))
    self.assertEmits(other.hovered, (False,), (False,))

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::pressed()
    self.assertEmits(one.pressed, (), ())
    self.assertEmits(other.pressed, (), ())

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::released()
    self.assertEmits(one.released, (), ())
    self.assertEmits(other.released, (), ())

  def test_double_clicked(self) -> None:
    """What 'doubleClicked' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::doubleClicked()
    self.assertEmits(one.doubleClicked, (), ())
    self.assertEmits(other.doubleClicked, (), ())

  def test_label_changed(self) -> None:
    """What 'labelChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::labelChanged()
    self.assertEmits(one.labelChanged, (), ())
    self.assertEmits(other.labelChanged, (), ())

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::valueChanged()
    self.assertEmits(one.valueChanged, (), ())
    self.assertEmits(other.valueChanged, (), ())

  def test_label_visible_changed(self) -> None:
    """What 'labelVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::labelVisibleChanged()
    self.assertEmits(one.labelVisibleChanged, (), ())
    self.assertEmits(other.labelVisibleChanged, (), ())

  def test_pen_changed(self) -> None:
    """What 'penChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::penChanged()
    self.assertEmits(one.penChanged, (), ())
    self.assertEmits(other.penChanged, (), ())

  def test_brush_changed(self) -> None:
    """What 'brushChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::brushChanged()
    self.assertEmits(one.brushChanged, (), ())
    self.assertEmits(other.brushChanged, (), ())

  def test_label_brush_changed(self) -> None:
    """What 'labelBrushChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::labelBrushChanged()
    self.assertEmits(one.labelBrushChanged, (), ())
    self.assertEmits(other.labelBrushChanged, (), ())

  def test_label_font_changed(self) -> None:
    """What 'labelFontChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::labelFontChanged()
    self.assertEmits(one.labelFontChanged, (), ())
    self.assertEmits(other.labelFontChanged, (), ())

  def test_percentage_changed(self) -> None:
    """What 'percentageChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::percentageChanged()
    self.assertEmits(one.percentageChanged, (), ())
    self.assertEmits(other.percentageChanged, (), ())

  def test_start_angle_changed(self) -> None:
    """What 'startAngleChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::startAngleChanged()
    self.assertEmits(one.startAngleChanged, (), ())
    self.assertEmits(other.startAngleChanged, (), ())

  def test_angle_span_changed(self) -> None:
    """What 'angleSpanChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::angleSpanChanged()
    self.assertEmits(one.angleSpanChanged, (), ())
    self.assertEmits(other.angleSpanChanged, (), ())

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::colorChanged()
    self.assertEmits(one.colorChanged, (), ())
    self.assertEmits(other.colorChanged, (), ())

  def test_border_color_changed(self) -> None:
    """What 'borderColorChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::borderColorChanged()
    self.assertEmits(one.borderColorChanged, (), ())
    self.assertEmits(other.borderColorChanged, (), ())

  def test_border_width_changed(self) -> None:
    """What 'borderWidthChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::borderWidthChanged()
    self.assertEmits(one.borderWidthChanged, (), ())
    self.assertEmits(other.borderWidthChanged, (), ())

  def test_label_color_changed(self) -> None:
    """What 'labelColorChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::labelColorChanged()
    self.assertEmits(one.labelColorChanged, (), ())
    self.assertEmits(other.labelColorChanged, (), ())
