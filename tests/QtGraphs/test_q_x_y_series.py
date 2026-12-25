"""
TestQXYSeries asks each function of QXYSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QPoint, QPointF, QVariant
from cutienator.QtGraphs import QLineSeries, QXYSeries
from cutienator.QtGui import QColor, QGuiApplication

from tests.charon_test import CharonTest


class TestQXYSeries(CharonTest):
  """The functions of QXYSeries."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLineSeries()
    self.other = QLineSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QXYSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QXYSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QXYSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QXYSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(QXYSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QXYSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_find(self) -> None:
    """What 'find' answers."""
    one, other = self.one, self.other
    #  qsizetype QXYSeries::find(QPointF point) const
    self.assertAnswer(one.find(QPointF(1.5, -2.0)), -1)
    self.assertAnswer(other.find(QPointF(-0.75, 3.25)), -1)

  def test_points(self) -> None:
    """What 'points' answers."""
    one, other = self.one, self.other
    #  QList<QPointF> QXYSeries::points() const
    self.assertAnswer(one.points(), QList[QPointF]([]))
    self.assertAnswer(other.points(), QList[QPointF]([]))

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QXYSeries::color() const
    self.assertAnswer(one.color(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.color(), QColor(0, 0, 0, 0))

  def test_selected_color(self) -> None:
    """What 'selectedColor' answers."""
    one, other = self.one, self.other
    #  QColor QXYSeries::selectedColor() const
    self.assertAnswer(one.selectedColor(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.selectedColor(), QColor(0, 0, 0, 0))

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  qsizetype QXYSeries::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_values(self) -> None:
    """What 'values' answers."""
    one, other = self.one, self.other
    #  QVariantList QXYSeries::values() const
    self.assertAnswer(one.values(), QList[QVariant]([]))
    self.assertAnswer(other.values(), QList[QVariant]([]))

  def test_is_point_selected(self) -> None:
    """What 'isPointSelected' answers."""
    one, other = self.one, self.other
    #  bool QXYSeries::isPointSelected(qsizetype index) const
    self.assertAnswer(one.isPointSelected(2), False)
    self.assertAnswer(other.isPointSelected(3), False)
    self.assertAnswer(one.isPointSelected(5), False)
    self.assertAnswer(other.isPointSelected(7), False)

  def test_selected_points(self) -> None:
    """What 'selectedPoints' answers."""
    one, other = self.one, self.other
    #  QList<qsizetype> QXYSeries::selectedPoints() const
    self.assertAnswer(one.selectedPoints(), QList['qsizetype']([]))
    self.assertAnswer(other.selectedPoints(), QList['qsizetype']([]))

  def test_point_delegate(self) -> None:
    """What 'pointDelegate' answers."""
    one, other = self.one, self.other
    #  QQmlComponent *QXYSeries::pointDelegate() const
    self.assertIsNone(one.pointDelegate())
    self.assertIsNone(other.pointDelegate())

  def test_is_draggable(self) -> None:
    """What 'isDraggable' answers."""
    one, other = self.one, self.other
    #  bool QXYSeries::isDraggable() const
    self.assertAnswer(one.isDraggable(), False)
    self.assertAnswer(other.isDraggable(), False)

  def test_value_mapping(self) -> None:
    """What 'valueMapping' answers."""
    one, other = self.one, self.other
    #  ValueMapping QXYSeries::valueMapping() const
    self.assertAnswer(one.valueMapping(), QXYSeries.ValueMapping.Y)
    self.assertAnswer(other.valueMapping(), QXYSeries.ValueMapping.Y)

  def test_value_min(self) -> None:
    """What 'valueMin' answers."""
    one, other = self.one, self.other
    #  qreal QXYSeries::valueMin() const
    self.assertAnswer(one.valueMin(), 0.0)
    self.assertAnswer(other.valueMin(), 0.0)

  def test_step_size(self) -> None:
    """What 'stepSize' answers."""
    one, other = self.one, self.other
    #  qreal QXYSeries::stepSize() const
    self.assertAnswer(one.stepSize(), 1.0)
    self.assertAnswer(other.stepSize(), 1.0)

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setColor(QColor newColor)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))

  def test_set_selected_color(self) -> None:
    """What 'setSelectedColor' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setSelectedColor(QColor color)
    one.setSelectedColor(QColor(12, 34, 56))
    self.assertAnswer(one.selectedColor(), QColor(12, 34, 56, 255))
    other.setSelectedColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.selectedColor(), QColor(200, 100, 50, 128))

  def test_set_values(self) -> None:
    """What 'setValues' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setValues(QVariantList values)
    one.setValues(
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]))
    self.assertAnswer(
        one.points(),
        QList[QPointF](
            [
                QPointF(0.0, 5.0),
                QPointF(1.0, 12.0),
                QPointF(2.0, 2.5),
                QPointF(3.0, 5.0),
                QPointF(4.0, 12.0),
                QPointF(5.0, 2.5),
                QPointF(6.0, 5.0),
                QPointF(7.0, 12.0)]))
    self.assertAnswer(one.count(), 8)
    self.assertAnswer(
        one.values(),
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]))
    other.setValues(
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]))
    self.assertAnswer(
        other.points(),
        QList[QPointF](
            [
                QPointF(0.0, 12.0),
                QPointF(1.0, 2.5),
                QPointF(2.0, 5.0),
                QPointF(3.0, 12.0),
                QPointF(4.0, 2.5),
                QPointF(5.0, 5.0),
                QPointF(6.0, 12.0),
                QPointF(7.0, 2.5)]))
    self.assertAnswer(other.count(), 8)
    self.assertAnswer(
        other.values(),
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]))

  def test_set_point_selected(self) -> None:
    """What 'setPointSelected' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setPointSelected(qsizetype index, bool selected)
    one.setPointSelected(2, True)
    other.setPointSelected(3, False)

  def test_set_draggable(self) -> None:
    """What 'setDraggable' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setDraggable(bool newDraggable)
    one.setDraggable(True)
    self.assertAnswer(one.isDraggable(), True)
    other.setDraggable(False)

  def test_set_value_mapping(self) -> None:
    """What 'setValueMapping' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setValueMapping(ValueMapping newHint)
    one.setValueMapping(QXYSeries.ValueMapping.Y)
    other.setValueMapping(QXYSeries.ValueMapping.Y)

  def test_set_value_min(self) -> None:
    """What 'setValueMin' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setValueMin(qreal newMin)
    one.setValueMin(1.5)
    self.assertAnswer(one.valueMin(), 1.5)
    other.setValueMin(0.25)
    self.assertAnswer(other.valueMin(), 0.25)

  def test_set_step_size(self) -> None:
    """What 'setStepSize' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::setStepSize(qreal stepSize)
    one.setStepSize(1.5)
    self.assertAnswer(one.stepSize(), 1.5)
    other.setStepSize(0.25)
    self.assertAnswer(other.stepSize(), 0.25)

  def test_lshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QXYSeries &QXYSeries::operator<<(QPointF point)
    one << QPointF(1.5, -2.0)
    self.assertAnswer(one.points(), QList[QPointF]([QPointF(1.5, -2.0)]))
    self.assertAnswer(one.count(), 1)
    other << QPointF(-0.75, 3.25)
    self.assertAnswer(other.points(), QList[QPointF]([QPointF(-0.75, 3.25)]))
    self.assertAnswer(other.count(), 1)
    #  QXYSeries &QXYSeries::operator<<(const QList<QPointF> &points)
    one << QList[QPointF](
        [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)])
    self.assertAnswer(
        one.points(),
        QList[QPointF](
            [
                QPointF(1.5, -2.0),
                QPointF(1.5, -2.0),
                QPointF(-0.75, 3.25),
                QPointF(4.0, 0.5)]))
    self.assertAnswer(one.count(), 4)
    other << QList[QPointF](
        [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)])
    self.assertAnswer(
        other.points(),
        QList[QPointF](
            [
                QPointF(-0.75, 3.25),
                QPointF(-0.75, 3.25),
                QPointF(4.0, 0.5),
                QPointF(1.5, -2.0)]))
    self.assertAnswer(other.count(), 4)

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::append(qreal x, qreal y)
    one.append(1.5, 0.25)
    self.assertAnswer(one.points(), QList[QPointF]([QPointF(1.5, 0.25)]))
    self.assertAnswer(one.count(), 1)
    other.append(0.25, 3.0)
    self.assertAnswer(other.points(), QList[QPointF]([QPointF(0.25, 3.0)]))
    self.assertAnswer(other.count(), 1)
    #  void QXYSeries::append(QPointF point)
    one.append(QPointF(1.5, -2.0))
    self.assertAnswer(
        one.points(),
        QList[QPointF]([QPointF(1.5, 0.25), QPointF(1.5, -2.0)]))
    self.assertAnswer(one.count(), 2)
    other.append(QPointF(-0.75, 3.25))
    self.assertAnswer(
        other.points(),
        QList[QPointF]([QPointF(0.25, 3.0), QPointF(-0.75, 3.25)]))
    self.assertAnswer(other.count(), 2)
    #  void QXYSeries::append(const QList<QPointF> &points)
    one.append(
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    self.assertAnswer(
        one.points(),
        QList[QPointF](
            [
                QPointF(1.5, 0.25),
                QPointF(1.5, -2.0),
                QPointF(1.5, -2.0),
                QPointF(-0.75, 3.25),
                QPointF(4.0, 0.5)]))
    self.assertAnswer(one.count(), 5)
    other.append(
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))
    self.assertAnswer(
        other.points(),
        QList[QPointF](
            [
                QPointF(0.25, 3.0),
                QPointF(-0.75, 3.25),
                QPointF(-0.75, 3.25),
                QPointF(4.0, 0.5),
                QPointF(1.5, -2.0)]))
    self.assertAnswer(other.count(), 5)

  def test_replace(self) -> None:
    """What 'replace' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::replace(qreal oldX, qreal oldY, qreal newX, qreal
    #      newY)
    one.replace(1.5, 0.25, 3.0, -2.5)
    other.replace(0.25, 3.0, -2.5, 1.5)
    #  void QXYSeries::replace(QPointF oldPoint, QPointF newPoint)
    one.replace(QPointF(1.5, -2.0), QPointF(-0.75, 3.25))
    other.replace(QPointF(-0.75, 3.25), QPointF(4.0, 0.5))
    #  void QXYSeries::replace(qsizetype index, qreal newX, qreal newY)
    one.replace(2, 1.5, 0.25)
    other.replace(3, 0.25, 3.0)
    #  void QXYSeries::replace(qsizetype index, QPointF newPoint)
    one.replace(2, QPointF(1.5, -2.0))
    other.replace(3, QPointF(-0.75, 3.25))
    #  void QXYSeries::replace(const QList<QPointF> &points)
    one.replace(
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    self.assertAnswer(
        one.points(),
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    self.assertAnswer(one.count(), 3)
    other.replace(
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))
    self.assertAnswer(
        other.points(),
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))
    self.assertAnswer(other.count(), 3)

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::remove(qreal x, qreal y)
    one.remove(1.5, 0.25)
    other.remove(0.25, 3.0)
    #  void QXYSeries::remove(QPointF point)
    one.remove(QPointF(1.5, -2.0))
    other.remove(QPointF(-0.75, 3.25))
    #  void QXYSeries::remove(qsizetype index)
    one.remove(2)
    other.remove(3)

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::insert(qsizetype index, QPointF point)
    one.insert(2, QPointF(1.5, -2.0))
    self.assertAnswer(one.points(), QList[QPointF]([QPointF(1.5, -2.0)]))
    self.assertAnswer(one.count(), 1)
    other.insert(3, QPointF(-0.75, 3.25))
    self.assertAnswer(other.points(), QList[QPointF]([QPointF(-0.75, 3.25)]))
    self.assertAnswer(other.count(), 1)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::clear()
    one.clear()
    other.clear()

  def test_remove_multiple(self) -> None:
    """What 'removeMultiple' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::removeMultiple(qsizetype index, qsizetype count)
    one.removeMultiple(2, 3)
    other.removeMultiple(3, 5)

  def test_take(self) -> None:
    """What 'take' answers."""
    one, other = self.one, self.other
    #  bool QXYSeries::take(QPointF point)
    self.assertAnswer(one.take(QPointF(1.5, -2.0)), False)
    self.assertAnswer(other.take(QPointF(-0.75, 3.25)), False)
    self.assertAnswer(one.take(QPointF(4.0, 0.5)), False)
    self.assertAnswer(other.take(QPointF(1.5, -2.0)), False)

  def test_select_point(self) -> None:
    """What 'selectPoint' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::selectPoint(qsizetype index)
    one.selectPoint(2)
    other.selectPoint(3)

  def test_deselect_point(self) -> None:
    """What 'deselectPoint' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::deselectPoint(qsizetype index)
    one.deselectPoint(2)
    other.deselectPoint(3)

  def test_select_all_points(self) -> None:
    """What 'selectAllPoints' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::selectAllPoints()
    one.selectAllPoints()
    other.selectAllPoints()

  def test_deselect_all_points(self) -> None:
    """What 'deselectAllPoints' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::deselectAllPoints()
    one.deselectAllPoints()
    other.deselectAllPoints()

  def test_select_points(self) -> None:
    """What 'selectPoints' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::selectPoints(const QList<qsizetype> &indexes)
    one.selectPoints(QList['qsizetype']([2, 3, 5, 7, 2, 3, 5, 7]))
    other.selectPoints(QList['qsizetype']([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_deselect_points(self) -> None:
    """What 'deselectPoints' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::deselectPoints(const QList<qsizetype> &indexes)
    one.deselectPoints(QList['qsizetype']([2, 3, 5, 7, 2, 3, 5, 7]))
    other.deselectPoints(QList['qsizetype']([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_toggle_selection(self) -> None:
    """What 'toggleSelection' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::toggleSelection(const QList<qsizetype> &indexes)
    one.toggleSelection(QList['qsizetype']([2, 3, 5, 7, 2, 3, 5, 7]))
    other.toggleSelection(QList['qsizetype']([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_point_replaced(self) -> None:
    """What 'pointReplaced' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointReplaced(qsizetype index)
    self.assertEmits(one.pointReplaced, (2,), (2,))
    self.assertEmits(other.pointReplaced, (3,), (3,))

  def test_point_removed(self) -> None:
    """What 'pointRemoved' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointRemoved(qsizetype index)
    self.assertEmits(one.pointRemoved, (2,), (2,))
    self.assertEmits(other.pointRemoved, (3,), (3,))

  def test_point_added(self) -> None:
    """What 'pointAdded' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointAdded(qsizetype index)
    self.assertEmits(one.pointAdded, (2,), (2,))
    self.assertEmits(other.pointAdded, (3,), (3,))

  def test_points_added(self) -> None:
    """What 'pointsAdded' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointsAdded(qsizetype start, qsizetype end)
    self.assertEmits(one.pointsAdded, (2, 3), (2, 3))
    self.assertEmits(other.pointsAdded, (3, 5), (3, 5))

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::colorChanged(QColor color)
    self.assertEmits(
        one.colorChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_selected_color_changed(self) -> None:
    """What 'selectedColorChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::selectedColorChanged(QColor color)
    self.assertEmits(
        one.selectedColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.selectedColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_points_replaced(self) -> None:
    """What 'pointsReplaced' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointsReplaced()
    self.assertEmits(one.pointsReplaced, (), ())
    self.assertEmits(other.pointsReplaced, (), ())

  def test_points_removed(self) -> None:
    """What 'pointsRemoved' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointsRemoved(qsizetype index, qsizetype count)
    self.assertEmits(one.pointsRemoved, (2, 3), (2, 3))
    self.assertEmits(other.pointsRemoved, (3, 5), (3, 5))

  def test_selected_points_changed(self) -> None:
    """What 'selectedPointsChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::selectedPointsChanged()
    self.assertEmits(one.selectedPointsChanged, (), ())
    self.assertEmits(other.selectedPointsChanged, (), ())

  def test_point_delegate_changed(self) -> None:
    """What 'pointDelegateChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pointDelegateChanged()
    self.assertEmits(one.pointDelegateChanged, (), ())
    self.assertEmits(other.pointDelegateChanged, (), ())

  def test_draggable_changed(self) -> None:
    """What 'draggableChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::draggableChanged()
    self.assertEmits(one.draggableChanged, (), ())
    self.assertEmits(other.draggableChanged, (), ())

  def test_series_updated(self) -> None:
    """What 'seriesUpdated' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::seriesUpdated()
    self.assertEmits(one.seriesUpdated, (), ())
    self.assertEmits(other.seriesUpdated, (), ())

  def test_count_changed(self) -> None:
    """What 'countChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::countChanged()
    self.assertEmits(one.countChanged, (), ())
    self.assertEmits(other.countChanged, (), ())

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::clicked(QPoint point)
    self.assertEmits(one.clicked, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(other.clicked, (QPoint(-7, 5),), (QPoint(-7, 5),))

  def test_double_clicked(self) -> None:
    """What 'doubleClicked' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::doubleClicked(QPoint point)
    self.assertEmits(one.doubleClicked, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(other.doubleClicked, (QPoint(-7, 5),), (QPoint(-7, 5),))

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::pressed(QPoint point)
    self.assertEmits(one.pressed, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(other.pressed, (QPoint(-7, 5),), (QPoint(-7, 5),))

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::released(QPoint point)
    self.assertEmits(one.released, (QPoint(3, -4),), (QPoint(3, -4),))
    self.assertEmits(other.released, (QPoint(-7, 5),), (QPoint(-7, 5),))

  def test_values_changed(self) -> None:
    """What 'valuesChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::valuesChanged(const QVariantList &values)
    self.assertEmits(
        one.valuesChanged,
        (
            QList[QVariant](
                [
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12')]),),
        (
            QList[QVariant](
                [
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12')]),))
    self.assertEmits(
        other.valuesChanged,
        (
            QList[QVariant](
                [
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5)]),),
        (
            QList[QVariant](
                [
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5)]),))

  def test_value_mapping_changed(self) -> None:
    """What 'valueMappingChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::valueMappingChanged(QXYSeries::ValueMapping newHint)
    self.assertEmits(
        one.valueMappingChanged,
        (QXYSeries.ValueMapping.Y,),
        (QXYSeries.ValueMapping.Y,))
    self.assertEmits(
        other.valueMappingChanged,
        (QXYSeries.ValueMapping.Y,),
        (QXYSeries.ValueMapping.Y,))

  def test_value_min_changed(self) -> None:
    """What 'valueMinChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::valueMinChanged(qreal newMin)
    self.assertEmits(one.valueMinChanged, (1.5,), (1.5,))
    self.assertEmits(other.valueMinChanged, (0.25,), (0.25,))

  def test_step_size_changed(self) -> None:
    """What 'stepSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QXYSeries::stepSizeChanged(qreal newStepSize)
    self.assertEmits(one.stepSizeChanged, (1.5,), (1.5,))
    self.assertEmits(other.stepSizeChanged, (0.25,), (0.25,))
