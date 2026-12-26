"""
TestQAbstractSeries asks each function of QAbstractSeries what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF
from cutienator.QtGraphs import QAbstractSeries, QAreaSeries
from cutienator.QtGraphs import QBarCategoryAxis
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractSeries(CharonTest):
  """The functions of QAbstractSeries."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAreaSeries()
    self.other = QAreaSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  SeriesType QAbstractSeries::type() const
    self.assertAnswer(one.type(), QAbstractSeries.SeriesType.Area)
    self.assertAnswer(other.type(), QAbstractSeries.SeriesType.Area)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QAbstractSeries::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_is_visible(self) -> None:
    """What 'isVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSeries::isVisible() const
    self.assertAnswer(one.isVisible(), True)
    self.assertAnswer(other.isVisible(), True)

  def test_is_selectable(self) -> None:
    """What 'isSelectable' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSeries::isSelectable() const
    self.assertAnswer(one.isSelectable(), False)
    self.assertAnswer(other.isSelectable(), False)

  def test_opacity(self) -> None:
    """What 'opacity' answers."""
    one, other = self.one, self.other
    #  qreal QAbstractSeries::opacity() const
    self.assertAnswer(one.opacity(), 1.0)
    self.assertAnswer(other.opacity(), 1.0)

  def test_values_multiplier(self) -> None:
    """What 'valuesMultiplier' answers."""
    one, other = self.one, self.other
    #  qreal QAbstractSeries::valuesMultiplier() const
    self.assertAnswer(one.valuesMultiplier(), 1.0)
    self.assertAnswer(other.valuesMultiplier(), 1.0)

  def test_legend_data(self) -> None:
    """What 'legendData' answers."""
    one, other = self.one, self.other
    #  const QList<QLegendData> QAbstractSeries::legendData() const
    self.assertEqual(len(one.legendData()), 0)
    self.assertEqual(len(other.legendData()), 0)

  def test_is_hoverable(self) -> None:
    """What 'isHoverable' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSeries::isHoverable() const
    self.assertAnswer(one.isHoverable(), False)
    self.assertAnswer(other.isHoverable(), False)

  def test_has_loaded(self) -> None:
    """What 'hasLoaded' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSeries::hasLoaded() const
    self.assertAnswer(one.hasLoaded(), False)
    self.assertAnswer(other.hasLoaded(), False)

  def test_is_hovered(self) -> None:
    """What 'isHovered' answers."""
    one, other = self.one, self.other
    #  bool QAbstractSeries::isHovered() const
    self.assertAnswer(one.isHovered(), False)
    self.assertAnswer(other.isHovered(), False)

  def test_axis_x(self) -> None:
    """What 'axisX' answers."""
    one, other = self.one, self.other
    #  QAbstractAxis *QAbstractSeries::axisX() const
    self.assertIsNone(one.axisX())
    self.assertIsNone(other.axisX())

  def test_axis_y(self) -> None:
    """What 'axisY' answers."""
    one, other = self.one, self.other
    #  QAbstractAxis *QAbstractSeries::axisY() const
    self.assertIsNone(one.axisY())
    self.assertIsNone(other.axisY())

  def test_graph(self) -> None:
    """What 'graph' answers."""
    one, other = self.one, self.other
    #  QGraphsView *QAbstractSeries::graph() const
    self.assertIsNone(one.graph())
    self.assertIsNone(other.graph())

  def test_z_value(self) -> None:
    """What 'zValue' answers."""
    one, other = self.one, self.other
    #  int QAbstractSeries::zValue() const
    self.assertAnswer(one.zValue(), 0)
    self.assertAnswer(other.zValue(), 0)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_visible(self) -> None:
    """What 'setVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::setVisible(bool visible)
    one.setVisible(True)
    other.setVisible(False)
    self.assertAnswer(other.isVisible(), False)
    one.setVisible()

  def test_set_selectable(self) -> None:
    """What 'setSelectable' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::setSelectable(bool selectable)
    one.setSelectable(True)
    self.assertAnswer(one.isSelectable(), True)
    other.setSelectable(False)

  def test_set_opacity(self) -> None:
    """What 'setOpacity' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::setOpacity(qreal opacity)
    one.setOpacity(1.5)
    self.assertAnswer(one.opacity(), 1.5)
    other.setOpacity(0.25)
    self.assertAnswer(other.opacity(), 0.25)

  def test_set_values_multiplier(self) -> None:
    """What 'setValuesMultiplier' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::setValuesMultiplier(qreal valuesMultiplier)
    one.setValuesMultiplier(1.5)
    other.setValuesMultiplier(0.25)
    self.assertAnswer(other.valuesMultiplier(), 0.25)

  def test_set_hoverable(self) -> None:
    """What 'setHoverable' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::setHoverable(bool newHoverable)
    one.setHoverable(True)
    self.assertAnswer(one.isHoverable(), True)
    other.setHoverable(False)

  def test_set_hovered(self) -> None:
    """What 'setHovered' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::setHovered(bool enabled)
    one.setHovered(True)
    self.assertAnswer(one.isHovered(), True)
    other.setHovered(False)

  def test_set_axis_x(self) -> None:
    """What 'setAxisX' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::setAxisX(QAbstractAxis *newAxisX)
    newAxisX = QBarCategoryAxis()
    one.setAxisX(newAxisX)
    newAxisX2 = QBarCategoryAxis()
    other.setAxisX(newAxisX2)

  def test_set_axis_y(self) -> None:
    """What 'setAxisY' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::setAxisY(QAbstractAxis *newAxisY)
    newAxisY = QBarCategoryAxis()
    one.setAxisY(newAxisY)
    newAxisY2 = QBarCategoryAxis()
    other.setAxisY(newAxisY2)

  def test_set_zvalue(self) -> None:
    """What 'setZValue' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::setZValue(int newDrawOrder)
    one.setZValue(2)
    self.assertAnswer(one.zValue(), 2)
    other.setZValue(3)
    self.assertAnswer(other.zValue(), 3)

  def test_class_begin(self) -> None:
    """What 'classBegin' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::classBegin()
    one.classBegin()
    other.classBegin()

  def test_component_complete(self) -> None:
    """What 'componentComplete' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::componentComplete()
    one.componentComplete()
    self.assertAnswer(one.hasLoaded(), True)
    other.componentComplete()
    self.assertAnswer(other.hasLoaded(), True)

  def test_show(self) -> None:
    """What 'show' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::show()
    one.show()
    other.show()

  def test_hide(self) -> None:
    """What 'hide' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::hide()
    one.hide()
    self.assertAnswer(one.isVisible(), False)
    other.hide()
    self.assertAnswer(other.isVisible(), False)

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::update()
    self.assertEmits(one.update, (), ())
    self.assertEmits(other.update, (), ())

  def test_name_changed(self) -> None:
    """What 'nameChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::nameChanged()
    self.assertEmits(one.nameChanged, (), ())
    self.assertEmits(other.nameChanged, (), ())

  def test_visible_changed(self) -> None:
    """What 'visibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::visibleChanged()
    self.assertEmits(one.visibleChanged, (), ())
    self.assertEmits(other.visibleChanged, (), ())

  def test_selectable_changed(self) -> None:
    """What 'selectableChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::selectableChanged()
    self.assertEmits(one.selectableChanged, (), ())
    self.assertEmits(other.selectableChanged, (), ())

  def test_hoverable_changed(self) -> None:
    """What 'hoverableChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::hoverableChanged()
    self.assertEmits(one.hoverableChanged, (), ())
    self.assertEmits(other.hoverableChanged, (), ())

  def test_opacity_changed(self) -> None:
    """What 'opacityChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::opacityChanged()
    self.assertEmits(one.opacityChanged, (), ())
    self.assertEmits(other.opacityChanged, (), ())

  def test_values_multiplier_changed(self) -> None:
    """What 'valuesMultiplierChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::valuesMultiplierChanged()
    self.assertEmits(one.valuesMultiplierChanged, (), ())
    self.assertEmits(other.valuesMultiplierChanged, (), ())

  def test_legend_data_changed(self) -> None:
    """What 'legendDataChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::legendDataChanged()
    self.assertEmits(one.legendDataChanged, (), ())
    self.assertEmits(other.legendDataChanged, (), ())

  def test_hover_enter(self) -> None:
    """What 'hoverEnter' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::hoverEnter(const QString &seriesName, QPointF
    #      position, QPointF value)
    self.assertEmits(
        one.hoverEnter,
        ('Hello World', QPointF(1.5, -2.0), QPointF(-0.75, 3.25)),
        ('Hello World', QPointF(1.5, -2.0), QPointF(-0.75, 3.25)))
    self.assertEmits(
        other.hoverEnter,
        ('abcdefgh', QPointF(-0.75, 3.25), QPointF(4.0, 0.5)),
        ('abcdefgh', QPointF(-0.75, 3.25), QPointF(4.0, 0.5)))

  def test_hover_exit(self) -> None:
    """What 'hoverExit' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::hoverExit(const QString &seriesName, QPointF
    #      position)
    self.assertEmits(
        one.hoverExit,
        ('Hello World', QPointF(1.5, -2.0)),
        ('Hello World', QPointF(1.5, -2.0)))
    self.assertEmits(
        other.hoverExit,
        ('abcdefgh', QPointF(-0.75, 3.25)),
        ('abcdefgh', QPointF(-0.75, 3.25)))

  def test_hover(self) -> None:
    """What 'hover' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::hover(const QString &seriesName, QPointF
    #      position, QPointF value)
    self.assertEmits(
        one.hover,
        ('Hello World', QPointF(1.5, -2.0), QPointF(-0.75, 3.25)),
        ('Hello World', QPointF(1.5, -2.0), QPointF(-0.75, 3.25)))
    self.assertEmits(
        other.hover,
        ('abcdefgh', QPointF(-0.75, 3.25), QPointF(4.0, 0.5)),
        ('abcdefgh', QPointF(-0.75, 3.25), QPointF(4.0, 0.5)))

  def test_hovered_changed(self) -> None:
    """What 'hoveredChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::hoveredChanged(bool hovered)
    self.assertEmits(one.hoveredChanged, (True,), (True,))
    self.assertEmits(other.hoveredChanged, (False,), (False,))

  def test_axis_xchanged(self) -> None:
    """What 'axisXChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::axisXChanged(QAbstractAxis *newAxis)
    newAxis = QBarCategoryAxis()
    self.assertEmits(one.axisXChanged, (newAxis,), (newAxis,))
    newAxis2 = QBarCategoryAxis()
    self.assertEmits(other.axisXChanged, (newAxis2,), (newAxis2,))

  def test_axis_ychanged(self) -> None:
    """What 'axisYChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::axisYChanged(QAbstractAxis *newAxis)
    newAxis = QBarCategoryAxis()
    self.assertEmits(one.axisYChanged, (newAxis,), (newAxis,))
    newAxis2 = QBarCategoryAxis()
    self.assertEmits(other.axisYChanged, (newAxis2,), (newAxis2,))

  def test_z_value_changed(self) -> None:
    """What 'zValueChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractSeries::zValueChanged(int z)
    self.assertEmits(one.zValueChanged, (2,), (2,))
    self.assertEmits(other.zValueChanged, (3,), (3,))

  def test_series_children(self) -> None:
    """What 'seriesChildren' answers."""
    one, other = self.one, self.other
    #  QQmlListProperty<QObject> QAbstractSeries::seriesChildren()
    one.seriesChildren()
    other.seriesChildren()

class TestQAbstractSeriesOfQt(TestQAbstractSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
