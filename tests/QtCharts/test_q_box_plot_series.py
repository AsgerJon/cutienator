"""
TestQBoxPlotSeries asks each function of QBoxPlotSeries what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractSeries, QBoxPlotSeries, QBoxSet
from cutienator.QtCore import QList, QObject, Qt
from cutienator.QtGui import QBrush, QColor, QPen
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQBoxPlotSeries(CharonTest):
  """The functions of QBoxPlotSeries."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBoxPlotSeries()
    self.other = QBoxPlotSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QBoxPlotSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QBoxPlotSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QBoxPlotSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBoxPlotSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QBoxPlotSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QBoxPlotSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QBoxPlotSeries::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_box_sets(self) -> None:
    """What 'boxSets' answers."""
    one, other = self.one, self.other
    #  QList<QBoxSet *> QBoxPlotSeries::boxSets() const
    self.assertEqual(len(one.boxSets()), 0)
    self.assertEqual(len(other.boxSets()), 0)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QBoxPlotSeries::type() const
    self.assertAnswer(
        one.type(), QAbstractSeries.SeriesType.SeriesTypeBoxPlot)
    self.assertAnswer(
        other.type(), QAbstractSeries.SeriesType.SeriesTypeBoxPlot)

  def test_brush(self) -> None:
    """What 'brush' answers."""
    one, other = self.one, self.other
    #  QBrush QBoxPlotSeries::brush() const
    self.assertAnswer(
        one.brush(), QBrush(QColor(1, 2, 0, 255), Qt.BrushStyle(8)))
    self.assertAnswer(
        other.brush(), QBrush(QColor(1, 2, 0, 255), Qt.BrushStyle(8)))

  def test_pen(self) -> None:
    """What 'pen' answers."""
    one, other = self.one, self.other
    #  QPen QBoxPlotSeries::pen() const
    self.assertAnswer(
        one.pen(),
        QPen(
            QBrush(QColor(1, 2, 0, 255), Qt.BrushStyle(1)),
            0.93247536,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))
    self.assertAnswer(
        other.pen(),
        QPen(
            QBrush(QColor(1, 2, 0, 255), Qt.BrushStyle(1)),
            0.93247536,
            Qt.PenStyle(1),
            Qt.PenCapStyle(16),
            Qt.PenJoinStyle(64)))

  def test_set_box_outline_visible(self) -> None:
    """What 'setBoxOutlineVisible' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::setBoxOutlineVisible(bool visible)
    one.setBoxOutlineVisible(True)
    other.setBoxOutlineVisible(False)

  def test_set_box_width(self) -> None:
    """What 'setBoxWidth' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::setBoxWidth(qreal width)
    one.setBoxWidth(1.5)
    other.setBoxWidth(0.25)

  def test_set_brush(self) -> None:
    """What 'setBrush' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::setBrush(const QBrush &brush)
    one.setBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.brush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setBrush(QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.brush(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_pen(self) -> None:
    """What 'setPen' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::setPen(const QPen &pen)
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

  def test_made(self) -> None:
    """What a new QBoxPlotSeries answers."""
    #  QBoxPlotSeries::QBoxPlotSeries(QObject *parent)
    parent = QObject()
    made = QBoxPlotSeries(parent)
    parent2 = QObject()
    made = QBoxPlotSeries(parent2)
    made = QBoxPlotSeries()

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  bool QBoxPlotSeries::append(QBoxSet *box)
    box = QBoxSet()
    self.assertAnswer(one.append(box), True)
    self.assertAnswer(one.count(), 1)
    self.assertEqual(len(one.boxSets()), 1)
    self.assertEqual(len(one.children()), 1)
    box2 = QBoxSet()
    self.assertAnswer(other.append(box2), True)
    self.assertAnswer(other.count(), 1)
    self.assertEqual(len(other.boxSets()), 1)
    self.assertEqual(len(other.children()), 1)
    box3 = QBoxSet()
    self.assertAnswer(one.append(box3), True)
    self.assertAnswer(one.count(), 2)
    self.assertEqual(len(one.boxSets()), 2)
    self.assertEqual(len(one.children()), 2)
    box4 = QBoxSet()
    self.assertAnswer(other.append(box4), True)
    self.assertAnswer(other.count(), 2)
    self.assertEqual(len(other.boxSets()), 2)
    self.assertEqual(len(other.children()), 2)
    #  bool QBoxPlotSeries::append(const QList<QBoxSet *> &boxes)
    self.assertAnswer(
        one.append(QList[QBoxSet]([QBoxSet(), QBoxSet()])), True)
    self.assertAnswer(one.count(), 4)
    self.assertEqual(len(one.boxSets()), 4)
    self.assertAnswer(
        other.append(QList[QBoxSet]([QBoxSet(), QBoxSet()])), True)
    self.assertAnswer(other.count(), 4)
    self.assertEqual(len(other.boxSets()), 4)
    self.assertAnswer(
        one.append(QList[QBoxSet]([QBoxSet(), QBoxSet()])), True)
    self.assertAnswer(one.count(), 6)
    self.assertEqual(len(one.boxSets()), 6)
    self.assertAnswer(
        other.append(QList[QBoxSet]([QBoxSet(), QBoxSet()])), True)
    self.assertAnswer(other.count(), 6)
    self.assertEqual(len(other.boxSets()), 6)

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  bool QBoxPlotSeries::remove(QBoxSet *box)
    box = QBoxSet()
    self.assertAnswer(one.remove(box), False)
    box2 = QBoxSet()
    self.assertAnswer(other.remove(box2), False)
    box3 = QBoxSet()
    self.assertAnswer(one.remove(box3), False)
    box4 = QBoxSet()
    self.assertAnswer(other.remove(box4), False)

  def test_take(self) -> None:
    """What 'take' answers."""
    one, other = self.one, self.other
    #  bool QBoxPlotSeries::take(QBoxSet *box)
    box = QBoxSet()
    self.assertAnswer(one.take(box), False)
    box2 = QBoxSet()
    self.assertAnswer(other.take(box2), False)
    box3 = QBoxSet()
    self.assertAnswer(one.take(box3), False)
    box4 = QBoxSet()
    self.assertAnswer(other.take(box4), False)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::clear()
    one.clear()
    other.clear()

  def test_box_outline_visible(self) -> None:
    """What 'boxOutlineVisible' answers."""
    one, other = self.one, self.other
    #  bool QBoxPlotSeries::boxOutlineVisible()
    self.assertAnswer(one.boxOutlineVisible(), True)
    self.assertAnswer(other.boxOutlineVisible(), True)

  def test_box_width(self) -> None:
    """What 'boxWidth' answers."""
    one, other = self.one, self.other
    #  qreal QBoxPlotSeries::boxWidth()
    self.assertAnswer(one.boxWidth(), 0.5)
    self.assertAnswer(other.boxWidth(), 0.5)

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::clicked(QBoxSet *boxset)
    boxset = QBoxSet()
    self.assertEmits(one.clicked, (boxset,), (boxset,))
    boxset2 = QBoxSet()
    self.assertEmits(other.clicked, (boxset2,), (boxset2,))

  def test_hovered(self) -> None:
    """What 'hovered' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::hovered(bool status, QBoxSet *boxset)
    boxset = QBoxSet()
    self.assertEmits(one.hovered, (True, boxset), (True, boxset))
    boxset2 = QBoxSet()
    self.assertEmits(other.hovered, (False, boxset2), (False, boxset2))

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::pressed(QBoxSet *boxset)
    boxset = QBoxSet()
    self.assertEmits(one.pressed, (boxset,), (boxset,))
    boxset2 = QBoxSet()
    self.assertEmits(other.pressed, (boxset2,), (boxset2,))

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::released(QBoxSet *boxset)
    boxset = QBoxSet()
    self.assertEmits(one.released, (boxset,), (boxset,))
    boxset2 = QBoxSet()
    self.assertEmits(other.released, (boxset2,), (boxset2,))

  def test_double_clicked(self) -> None:
    """What 'doubleClicked' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::doubleClicked(QBoxSet *boxset)
    boxset = QBoxSet()
    self.assertEmits(one.doubleClicked, (boxset,), (boxset,))
    boxset2 = QBoxSet()
    self.assertEmits(other.doubleClicked, (boxset2,), (boxset2,))

  def test_count_changed(self) -> None:
    """What 'countChanged' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::countChanged()
    self.assertEmits(one.countChanged, (), ())
    self.assertEmits(other.countChanged, (), ())

  def test_pen_changed(self) -> None:
    """What 'penChanged' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::penChanged()
    self.assertEmits(one.penChanged, (), ())
    self.assertEmits(other.penChanged, (), ())

  def test_brush_changed(self) -> None:
    """What 'brushChanged' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::brushChanged()
    self.assertEmits(one.brushChanged, (), ())
    self.assertEmits(other.brushChanged, (), ())

  def test_box_outline_visibility_changed(self) -> None:
    """What 'boxOutlineVisibilityChanged' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::boxOutlineVisibilityChanged()
    self.assertEmits(one.boxOutlineVisibilityChanged, (), ())
    self.assertEmits(other.boxOutlineVisibilityChanged, (), ())

  def test_box_width_changed(self) -> None:
    """What 'boxWidthChanged' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotSeries::boxWidthChanged()
    self.assertEmits(one.boxWidthChanged, (), ())
    self.assertEmits(other.boxWidthChanged, (), ())

class TestQBoxPlotSeriesOfQt(TestQBoxPlotSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
