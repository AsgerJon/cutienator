"""
TestQAreaSeries asks each function of QAreaSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPoint
from cutienator.QtGraphs import QAbstractSeries, QAreaSeries, QLineSeries
from cutienator.QtGui import QColor, QGuiApplication

from tests.charon_test import CharonTest


class TestQAreaSeries(CharonTest):
  """The functions of QAreaSeries."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAreaSeries()
    self.other = QAreaSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAreaSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAreaSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QAreaSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAreaSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAreaSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAreaSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QAreaSeries::type() const
    self.assertAnswer(one.type(), QAbstractSeries.SeriesType.Area)
    self.assertAnswer(other.type(), QAbstractSeries.SeriesType.Area)

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QAreaSeries::color() const
    self.assertAnswer(one.color(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.color(), QColor(0, 0, 0, 0))

  def test_selected_color(self) -> None:
    """What 'selectedColor' answers."""
    one, other = self.one, self.other
    #  QColor QAreaSeries::selectedColor() const
    self.assertAnswer(one.selectedColor(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.selectedColor(), QColor(0, 0, 0, 0))

  def test_border_color(self) -> None:
    """What 'borderColor' answers."""
    one, other = self.one, self.other
    #  QColor QAreaSeries::borderColor() const
    self.assertAnswer(one.borderColor(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.borderColor(), QColor(0, 0, 0, 0))

  def test_selected_border_color(self) -> None:
    """What 'selectedBorderColor' answers."""
    one, other = self.one, self.other
    #  QColor QAreaSeries::selectedBorderColor() const
    self.assertAnswer(one.selectedBorderColor(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.selectedBorderColor(), QColor(0, 0, 0, 0))

  def test_border_width(self) -> None:
    """What 'borderWidth' answers."""
    one, other = self.one, self.other
    #  qreal QAreaSeries::borderWidth() const
    self.assertAnswer(one.borderWidth(), -1.0)
    self.assertAnswer(other.borderWidth(), -1.0)

  def test_is_selected(self) -> None:
    """What 'isSelected' answers."""
    one, other = self.one, self.other
    #  bool QAreaSeries::isSelected() const
    self.assertAnswer(one.isSelected(), False)
    self.assertAnswer(other.isSelected(), False)

  def test_upper_series(self) -> None:
    """What 'upperSeries' answers."""
    one, other = self.one, self.other
    #  QXYSeries *QAreaSeries::upperSeries() const
    self.assertIsNone(one.upperSeries())
    self.assertIsNone(other.upperSeries())

  def test_lower_series(self) -> None:
    """What 'lowerSeries' answers."""
    one, other = self.one, self.other
    #  QXYSeries *QAreaSeries::lowerSeries() const
    self.assertIsNone(one.lowerSeries())
    self.assertIsNone(other.lowerSeries())

  def test_gradient(self) -> None:
    """What 'gradient' answers."""
    one, other = self.one, self.other
    #  QQuickShapeGradient *QAreaSeries::gradient() const
    self.assertIsNone(one.gradient())
    self.assertIsNone(other.gradient())

  def test_selected_gradient(self) -> None:
    """What 'selectedGradient' answers."""
    one, other = self.one, self.other
    #  QQuickShapeGradient *QAreaSeries::selectedGradient() const
    self.assertIsNone(one.selectedGradient())
    self.assertIsNone(other.selectedGradient())

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setColor(QColor newColor)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))

  def test_set_selected_color(self) -> None:
    """What 'setSelectedColor' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setSelectedColor(QColor newColor)
    one.setSelectedColor(QColor(12, 34, 56))
    self.assertAnswer(one.selectedColor(), QColor(12, 34, 56, 255))
    other.setSelectedColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.selectedColor(), QColor(200, 100, 50, 128))

  def test_set_border_color(self) -> None:
    """What 'setBorderColor' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setBorderColor(QColor newBorderColor)
    one.setBorderColor(QColor(12, 34, 56))
    self.assertAnswer(one.borderColor(), QColor(12, 34, 56, 255))
    other.setBorderColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.borderColor(), QColor(200, 100, 50, 128))

  def test_set_selected_border_color(self) -> None:
    """What 'setSelectedBorderColor' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setSelectedBorderColor(QColor
    #      newSelectedBorderColor)
    one.setSelectedBorderColor(QColor(12, 34, 56))
    self.assertAnswer(one.selectedBorderColor(), QColor(12, 34, 56, 255))
    other.setSelectedBorderColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.selectedBorderColor(), QColor(200, 100, 50, 128))

  def test_set_border_width(self) -> None:
    """What 'setBorderWidth' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setBorderWidth(qreal newBorderWidth)
    one.setBorderWidth(1.5)
    self.assertAnswer(one.borderWidth(), 1.5)
    other.setBorderWidth(0.25)
    self.assertAnswer(other.borderWidth(), 0.25)

  def test_set_selected(self) -> None:
    """What 'setSelected' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setSelected(bool newSelected)
    one.setSelected(True)
    self.assertAnswer(one.isSelected(), True)
    other.setSelected(False)

  def test_set_upper_series(self) -> None:
    """What 'setUpperSeries' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setUpperSeries(QXYSeries *newUpperSeries)
    newUpperSeries = QLineSeries()
    one.setUpperSeries(newUpperSeries)
    newUpperSeries2 = QLineSeries()
    other.setUpperSeries(newUpperSeries2)

  def test_set_lower_series(self) -> None:
    """What 'setLowerSeries' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::setLowerSeries(QXYSeries *newLowerSeries)
    newLowerSeries = QLineSeries()
    one.setLowerSeries(newLowerSeries)
    newLowerSeries2 = QLineSeries()
    other.setLowerSeries(newLowerSeries2)

  def test_made(self) -> None:
    """What a new QAreaSeries answers."""
    #  QAreaSeries::QAreaSeries(QObject *parent)
    parent = QObject()
    made = QAreaSeries(parent)
    parent2 = QObject()
    made = QAreaSeries(parent2)
    made = QAreaSeries()

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::colorChanged(QColor newColor)
    self.assertEmits(
        one.colorChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_selected_color_changed(self) -> None:
    """What 'selectedColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::selectedColorChanged(QColor newSelectedColor)
    self.assertEmits(
        one.selectedColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.selectedColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_border_color_changed(self) -> None:
    """What 'borderColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::borderColorChanged(QColor newBorderColor)
    self.assertEmits(
        one.borderColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.borderColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_selected_border_color_changed(self) -> None:
    """What 'selectedBorderColorChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::selectedBorderColorChanged(QColor
    #      newSelectedBorderColor)
    self.assertEmits(
        one.selectedBorderColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.selectedBorderColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_border_width_changed(self) -> None:
    """What 'borderWidthChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::borderWidthChanged()
    self.assertEmits(one.borderWidthChanged, (), ())
    self.assertEmits(other.borderWidthChanged, (), ())

  def test_selected_changed(self) -> None:
    """What 'selectedChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::selectedChanged()
    self.assertEmits(one.selectedChanged, (), ())
    self.assertEmits(other.selectedChanged, (), ())

  def test_upper_series_changed(self) -> None:
    """What 'upperSeriesChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::upperSeriesChanged()
    self.assertEmits(one.upperSeriesChanged, (), ())
    self.assertEmits(other.upperSeriesChanged, (), ())

  def test_lower_series_changed(self) -> None:
    """What 'lowerSeriesChanged' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::lowerSeriesChanged()
    self.assertEmits(one.lowerSeriesChanged, (), ())
    self.assertEmits(other.lowerSeriesChanged, (), ())

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::clicked(QPoint point)
    self.assertEmits(one.clicked, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(other.clicked, (QPoint(-7, 5),), (QPoint(-7, 5),))

  def test_double_clicked(self) -> None:
    """What 'doubleClicked' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::doubleClicked(QPoint point)
    self.assertEmits(one.doubleClicked, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(other.doubleClicked, (QPoint(-7, 5),), (QPoint(-7, 5),))

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::pressed(QPoint point)
    self.assertEmits(one.pressed, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(other.pressed, (QPoint(-7, 5),), (QPoint(-7, 5),))

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void QAreaSeries::released(QPoint point)
    self.assertEmits(one.released, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(other.released, (QPoint(-7, 5),), (QPoint(-7, 5),))

class TestQAreaSeriesOfQt(TestQAreaSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
