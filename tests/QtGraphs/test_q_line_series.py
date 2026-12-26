"""
TestQLineSeries asks each function of QLineSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject, Qt
from cutienator.QtGraphs import QAbstractSeries, QLineSeries
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQLineSeries(CharonTest):
  """The functions of QLineSeries."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLineSeries()
    self.other = QLineSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QLineSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QLineSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QLineSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLineSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QLineSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QLineSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QLineSeries::type() const
    self.assertAnswer(one.type(), QAbstractSeries.SeriesType.Line)
    self.assertAnswer(other.type(), QAbstractSeries.SeriesType.Line)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  qreal QLineSeries::width() const
    self.assertAnswer(one.width(), 2.0)
    self.assertAnswer(other.width(), 2.0)

  def test_cap_style(self) -> None:
    """What 'capStyle' answers."""
    one, other = self.one, self.other
    #  Qt::PenCapStyle QLineSeries::capStyle() const
    self.assertAnswer(one.capStyle(), Qt.PenCapStyle.SquareCap)
    self.assertAnswer(other.capStyle(), Qt.PenCapStyle.SquareCap)

  def test_join_style(self) -> None:
    """What 'joinStyle' answers."""
    one, other = self.one, self.other
    #  Qt::PenJoinStyle QLineSeries::joinStyle() const
    self.assertAnswer(one.joinStyle(), Qt.PenJoinStyle.BevelJoin)
    self.assertAnswer(other.joinStyle(), Qt.PenJoinStyle.BevelJoin)

  def test_line_style(self) -> None:
    """What 'lineStyle' answers."""
    one, other = self.one, self.other
    #  QLineSeries::LineStyle QLineSeries::lineStyle() const
    self.assertAnswer(one.lineStyle(), QLineSeries.LineStyle.Straight)
    self.assertAnswer(other.lineStyle(), QLineSeries.LineStyle.Straight)

  def test_stroke_style(self) -> None:
    """What 'strokeStyle' answers."""
    one, other = self.one, self.other
    #  QLineSeries::StrokeStyle QLineSeries::strokeStyle() const
    self.assertAnswer(one.strokeStyle(), QLineSeries.StrokeStyle.SolidLine)
    self.assertAnswer(other.strokeStyle(), QLineSeries.StrokeStyle.SolidLine)

  def test_dash_offset(self) -> None:
    """What 'dashOffset' answers."""
    one, other = self.one, self.other
    #  qreal QLineSeries::dashOffset() const
    self.assertAnswer(one.dashOffset(), 0.0)
    self.assertAnswer(other.dashOffset(), 0.0)

  def test_dash_pattern(self) -> None:
    """What 'dashPattern' answers."""
    one, other = self.one, self.other
    #  QList<qreal> QLineSeries::dashPattern() const
    self.assertAnswer(one.dashPattern(), QList[float]([4.0, 2.0]))
    self.assertAnswer(other.dashPattern(), QList[float]([4.0, 2.0]))

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::setWidth(qreal newWidth)
    one.setWidth(1.5)
    self.assertAnswer(one.width(), 1.5)
    other.setWidth(0.25)
    self.assertAnswer(other.width(), 0.25)

  def test_set_cap_style(self) -> None:
    """What 'setCapStyle' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::setCapStyle(Qt::PenCapStyle newCapStyle)
    one.setCapStyle(Qt.PenCapStyle.SquareCap)
    other.setCapStyle(Qt.PenCapStyle.MPenCapStyle)
    self.assertAnswer(other.capStyle(), Qt.PenCapStyle.MPenCapStyle)

  def test_set_join_style(self) -> None:
    """What 'setJoinStyle' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::setJoinStyle(Qt::PenJoinStyle newJoinStyle)
    one.setJoinStyle(Qt.PenJoinStyle.BevelJoin)
    other.setJoinStyle(Qt.PenJoinStyle.MPenJoinStyle)

  def test_set_line_style(self) -> None:
    """What 'setLineStyle' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::setLineStyle(QLineSeries::LineStyle newLineStyle)
    one.setLineStyle(QLineSeries.LineStyle.StepLeft)
    self.assertAnswer(one.lineStyle(), QLineSeries.LineStyle.StepLeft)
    other.setLineStyle(QLineSeries.LineStyle.StepCenter)
    self.assertAnswer(other.lineStyle(), QLineSeries.LineStyle.StepCenter)

  def test_set_stroke_style(self) -> None:
    """What 'setStrokeStyle' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::setStrokeStyle(QLineSeries::StrokeStyle
    #      newStrokeStyle)
    one.setStrokeStyle(QLineSeries.StrokeStyle.SolidLine)
    other.setStrokeStyle(QLineSeries.StrokeStyle.DashLine)
    self.assertAnswer(other.strokeStyle(), QLineSeries.StrokeStyle.DashLine)

  def test_set_dash_offset(self) -> None:
    """What 'setDashOffset' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::setDashOffset(qreal newDashOffset)
    one.setDashOffset(1.5)
    self.assertAnswer(one.dashOffset(), 1.5)
    other.setDashOffset(0.25)
    self.assertAnswer(other.dashOffset(), 0.25)

  def test_set_dash_pattern(self) -> None:
    """What 'setDashPattern' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::setDashPattern(const QList<qreal> &pattern)
    one.setDashPattern(
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(
        one.dashPattern(),
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    other.setDashPattern(
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(
        other.dashPattern(),
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))

  def test_made(self) -> None:
    """What a new QLineSeries answers."""
    #  QLineSeries::QLineSeries(QObject *parent)
    parent = QObject()
    made = QLineSeries(parent)
    parent2 = QObject()
    made = QLineSeries(parent2)
    made = QLineSeries()

  def test_width_changed(self) -> None:
    """What 'widthChanged' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::widthChanged()
    self.assertEmits(one.widthChanged, (), ())
    self.assertEmits(other.widthChanged, (), ())

  def test_cap_style_changed(self) -> None:
    """What 'capStyleChanged' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::capStyleChanged()
    self.assertEmits(one.capStyleChanged, (), ())
    self.assertEmits(other.capStyleChanged, (), ())

  def test_join_style_changed(self) -> None:
    """What 'joinStyleChanged' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::joinStyleChanged(Qt::PenJoinStyle newJoinStyle)
    self.assertEmits(
        one.joinStyleChanged,
        (Qt.PenJoinStyle.BevelJoin,),
        (Qt.PenJoinStyle.BevelJoin,))
    self.assertEmits(
        other.joinStyleChanged,
        (Qt.PenJoinStyle.MPenJoinStyle,),
        (Qt.PenJoinStyle.MPenJoinStyle,))

  def test_line_style_changed(self) -> None:
    """What 'lineStyleChanged' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::lineStyleChanged(QLineSeries::LineStyle
    #      newLineStyle)
    self.assertEmits(
        one.lineStyleChanged,
        (QLineSeries.LineStyle.StepLeft,),
        (QLineSeries.LineStyle.StepLeft,))
    self.assertEmits(
        other.lineStyleChanged,
        (QLineSeries.LineStyle.StepCenter,),
        (QLineSeries.LineStyle.StepCenter,))

  def test_stroke_style_changed(self) -> None:
    """What 'strokeStyleChanged' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::strokeStyleChanged(QLineSeries::StrokeStyle
    #      newStrokeStyle)
    self.assertEmits(
        one.strokeStyleChanged,
        (QLineSeries.StrokeStyle.SolidLine,),
        (QLineSeries.StrokeStyle.SolidLine,))
    self.assertEmits(
        other.strokeStyleChanged,
        (QLineSeries.StrokeStyle.DashLine,),
        (QLineSeries.StrokeStyle.DashLine,))

  def test_dash_offset_changed(self) -> None:
    """What 'dashOffsetChanged' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::dashOffsetChanged(qreal newDashOffset)
    self.assertEmits(one.dashOffsetChanged, (1.5,), (1.5,))
    self.assertEmits(other.dashOffsetChanged, (0.25,), (0.25,))

  def test_dash_pattern_changed(self) -> None:
    """What 'dashPatternChanged' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::dashPatternChanged(const QList<qreal>
    #      &newDashPattern)
    self.assertEmits(
        one.dashPatternChanged,
        (QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]),),
        (QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]),))
    self.assertEmits(
        other.dashPatternChanged,
        (QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]),),
        (QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]),))

  def test_component_complete(self) -> None:
    """What 'componentComplete' answers."""
    one, other = self.one, self.other
    #  void QLineSeries::componentComplete()
    one.componentComplete()
    self.assertAnswer(one.hasLoaded(), True)
    other.componentComplete()
    self.assertAnswer(other.hasLoaded(), True)

class TestQLineSeriesOfQt(TestQLineSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
