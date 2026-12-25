"""
TestQBarSet asks each function of QBarSet what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QBarSet
from cutienator.QtCore import QList, QObject, Qt
from cutienator.QtGui import QBrush, QColor, QFont, QPen
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQBarSet(CharonTest):
  """The functions of QBarSet."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBarSet('Hello World')
    self.other = QBarSet('abcdefgh')

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QBarSet::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QBarSet.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QBarSet.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBarSet.tr('Hello World'), 'Hello World')
    self.assertAnswer(QBarSet.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QBarSet::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_label(self) -> None:
    """What 'label' answers."""
    one, other = self.one, self.other
    #  QString QBarSet::label() const
    self.assertAnswer(one.label(), 'Hello World')
    self.assertAnswer(other.label(), 'abcdefgh')

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  qreal QBarSet::at(const int index) const
    self.assertAnswer(one.at(2), 0.0)
    self.assertAnswer(other.at(3), 0.0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QBarSet::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_sum(self) -> None:
    """What 'sum' answers."""
    one, other = self.one, self.other
    #  qreal QBarSet::sum() const
    self.assertAnswer(one.sum(), 0.0)
    self.assertAnswer(other.sum(), 0.0)

  def test_pen(self) -> None:
    """What 'pen' answers."""
    one, other = self.one, self.other
    #  QPen QBarSet::pen() const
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
    #  QBrush QBarSet::brush() const
    self.assertAnswer(
        one.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.brush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_label_brush(self) -> None:
    """What 'labelBrush' answers."""
    one, other = self.one, self.other
    #  QBrush QBarSet::labelBrush() const
    self.assertAnswer(
        one.labelBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        other.labelBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))

  def test_selected_color(self) -> None:
    """What 'selectedColor' answers."""
    one, other = self.one, self.other
    #  QColor QBarSet::selectedColor() const
    self.assertAnswer(one.selectedColor(), QColor())
    self.assertAnswer(other.selectedColor(), QColor())

  def test_is_bar_selected(self) -> None:
    """What 'isBarSelected' answers."""
    one, other = self.one, self.other
    #  bool QBarSet::isBarSelected(int index) const
    self.assertAnswer(one.isBarSelected(2), False)
    self.assertAnswer(other.isBarSelected(3), False)
    self.assertAnswer(one.isBarSelected(5), False)
    self.assertAnswer(other.isBarSelected(7), False)

  def test_selected_bars(self) -> None:
    """What 'selectedBars' answers."""
    one, other = self.one, self.other
    #  QList<int> QBarSet::selectedBars() const
    self.assertAnswer(one.selectedBars(), QList[int]([]))
    self.assertAnswer(other.selectedBars(), QList[int]([]))

  def test_set_label(self) -> None:
    """What 'setLabel' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setLabel(const QString label)
    one.setLabel('Hello World')
    other.setLabel('abcdefgh')

  def test_set_pen(self) -> None:
    """What 'setPen' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setPen(const QPen &pen)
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

  def test_set_brush(self) -> None:
    """What 'setBrush' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setBrush(const QBrush &brush)
    one.setBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.brush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setBrush(QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.brush(), QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_label_brush(self) -> None:
    """What 'setLabelBrush' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setLabelBrush(const QBrush &brush)
    one.setLabelBrush(QBrush(QColor(12, 34, 56)))
    self.assertAnswer(
        one.labelBrush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setLabelBrush(
        QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern))
    self.assertAnswer(
        other.labelBrush(),
        QBrush(QColor(200, 100, 50, 255), Qt.BrushStyle(5)))

  def test_set_label_font(self) -> None:
    """What 'setLabelFont' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setLabelFont(const QFont &font)
    one.setLabelFont(QFont('Hello World', 12))
    self.assertAnswer(one.labelFont(), QFont('Hello World', 12, 400, False))
    other.setLabelFont(QFont('abcdefgh', 9, 75))
    self.assertAnswer(other.labelFont(), QFont('abcdefgh', 9, 75, False))

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setColor(QColor color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.brush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.brush(), QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))

  def test_set_border_color(self) -> None:
    """What 'setBorderColor' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setBorderColor(QColor color)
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

  def test_set_label_color(self) -> None:
    """What 'setLabelColor' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setLabelColor(QColor color)
    one.setLabelColor(QColor(12, 34, 56))
    self.assertAnswer(
        one.labelBrush(), QBrush(QColor(12, 34, 56, 255), Qt.BrushStyle(1)))
    other.setLabelColor(QColor(200, 100, 50, 128))
    self.assertAnswer(
        other.labelBrush(),
        QBrush(QColor(200, 100, 50, 128), Qt.BrushStyle(1)))

  def test_set_selected_color(self) -> None:
    """What 'setSelectedColor' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setSelectedColor(const QColor &color)
    one.setSelectedColor(QColor(12, 34, 56))
    self.assertAnswer(one.selectedColor(), QColor(12, 34, 56, 255))
    other.setSelectedColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.selectedColor(), QColor(200, 100, 50, 128))

  def test_set_bar_selected(self) -> None:
    """What 'setBarSelected' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setBarSelected(int index, bool selected)
    one.setBarSelected(2, True)
    other.setBarSelected(3, False)

  def test_lshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QBarSet &QBarSet::operator<<(const qreal &value)
    one << 1.5
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.sum(), 1.5)
    other << 0.25
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.sum(), 0.25)

  def test_made(self) -> None:
    """What a new QBarSet answers."""
    #  QBarSet::QBarSet(const QString label, QObject *parent)
    parent = QObject()
    made = QBarSet('Hello World', parent)
    parent2 = QObject()
    made = QBarSet('abcdefgh', parent2)
    self.assertAnswer(made.label(), 'abcdefgh')
    made = QBarSet('Hello World')

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QBarSet::append(const qreal value)
    one.append(1.5)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.sum(), 1.5)
    other.append(0.25)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.sum(), 0.25)
    #  void QBarSet::append(const QList<qreal> &values)
    one.append(QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(one.count(), 9)
    self.assertAnswer(one.sum(), 6.0)
    other.append(QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(other.count(), 9)
    self.assertAnswer(other.sum(), 4.75)

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  void QBarSet::remove(const int index, const int count)
    one.remove(2, 3)
    other.remove(3, 5)
    one.remove(2)

  def test_replace(self) -> None:
    """What 'replace' answers."""
    one, other = self.one, self.other
    #  void QBarSet::replace(const int index, const qreal value)
    one.replace(2, 1.5)
    other.replace(3, 0.25)

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QBarSet::color()
    self.assertAnswer(one.color(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.color(), QColor(0, 0, 0, 255))

  def test_border_color(self) -> None:
    """What 'borderColor' answers."""
    one, other = self.one, self.other
    #  QColor QBarSet::borderColor()
    self.assertAnswer(one.borderColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.borderColor(), QColor(0, 0, 0, 255))

  def test_label_color(self) -> None:
    """What 'labelColor' answers."""
    one, other = self.one, self.other
    #  QColor QBarSet::labelColor()
    self.assertAnswer(one.labelColor(), QColor(0, 0, 0, 255))
    self.assertAnswer(other.labelColor(), QColor(0, 0, 0, 255))

  def test_select_bar(self) -> None:
    """What 'selectBar' answers."""
    one, other = self.one, self.other
    #  void QBarSet::selectBar(int index)
    one.selectBar(2)
    other.selectBar(3)

  def test_deselect_bar(self) -> None:
    """What 'deselectBar' answers."""
    one, other = self.one, self.other
    #  void QBarSet::deselectBar(int index)
    one.deselectBar(2)
    other.deselectBar(3)

  def test_select_all_bars(self) -> None:
    """What 'selectAllBars' answers."""
    one, other = self.one, self.other
    #  void QBarSet::selectAllBars()
    one.selectAllBars()
    other.selectAllBars()

  def test_deselect_all_bars(self) -> None:
    """What 'deselectAllBars' answers."""
    one, other = self.one, self.other
    #  void QBarSet::deselectAllBars()
    one.deselectAllBars()
    other.deselectAllBars()

  def test_select_bars(self) -> None:
    """What 'selectBars' answers."""
    one, other = self.one, self.other
    #  void QBarSet::selectBars(const QList<int> &indexes)
    one.selectBars(QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.selectBars(QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_deselect_bars(self) -> None:
    """What 'deselectBars' answers."""
    one, other = self.one, self.other
    #  void QBarSet::deselectBars(const QList<int> &indexes)
    one.deselectBars(QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.deselectBars(QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_toggle_selection(self) -> None:
    """What 'toggleSelection' answers."""
    one, other = self.one, self.other
    #  void QBarSet::toggleSelection(const QList<int> &indexes)
    one.toggleSelection(QList[int]([2, 3, 5, 7, 2, 3, 5, 7]))
    other.toggleSelection(QList[int]([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QBarSet::clicked(int index)
    self.assertEmits(one.clicked, (2,), (2,))
    self.assertEmits(other.clicked, (3,), (3,))

  def test_hovered(self) -> None:
    """What 'hovered' answers."""
    one, other = self.one, self.other
    #  void QBarSet::hovered(bool status, int index)
    self.assertEmits(one.hovered, (True, 2), (True, 2))
    self.assertEmits(other.hovered, (False, 3), (False, 3))

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QBarSet::pressed(int index)
    self.assertEmits(one.pressed, (2,), (2,))
    self.assertEmits(other.pressed, (3,), (3,))

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void QBarSet::released(int index)
    self.assertEmits(one.released, (2,), (2,))
    self.assertEmits(other.released, (3,), (3,))

  def test_double_clicked(self) -> None:
    """What 'doubleClicked' answers."""
    one, other = self.one, self.other
    #  void QBarSet::doubleClicked(int index)
    self.assertEmits(one.doubleClicked, (2,), (2,))
    self.assertEmits(other.doubleClicked, (3,), (3,))

  def test_pen_changed(self) -> None:
    """What 'penChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::penChanged()
    self.assertEmits(one.penChanged, (), ())
    self.assertEmits(other.penChanged, (), ())

  def test_brush_changed(self) -> None:
    """What 'brushChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::brushChanged()
    self.assertEmits(one.brushChanged, (), ())
    self.assertEmits(other.brushChanged, (), ())

  def test_label_changed(self) -> None:
    """What 'labelChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::labelChanged()
    self.assertEmits(one.labelChanged, (), ())
    self.assertEmits(other.labelChanged, (), ())

  def test_label_brush_changed(self) -> None:
    """What 'labelBrushChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::labelBrushChanged()
    self.assertEmits(one.labelBrushChanged, (), ())
    self.assertEmits(other.labelBrushChanged, (), ())

  def test_label_font_changed(self) -> None:
    """What 'labelFontChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::labelFontChanged()
    self.assertEmits(one.labelFontChanged, (), ())
    self.assertEmits(other.labelFontChanged, (), ())

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::colorChanged(QColor color)
    self.assertEmits(
        one.colorChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_border_color_changed(self) -> None:
    """What 'borderColorChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::borderColorChanged(QColor color)
    self.assertEmits(
        one.borderColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.borderColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_label_color_changed(self) -> None:
    """What 'labelColorChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::labelColorChanged(QColor color)
    self.assertEmits(
        one.labelColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.labelColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_selected_color_changed(self) -> None:
    """What 'selectedColorChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::selectedColorChanged(const QColor &color)
    self.assertEmits(
        one.selectedColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.selectedColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_values_added(self) -> None:
    """What 'valuesAdded' answers."""
    one, other = self.one, self.other
    #  void QBarSet::valuesAdded(int index, int count)
    self.assertEmits(one.valuesAdded, (2, 3), (2, 3))
    self.assertEmits(other.valuesAdded, (3, 5), (3, 5))

  def test_values_removed(self) -> None:
    """What 'valuesRemoved' answers."""
    one, other = self.one, self.other
    #  void QBarSet::valuesRemoved(int index, int count)
    self.assertEmits(one.valuesRemoved, (2, 3), (2, 3))
    self.assertEmits(other.valuesRemoved, (3, 5), (3, 5))

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::valueChanged(int index)
    self.assertEmits(one.valueChanged, (2,), (2,))
    self.assertEmits(other.valueChanged, (3,), (3,))

  def test_selected_bars_changed(self) -> None:
    """What 'selectedBarsChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::selectedBarsChanged(const QList<int> &indexes)
    self.assertEmits(
        one.selectedBarsChanged,
        (QList[int]([2, 3, 5, 7, 2, 3, 5, 7]),),
        (QList[int]([2, 3, 5, 7, 2, 3, 5, 7]),))
    self.assertEmits(
        other.selectedBarsChanged,
        (QList[int]([3, 5, 7, 2, 3, 5, 7, 2]),),
        (QList[int]([3, 5, 7, 2, 3, 5, 7, 2]),))
