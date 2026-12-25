"""
TestQPieSlice asks each function of QPieSlice what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject
from cutienator.QtGraphs import QPieSlice
from cutienator.QtGui import QColor, QFont, QGuiApplication

from tests.charon_test import CharonTest


class TestQPieSlice(CharonTest):
  """The functions of QPieSlice."""

  __needed_application__ = QGuiApplication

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

  def test_is_label_visible(self) -> None:
    """What 'isLabelVisible' answers."""
    one, other = self.one, self.other
    #  bool QPieSlice::isLabelVisible() const
    self.assertAnswer(one.isLabelVisible(), False)
    self.assertAnswer(other.isLabelVisible(), False)

  def test_label_color(self) -> None:
    """What 'labelColor' answers."""
    one, other = self.one, self.other
    #  QColor QPieSlice::labelColor() const
    self.assertAnswer(one.labelColor(), QColor())
    self.assertAnswer(other.labelColor(), QColor())

  def test_label_arm_length_factor(self) -> None:
    """What 'labelArmLengthFactor' answers."""
    one, other = self.one, self.other
    #  qreal QPieSlice::labelArmLengthFactor() const
    self.assertAnswer(one.labelArmLengthFactor(), 0.15)
    self.assertAnswer(other.labelArmLengthFactor(), 0.15)

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QPieSlice::color() const
    self.assertAnswer(one.color(), QColor())
    self.assertAnswer(other.color(), QColor())

  def test_border_color(self) -> None:
    """What 'borderColor' answers."""
    one, other = self.one, self.other
    #  QColor QPieSlice::borderColor() const
    self.assertAnswer(one.borderColor(), QColor())
    self.assertAnswer(other.borderColor(), QColor())

  def test_border_width(self) -> None:
    """What 'borderWidth' answers."""
    one, other = self.one, self.other
    #  qreal QPieSlice::borderWidth() const
    self.assertAnswer(one.borderWidth(), 0.0)
    self.assertAnswer(other.borderWidth(), 0.0)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  qreal QPieSlice::value() const
    self.assertAnswer(one.value(), 0.0)
    self.assertAnswer(other.value(), 0.0)

  def test_is_exploded(self) -> None:
    """What 'isExploded' answers."""
    one, other = self.one, self.other
    #  bool QPieSlice::isExploded() const
    self.assertAnswer(one.isExploded(), False)
    self.assertAnswer(other.isExploded(), False)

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

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  QPieSlice *QPieSlice::at(qsizetype index) const
    self.assertIsNone(one.at(2))
    self.assertIsNone(other.at(3))

  def test_find(self) -> None:
    """What 'find' answers."""
    one, other = self.one, self.other
    #  QPieSlice *QPieSlice::find(const QString &label) const
    self.assertIsNone(one.find('Hello World'))
    self.assertIsNone(other.find('abcdefgh'))

  def test_sub_slices(self) -> None:
    """What 'subSlices' answers."""
    one, other = self.one, self.other
    #  QList<QPieSlice *> QPieSlice::subSlices() const
    self.assertEqual(len(one.subSlices()), 0)
    self.assertEqual(len(other.subSlices()), 0)

  def test_sub_slices_count(self) -> None:
    """What 'subSlicesCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QPieSlice::subSlicesCount() const
    self.assertAnswer(one.subSlicesCount(), 0)
    self.assertAnswer(other.subSlicesCount(), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QPieSlice::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_sub_slices_sum(self) -> None:
    """What 'subSlicesSum' answers."""
    one, other = self.one, self.other
    #  qreal QPieSlice::subSlicesSum() const
    self.assertAnswer(one.subSlicesSum(), 0.0)
    self.assertAnswer(other.subSlicesSum(), 0.0)

  def test_sub_slices_ratio(self) -> None:
    """What 'subSlicesRatio' answers."""
    one, other = self.one, self.other
    #  qreal QPieSlice::subSlicesRatio() const
    self.assertAnswer(one.subSlicesRatio(), 0.7)
    self.assertAnswer(other.subSlicesRatio(), 0.7)

  def test_set_label(self) -> None:
    """What 'setLabel' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setLabel(const QString &label)
    one.setLabel('Hello World')
    self.assertAnswer(one.label(), 'Hello World')
    other.setLabel('abcdefgh')
    self.assertAnswer(other.label(), 'abcdefgh')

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
    one.setLabelPosition(QPieSlice.LabelPosition.InsideHorizontal)
    other.setLabelPosition(QPieSlice.LabelPosition.InsideNormal)

  def test_set_label_color(self) -> None:
    """What 'setLabelColor' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setLabelColor(QColor color)
    one.setLabelColor(QColor(12, 34, 56))
    self.assertAnswer(one.labelColor(), QColor(12, 34, 56, 255))
    other.setLabelColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.labelColor(), QColor(200, 100, 50, 128))

  def test_set_label_font(self) -> None:
    """What 'setLabelFont' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setLabelFont(const QFont &font)
    one.setLabelFont(QFont('Hello World', 12))
    self.assertAnswer(one.labelFont(), QFont('Hello World', 12, 400, False))
    other.setLabelFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.labelFont(), QFont('abcdefgh', 9, 75, False))

  def test_set_label_arm_length_factor(self) -> None:
    """What 'setLabelArmLengthFactor' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setLabelArmLengthFactor(qreal factor)
    one.setLabelArmLengthFactor(1.5)
    self.assertAnswer(one.labelArmLengthFactor(), 1.5)
    other.setLabelArmLengthFactor(0.25)
    self.assertAnswer(other.labelArmLengthFactor(), 0.25)

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setColor(QColor color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))

  def test_set_border_color(self) -> None:
    """What 'setBorderColor' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setBorderColor(QColor color)
    one.setBorderColor(QColor(12, 34, 56))
    self.assertAnswer(one.borderColor(), QColor(12, 34, 56, 255))
    other.setBorderColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.borderColor(), QColor(200, 100, 50, 128))

  def test_set_border_width(self) -> None:
    """What 'setBorderWidth' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setBorderWidth(qreal borderWidth)
    one.setBorderWidth(1.5)
    self.assertAnswer(one.borderWidth(), 1.5)
    other.setBorderWidth(0.25)
    self.assertAnswer(other.borderWidth(), 0.25)

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setValue(qreal value)
    one.setValue(1.5)
    self.assertAnswer(one.value(), 1.5)
    other.setValue(0.25)
    self.assertAnswer(other.value(), 0.25)

  def test_set_exploded(self) -> None:
    """What 'setExploded' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setExploded(bool exploded)
    one.setExploded(True)
    self.assertAnswer(one.isExploded(), True)
    other.setExploded(False)

  def test_set_explode_distance_factor(self) -> None:
    """What 'setExplodeDistanceFactor' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setExplodeDistanceFactor(qreal factor)
    one.setExplodeDistanceFactor(1.5)
    self.assertAnswer(one.explodeDistanceFactor(), 1.5)
    other.setExplodeDistanceFactor(0.25)
    self.assertAnswer(other.explodeDistanceFactor(), 0.25)

  def test_set_sub_slices_ratio(self) -> None:
    """What 'setSubSlicesRatio' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::setSubSlicesRatio(qreal subSlicesRatio)
    one.setSubSlicesRatio(1.5)
    self.assertAnswer(one.subSlicesRatio(), 1.5)
    other.setSubSlicesRatio(0.25)
    self.assertAnswer(other.subSlicesRatio(), 0.25)

  def test_made(self) -> None:
    """What a new QPieSlice answers."""
    #  QPieSlice::QPieSlice(QObject *parent)
    parent = QObject()
    made = QPieSlice(parent)
    parent2 = QObject()
    made = QPieSlice(parent2)
    made = QPieSlice()
    #  QPieSlice::QPieSlice(const QString &label, qreal value, QObject
    #      *parent)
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
    self.assertAnswer(one.labelPosition(), QPieSlice.LabelPosition.Outside)
    self.assertAnswer(other.labelPosition(), QPieSlice.LabelPosition.Outside)

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  bool QPieSlice::append(QPieSlice *slice)
    slice = QPieSlice()
    self.assertAnswer(one.append(slice), True)
    self.assertEqual(len(one.subSlices()), 1)
    self.assertAnswer(one.subSlicesCount(), 1)
    self.assertAnswer(one.isEmpty(), False)
    self.assertEqual(len(one.children()), 1)
    slice2 = QPieSlice()
    self.assertAnswer(other.append(slice2), True)
    self.assertEqual(len(other.subSlices()), 1)
    self.assertAnswer(other.subSlicesCount(), 1)
    self.assertAnswer(other.isEmpty(), False)
    self.assertEqual(len(other.children()), 1)
    slice3 = QPieSlice()
    self.assertAnswer(one.append(slice3), True)
    self.assertEqual(len(one.subSlices()), 2)
    self.assertAnswer(one.subSlicesCount(), 2)
    self.assertEqual(len(one.children()), 2)
    slice4 = QPieSlice()
    self.assertAnswer(other.append(slice4), True)
    self.assertEqual(len(other.subSlices()), 2)
    self.assertAnswer(other.subSlicesCount(), 2)
    self.assertEqual(len(other.children()), 2)
    #  bool QPieSlice::append(const QList<QPieSlice *> &slices)
    self.assertAnswer(
        one.append(QList[QPieSlice]([QPieSlice(), QPieSlice()])), True)
    self.assertEqual(len(one.subSlices()), 4)
    self.assertAnswer(one.subSlicesCount(), 4)
    self.assertEqual(len(one.children()), 4)
    self.assertAnswer(
        other.append(QList[QPieSlice]([QPieSlice(), QPieSlice()])), True)
    self.assertEqual(len(other.subSlices()), 4)
    self.assertAnswer(other.subSlicesCount(), 4)
    self.assertEqual(len(other.children()), 4)
    self.assertAnswer(
        one.append(QList[QPieSlice]([QPieSlice(), QPieSlice()])), True)
    self.assertEqual(len(one.subSlices()), 6)
    self.assertAnswer(one.subSlicesCount(), 6)
    self.assertEqual(len(one.children()), 6)
    self.assertAnswer(
        other.append(QList[QPieSlice]([QPieSlice(), QPieSlice()])), True)
    self.assertEqual(len(other.subSlices()), 6)
    self.assertAnswer(other.subSlicesCount(), 6)
    self.assertEqual(len(other.children()), 6)
    #  QPieSlice *QPieSlice::append(const QString &label, qreal value)
    self.assertIs(type(one.append('Hello World', 1.5)), QPieSlice)
    self.assertEqual(len(one.subSlices()), 7)
    self.assertAnswer(one.subSlicesCount(), 7)
    self.assertAnswer(one.subSlicesSum(), 1.5)
    self.assertEqual(len(one.children()), 7)
    self.assertIs(type(other.append('abcdefgh', 0.25)), QPieSlice)
    self.assertEqual(len(other.subSlices()), 7)
    self.assertAnswer(other.subSlicesCount(), 7)
    self.assertAnswer(other.subSlicesSum(), 0.25)
    self.assertEqual(len(other.children()), 7)

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  bool QPieSlice::insert(qsizetype index, QPieSlice *slice)
    slice = QPieSlice()
    self.assertAnswer(one.insert(2, slice), False)
    slice2 = QPieSlice()
    self.assertAnswer(other.insert(3, slice2), False)
    slice3 = QPieSlice()
    self.assertAnswer(one.insert(5, slice3), False)
    slice4 = QPieSlice()
    self.assertAnswer(other.insert(7, slice4), False)

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  bool QPieSlice::remove(QPieSlice *slice)
    slice = QPieSlice()
    self.assertAnswer(one.remove(slice), False)
    slice2 = QPieSlice()
    self.assertAnswer(other.remove(slice2), False)
    slice3 = QPieSlice()
    self.assertAnswer(one.remove(slice3), False)
    slice4 = QPieSlice()
    self.assertAnswer(other.remove(slice4), False)
    #  bool QPieSlice::remove(qsizetype index)
    self.assertAnswer(one.remove(2), False)
    self.assertAnswer(other.remove(3), False)
    self.assertAnswer(one.remove(5), False)
    self.assertAnswer(other.remove(7), False)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::clear()
    one.clear()
    other.clear()

  def test_replace(self) -> None:
    """What 'replace' answers."""
    one, other = self.one, self.other
    #  bool QPieSlice::replace(qsizetype index, QPieSlice *slice)
    slice = QPieSlice()
    self.assertAnswer(one.replace(2, slice), False)
    slice2 = QPieSlice()
    self.assertAnswer(other.replace(3, slice2), False)
    slice3 = QPieSlice()
    self.assertAnswer(one.replace(5, slice3), False)
    slice4 = QPieSlice()
    self.assertAnswer(other.replace(7, slice4), False)
    #  bool QPieSlice::replace(QPieSlice *oldSlice, QPieSlice *newSlice)
    oldSlice = QPieSlice()
    newSlice = QPieSlice()
    self.assertAnswer(one.replace(oldSlice, newSlice), False)
    oldSlice2 = QPieSlice()
    newSlice2 = QPieSlice()
    self.assertAnswer(other.replace(oldSlice2, newSlice2), False)
    oldSlice3 = QPieSlice()
    newSlice3 = QPieSlice()
    self.assertAnswer(one.replace(oldSlice3, newSlice3), False)
    oldSlice4 = QPieSlice()
    newSlice4 = QPieSlice()
    self.assertAnswer(other.replace(oldSlice4, newSlice4), False)

  def test_remove_multiple(self) -> None:
    """What 'removeMultiple' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::removeMultiple(qsizetype index, int count)
    one.removeMultiple(2, 2)
    other.removeMultiple(3, 3)

  def test_replace_all(self) -> None:
    """What 'replaceAll' answers."""
    one, other = self.one, self.other
    #  bool QPieSlice::replaceAll(const QList<QPieSlice *> &slices)
    self.assertAnswer(
        one.replaceAll(QList[QPieSlice]([QPieSlice(), QPieSlice()])), True)
    self.assertEqual(len(one.subSlices()), 2)
    self.assertAnswer(one.subSlicesCount(), 2)
    self.assertAnswer(one.isEmpty(), False)
    self.assertEqual(len(one.children()), 2)
    self.assertAnswer(
        other.replaceAll(QList[QPieSlice]([QPieSlice(), QPieSlice()])), True)
    self.assertEqual(len(other.subSlices()), 2)
    self.assertAnswer(other.subSlicesCount(), 2)
    self.assertAnswer(other.isEmpty(), False)
    self.assertEqual(len(other.children()), 2)
    self.assertAnswer(
        one.replaceAll(QList[QPieSlice]([QPieSlice(), QPieSlice()])), True)
    self.assertAnswer(
        other.replaceAll(QList[QPieSlice]([QPieSlice(), QPieSlice()])), True)

  def test_take(self) -> None:
    """What 'take' answers."""
    one, other = self.one, self.other
    #  bool QPieSlice::take(QPieSlice *slice)
    slice = QPieSlice()
    self.assertAnswer(one.take(slice), False)
    slice2 = QPieSlice()
    self.assertAnswer(other.take(slice2), False)
    slice3 = QPieSlice()
    self.assertAnswer(one.take(slice3), False)
    slice4 = QPieSlice()
    self.assertAnswer(other.take(slice4), False)

  def test_label_changed(self) -> None:
    """What 'labelChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::labelChanged()
    self.assertEmits(one.labelChanged, (), ())
    self.assertEmits(other.labelChanged, (), ())

  def test_label_visible_changed(self) -> None:
    """What 'labelVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::labelVisibleChanged()
    self.assertEmits(one.labelVisibleChanged, (), ())
    self.assertEmits(other.labelVisibleChanged, (), ())

  def test_label_font_changed(self) -> None:
    """What 'labelFontChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::labelFontChanged()
    self.assertEmits(one.labelFontChanged, (), ())
    self.assertEmits(other.labelFontChanged, (), ())

  def test_label_color_changed(self) -> None:
    """What 'labelColorChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::labelColorChanged()
    self.assertEmits(one.labelColorChanged, (), ())
    self.assertEmits(other.labelColorChanged, (), ())

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::valueChanged()
    self.assertEmits(one.valueChanged, (), ())
    self.assertEmits(other.valueChanged, (), ())

  def test_exploded_changed(self) -> None:
    """What 'explodedChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::explodedChanged()
    self.assertEmits(one.explodedChanged, (), ())
    self.assertEmits(other.explodedChanged, (), ())

  def test_explode_distance_factor_changed(self) -> None:
    """What 'explodeDistanceFactorChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::explodeDistanceFactorChanged()
    self.assertEmits(one.explodeDistanceFactorChanged, (), ())
    self.assertEmits(other.explodeDistanceFactorChanged, (), ())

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

  def test_slice_changed(self) -> None:
    """What 'sliceChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::sliceChanged()
    self.assertEmits(one.sliceChanged, (), ())
    self.assertEmits(other.sliceChanged, (), ())

  def test_label_position_changed(self) -> None:
    """What 'labelPositionChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::labelPositionChanged()
    self.assertEmits(one.labelPositionChanged, (), ())
    self.assertEmits(other.labelPositionChanged, (), ())

  def test_label_arm_length_factor_changed(self) -> None:
    """What 'labelArmLengthFactorChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::labelArmLengthFactorChanged()
    self.assertEmits(one.labelArmLengthFactorChanged, (), ())
    self.assertEmits(other.labelArmLengthFactorChanged, (), ())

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

  def test_sub_slices_count_changed(self) -> None:
    """What 'subSlicesCountChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::subSlicesCountChanged(qsizetype count)
    self.assertEmits(one.subSlicesCountChanged, (2,), (2,))
    self.assertEmits(other.subSlicesCountChanged, (3,), (3,))

  def test_sub_slices_sum_changed(self) -> None:
    """What 'subSlicesSumChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::subSlicesSumChanged(qreal sum)
    self.assertEmits(one.subSlicesSumChanged, (1.5,), (1.5,))
    self.assertEmits(other.subSlicesSumChanged, (0.25,), (0.25,))

  def test_sub_slices_ratio_changed(self) -> None:
    """What 'subSlicesRatioChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSlice::subSlicesRatioChanged(qreal newSubSlicesRatio)
    self.assertEmits(one.subSlicesRatioChanged, (1.5,), (1.5,))
    self.assertEmits(other.subSlicesRatioChanged, (0.25,), (0.25,))

  def test_slice_children(self) -> None:
    """What 'sliceChildren' answers."""
    one, other = self.one, self.other
    #  QQmlListProperty<QPieSlice> QPieSlice::sliceChildren()
    one.sliceChildren()
    other.sliceChildren()
