"""
TestQCandlestickSeries asks each function of QCandlestickSeries what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractSeries, QCandlestickSeries
from cutienator.QtCharts import QCandlestickSet
from cutienator.QtCore import QList, QObject, Qt
from cutienator.QtGui import QBrush, QColor, QPen
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCandlestickSeries(CharonTest):
  """The functions of QCandlestickSeries."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCandlestickSeries()
    self.other = QCandlestickSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCandlestickSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCandlestickSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCandlestickSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCandlestickSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCandlestickSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCandlestickSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_sets(self) -> None:
    """What 'sets' answers."""
    one, other = self.one, self.other
    #  QList<QCandlestickSet *> QCandlestickSeries::sets() const
    self.assertEqual(len(one.sets()), 0)
    self.assertEqual(len(other.sets()), 0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QCandlestickSeries::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QCandlestickSeries::type() const
    self.assertAnswer(
        one.type(), QAbstractSeries.SeriesType.SeriesTypeCandlestick)
    self.assertAnswer(
        other.type(), QAbstractSeries.SeriesType.SeriesTypeCandlestick)

  def test_maximum_column_width(self) -> None:
    """What 'maximumColumnWidth' answers."""
    one, other = self.one, self.other
    #  qreal QCandlestickSeries::maximumColumnWidth() const
    self.assertAnswer(one.maximumColumnWidth(), -1.0)
    self.assertAnswer(other.maximumColumnWidth(), -1.0)

  def test_minimum_column_width(self) -> None:
    """What 'minimumColumnWidth' answers."""
    one, other = self.one, self.other
    #  qreal QCandlestickSeries::minimumColumnWidth() const
    self.assertAnswer(one.minimumColumnWidth(), 5.0)
    self.assertAnswer(other.minimumColumnWidth(), 5.0)

  def test_body_width(self) -> None:
    """What 'bodyWidth' answers."""
    one, other = self.one, self.other
    #  qreal QCandlestickSeries::bodyWidth() const
    self.assertAnswer(one.bodyWidth(), 0.5)
    self.assertAnswer(other.bodyWidth(), 0.5)

  def test_body_outline_visible(self) -> None:
    """What 'bodyOutlineVisible' answers."""
    one, other = self.one, self.other
    #  bool QCandlestickSeries::bodyOutlineVisible() const
    self.assertAnswer(one.bodyOutlineVisible(), True)
    self.assertAnswer(other.bodyOutlineVisible(), True)

  def test_caps_width(self) -> None:
    """What 'capsWidth' answers."""
    one, other = self.one, self.other
    #  qreal QCandlestickSeries::capsWidth() const
    self.assertAnswer(one.capsWidth(), 0.5)
    self.assertAnswer(other.capsWidth(), 0.5)

  def test_caps_visible(self) -> None:
    """What 'capsVisible' answers."""
    one, other = self.one, self.other
    #  bool QCandlestickSeries::capsVisible() const
    self.assertAnswer(one.capsVisible(), False)
    self.assertAnswer(other.capsVisible(), False)

  def test_increasing_color(self) -> None:
    """What 'increasingColor' answers."""
    one, other = self.one, self.other
    #  QColor QCandlestickSeries::increasingColor() const
    self.assertAnswer(one.increasingColor(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.increasingColor(), QColor(0, 0, 0, 0))

  def test_decreasing_color(self) -> None:
    """What 'decreasingColor' answers."""
    one, other = self.one, self.other
    #  QColor QCandlestickSeries::decreasingColor() const
    self.assertAnswer(one.decreasingColor(), QColor(1, 2, 0, 255))
    self.assertAnswer(other.decreasingColor(), QColor(1, 2, 0, 255))

  def test_brush(self) -> None:
    """What 'brush' answers."""
    one, other = self.one, self.other
    #  QBrush QCandlestickSeries::brush() const
    self.assertAnswer(
        one.brush(), QBrush(QColor(1, 2, 0, 255), Qt.BrushStyle(8)))
    self.assertAnswer(
        other.brush(), QBrush(QColor(1, 2, 0, 255), Qt.BrushStyle(8)))

  def test_pen(self) -> None:
    """What 'pen' answers."""
    one, other = self.one, self.other
    #  QPen QCandlestickSeries::pen() const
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

  def test_set_maximum_column_width(self) -> None:
    """What 'setMaximumColumnWidth' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::setMaximumColumnWidth(qreal
    #      maximumColumnWidth)
    one.setMaximumColumnWidth(1.5)
    self.assertAnswer(one.maximumColumnWidth(), 1.5)
    other.setMaximumColumnWidth(0.25)
    self.assertAnswer(other.maximumColumnWidth(), 0.25)

  def test_set_minimum_column_width(self) -> None:
    """What 'setMinimumColumnWidth' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::setMinimumColumnWidth(qreal
    #      minimumColumnWidth)
    one.setMinimumColumnWidth(1.5)
    self.assertAnswer(one.minimumColumnWidth(), 1.5)
    other.setMinimumColumnWidth(0.25)
    self.assertAnswer(other.minimumColumnWidth(), 0.25)

  def test_set_body_width(self) -> None:
    """What 'setBodyWidth' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::setBodyWidth(qreal bodyWidth)
    one.setBodyWidth(1.5)
    self.assertAnswer(one.bodyWidth(), 1.0)
    other.setBodyWidth(0.25)
    self.assertAnswer(other.bodyWidth(), 0.25)

  def test_set_body_outline_visible(self) -> None:
    """What 'setBodyOutlineVisible' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::setBodyOutlineVisible(bool
    #      bodyOutlineVisible)
    one.setBodyOutlineVisible(True)
    other.setBodyOutlineVisible(False)
    self.assertAnswer(other.bodyOutlineVisible(), False)

  def test_set_caps_width(self) -> None:
    """What 'setCapsWidth' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::setCapsWidth(qreal capsWidth)
    one.setCapsWidth(1.5)
    self.assertAnswer(one.capsWidth(), 1.0)
    other.setCapsWidth(0.25)
    self.assertAnswer(other.capsWidth(), 0.25)

  def test_set_caps_visible(self) -> None:
    """What 'setCapsVisible' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::setCapsVisible(bool capsVisible)
    one.setCapsVisible(True)
    self.assertAnswer(one.capsVisible(), True)
    other.setCapsVisible(False)

  def test_set_increasing_color(self) -> None:
    """What 'setIncreasingColor' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::setIncreasingColor(const QColor
    #      &increasingColor)
    one.setIncreasingColor(QColor(12, 34, 56))
    self.assertAnswer(one.increasingColor(), QColor(12, 34, 56, 255))
    other.setIncreasingColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.increasingColor(), QColor(200, 100, 50, 128))

  def test_set_decreasing_color(self) -> None:
    """What 'setDecreasingColor' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::setDecreasingColor(const QColor
    #      &decreasingColor)
    one.setDecreasingColor(QColor(12, 34, 56))
    self.assertAnswer(one.decreasingColor(), QColor(12, 34, 56, 255))
    other.setDecreasingColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.decreasingColor(), QColor(200, 100, 50, 128))

  def test_set_brush(self) -> None:
    """What 'setBrush' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::setBrush(const QBrush &brush)
    one.setBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(one.increasingColor(), QColor(12, 34, 56, 128))
    self.assertAnswer(one.decreasingColor(), QColor(12, 34, 56, 255))
    self.assertAnswer(
        one.brush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setBrush(QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(other.increasingColor(), QColor(200, 100, 50, 128))
    self.assertAnswer(other.decreasingColor(), QColor(200, 100, 50, 255))
    self.assertAnswer(
        other.brush(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_pen(self) -> None:
    """What 'setPen' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::setPen(const QPen &pen)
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
    """What a new QCandlestickSeries answers."""
    #  QCandlestickSeries::QCandlestickSeries(QObject *parent)
    parent = QObject()
    made = QCandlestickSeries(parent)
    parent2 = QObject()
    made = QCandlestickSeries(parent2)
    made = QCandlestickSeries()

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  bool QCandlestickSeries::append(QCandlestickSet *set)
    set = QCandlestickSet()
    self.assertAnswer(one.append(set), True)
    self.assertEqual(len(one.sets()), 1)
    self.assertAnswer(one.count(), 1)
    set2 = QCandlestickSet()
    self.assertAnswer(other.append(set2), True)
    self.assertEqual(len(other.sets()), 1)
    self.assertAnswer(other.count(), 1)
    set3 = QCandlestickSet()
    self.assertAnswer(one.append(set3), True)
    self.assertEqual(len(one.sets()), 2)
    self.assertAnswer(one.count(), 2)
    set4 = QCandlestickSet()
    self.assertAnswer(other.append(set4), True)
    self.assertEqual(len(other.sets()), 2)
    self.assertAnswer(other.count(), 2)
    #  bool QCandlestickSeries::append(const QList<QCandlestickSet *> &sets)
    self.assertAnswer(
        one.append(
            QList[QCandlestickSet]([QCandlestickSet(), QCandlestickSet()])),
        True)
    self.assertEqual(len(one.sets()), 4)
    self.assertAnswer(one.count(), 4)
    self.assertAnswer(
        other.append(
            QList[QCandlestickSet]([QCandlestickSet(), QCandlestickSet()])),
        True)
    self.assertEqual(len(other.sets()), 4)
    self.assertAnswer(other.count(), 4)
    self.assertAnswer(
        one.append(
            QList[QCandlestickSet]([QCandlestickSet(), QCandlestickSet()])),
        True)
    self.assertEqual(len(one.sets()), 6)
    self.assertAnswer(one.count(), 6)
    self.assertAnswer(
        other.append(
            QList[QCandlestickSet]([QCandlestickSet(), QCandlestickSet()])),
        True)
    self.assertEqual(len(other.sets()), 6)
    self.assertAnswer(other.count(), 6)

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  bool QCandlestickSeries::remove(QCandlestickSet *set)
    set = QCandlestickSet()
    self.assertAnswer(one.remove(set), False)
    set2 = QCandlestickSet()
    self.assertAnswer(other.remove(set2), False)
    set3 = QCandlestickSet()
    self.assertAnswer(one.remove(set3), False)
    set4 = QCandlestickSet()
    self.assertAnswer(other.remove(set4), False)
    #  bool QCandlestickSeries::remove(const QList<QCandlestickSet *> &sets)
    self.assertAnswer(
        one.remove(
            QList[QCandlestickSet]([QCandlestickSet(), QCandlestickSet()])),
        False)
    self.assertAnswer(
        other.remove(
            QList[QCandlestickSet]([QCandlestickSet(), QCandlestickSet()])),
        False)
    self.assertAnswer(
        one.remove(
            QList[QCandlestickSet]([QCandlestickSet(), QCandlestickSet()])),
        False)
    self.assertAnswer(
        other.remove(
            QList[QCandlestickSet]([QCandlestickSet(), QCandlestickSet()])),
        False)

  def test_take(self) -> None:
    """What 'take' answers."""
    one, other = self.one, self.other
    #  bool QCandlestickSeries::take(QCandlestickSet *set)
    set = QCandlestickSet()
    self.assertAnswer(one.take(set), False)
    set2 = QCandlestickSet()
    self.assertAnswer(other.take(set2), False)
    set3 = QCandlestickSet()
    self.assertAnswer(one.take(set3), False)
    set4 = QCandlestickSet()
    self.assertAnswer(other.take(set4), False)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::clear()
    one.clear()
    other.clear()

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::clicked(QCandlestickSet *set)
    set = QCandlestickSet()
    self.assertEmits(one.clicked, (set,), (set,))
    set2 = QCandlestickSet()
    self.assertEmits(other.clicked, (set2,), (set2,))

  def test_hovered(self) -> None:
    """What 'hovered' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::hovered(bool status, QCandlestickSet *set)
    set = QCandlestickSet()
    self.assertEmits(one.hovered, (True, set), (True, set))
    set2 = QCandlestickSet()
    self.assertEmits(other.hovered, (False, set2), (False, set2))

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::pressed(QCandlestickSet *set)
    set = QCandlestickSet()
    self.assertEmits(one.pressed, (set,), (set,))
    set2 = QCandlestickSet()
    self.assertEmits(other.pressed, (set2,), (set2,))

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::released(QCandlestickSet *set)
    set = QCandlestickSet()
    self.assertEmits(one.released, (set,), (set,))
    set2 = QCandlestickSet()
    self.assertEmits(other.released, (set2,), (set2,))

  def test_double_clicked(self) -> None:
    """What 'doubleClicked' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::doubleClicked(QCandlestickSet *set)
    set = QCandlestickSet()
    self.assertEmits(one.doubleClicked, (set,), (set,))
    set2 = QCandlestickSet()
    self.assertEmits(other.doubleClicked, (set2,), (set2,))

  def test_count_changed(self) -> None:
    """What 'countChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::countChanged()
    self.assertEmits(one.countChanged, (), ())
    self.assertEmits(other.countChanged, (), ())

  def test_maximum_column_width_changed(self) -> None:
    """What 'maximumColumnWidthChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::maximumColumnWidthChanged()
    self.assertEmits(one.maximumColumnWidthChanged, (), ())
    self.assertEmits(other.maximumColumnWidthChanged, (), ())

  def test_minimum_column_width_changed(self) -> None:
    """What 'minimumColumnWidthChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::minimumColumnWidthChanged()
    self.assertEmits(one.minimumColumnWidthChanged, (), ())
    self.assertEmits(other.minimumColumnWidthChanged, (), ())

  def test_body_width_changed(self) -> None:
    """What 'bodyWidthChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::bodyWidthChanged()
    self.assertEmits(one.bodyWidthChanged, (), ())
    self.assertEmits(other.bodyWidthChanged, (), ())

  def test_body_outline_visibility_changed(self) -> None:
    """What 'bodyOutlineVisibilityChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::bodyOutlineVisibilityChanged()
    self.assertEmits(one.bodyOutlineVisibilityChanged, (), ())
    self.assertEmits(other.bodyOutlineVisibilityChanged, (), ())

  def test_caps_width_changed(self) -> None:
    """What 'capsWidthChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::capsWidthChanged()
    self.assertEmits(one.capsWidthChanged, (), ())
    self.assertEmits(other.capsWidthChanged, (), ())

  def test_caps_visibility_changed(self) -> None:
    """What 'capsVisibilityChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::capsVisibilityChanged()
    self.assertEmits(one.capsVisibilityChanged, (), ())
    self.assertEmits(other.capsVisibilityChanged, (), ())

  def test_increasing_color_changed(self) -> None:
    """What 'increasingColorChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::increasingColorChanged()
    self.assertEmits(one.increasingColorChanged, (), ())
    self.assertEmits(other.increasingColorChanged, (), ())

  def test_decreasing_color_changed(self) -> None:
    """What 'decreasingColorChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::decreasingColorChanged()
    self.assertEmits(one.decreasingColorChanged, (), ())
    self.assertEmits(other.decreasingColorChanged, (), ())

  def test_brush_changed(self) -> None:
    """What 'brushChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::brushChanged()
    self.assertEmits(one.brushChanged, (), ())
    self.assertEmits(other.brushChanged, (), ())

  def test_pen_changed(self) -> None:
    """What 'penChanged' answers."""
    one, other = self.one, self.other
    #  void QCandlestickSeries::penChanged()
    self.assertEmits(one.penChanged, (), ())
    self.assertEmits(other.penChanged, (), ())

class TestQCandlestickSeriesOfQt(TestQCandlestickSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
