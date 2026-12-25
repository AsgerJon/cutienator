"""
TestQBarSet asks each function of QBarSet what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject, QVariant
from cutienator.QtGraphs import QBarSet
from cutienator.QtGui import QColor, QGuiApplication

from tests.charon_test import CharonTest


class TestQBarSet(CharonTest):
  """The functions of QBarSet."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBarSet()
    self.other = QBarSet()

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
    self.assertAnswer(one.label(), '')
    self.assertAnswer(other.label(), '')

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  qreal QBarSet::at(qsizetype index) const
    self.assertAnswer(one.at(2), 0.0)
    self.assertAnswer(other.at(3), 0.0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  qsizetype QBarSet::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_sum(self) -> None:
    """What 'sum' answers."""
    one, other = self.one, self.other
    #  qreal QBarSet::sum() const
    self.assertAnswer(one.sum(), 0.0)
    self.assertAnswer(other.sum(), 0.0)

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QBarSet::color() const
    self.assertAnswer(one.color(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.color(), QColor(0, 0, 0, 0))

  def test_border_color(self) -> None:
    """What 'borderColor' answers."""
    one, other = self.one, self.other
    #  QColor QBarSet::borderColor() const
    self.assertAnswer(one.borderColor(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.borderColor(), QColor(0, 0, 0, 0))

  def test_label_color(self) -> None:
    """What 'labelColor' answers."""
    one, other = self.one, self.other
    #  QColor QBarSet::labelColor() const
    self.assertAnswer(one.labelColor(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.labelColor(), QColor(0, 0, 0, 0))

  def test_selected_color(self) -> None:
    """What 'selectedColor' answers."""
    one, other = self.one, self.other
    #  QColor QBarSet::selectedColor() const
    self.assertAnswer(one.selectedColor(), QColor(0, 0, 0, 0))
    self.assertAnswer(other.selectedColor(), QColor(0, 0, 0, 0))

  def test_values(self) -> None:
    """What 'values' answers."""
    one, other = self.one, self.other
    #  QVariantList QBarSet::values() const
    self.assertAnswer(one.values(), QList[QVariant]([]))
    self.assertAnswer(other.values(), QList[QVariant]([]))

  def test_border_width(self) -> None:
    """What 'borderWidth' answers."""
    one, other = self.one, self.other
    #  qreal QBarSet::borderWidth() const
    self.assertAnswer(one.borderWidth(), -1.0)
    self.assertAnswer(other.borderWidth(), -1.0)

  def test_is_bar_selected(self) -> None:
    """What 'isBarSelected' answers."""
    one, other = self.one, self.other
    #  bool QBarSet::isBarSelected(qsizetype index) const
    self.assertAnswer(one.isBarSelected(2), False)
    self.assertAnswer(other.isBarSelected(3), False)
    self.assertAnswer(one.isBarSelected(5), False)
    self.assertAnswer(other.isBarSelected(7), False)

  def test_selected_bars(self) -> None:
    """What 'selectedBars' answers."""
    one, other = self.one, self.other
    #  QList<qsizetype> QBarSet::selectedBars() const
    self.assertAnswer(one.selectedBars(), QList['qsizetype']([]))
    self.assertAnswer(other.selectedBars(), QList['qsizetype']([]))

  def test_set_label(self) -> None:
    """What 'setLabel' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setLabel(const QString &label)
    one.setLabel('Hello World')
    self.assertAnswer(one.label(), 'Hello World')
    other.setLabel('abcdefgh')
    self.assertAnswer(other.label(), 'abcdefgh')

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setColor(QColor color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))

  def test_set_border_color(self) -> None:
    """What 'setBorderColor' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setBorderColor(QColor color)
    one.setBorderColor(QColor(12, 34, 56))
    self.assertAnswer(one.borderColor(), QColor(12, 34, 56, 255))
    other.setBorderColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.borderColor(), QColor(200, 100, 50, 128))

  def test_set_label_color(self) -> None:
    """What 'setLabelColor' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setLabelColor(QColor color)
    one.setLabelColor(QColor(12, 34, 56))
    self.assertAnswer(one.labelColor(), QColor(12, 34, 56, 255))
    other.setLabelColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.labelColor(), QColor(200, 100, 50, 128))

  def test_set_selected_color(self) -> None:
    """What 'setSelectedColor' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setSelectedColor(QColor color)
    one.setSelectedColor(QColor(12, 34, 56))
    self.assertAnswer(one.selectedColor(), QColor(12, 34, 56, 255))
    other.setSelectedColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.selectedColor(), QColor(200, 100, 50, 128))

  def test_set_values(self) -> None:
    """What 'setValues' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setValues(const QVariantList &values)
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
    self.assertAnswer(one.count(), 8)
    self.assertAnswer(one.sum(), 56.0)
    self.assertAnswer(
        one.values(),
        QList[QVariant](
            [
                QVariant(5.0),
                QVariant(12.0),
                QVariant(2.5),
                QVariant(5.0),
                QVariant(12.0),
                QVariant(2.5),
                QVariant(5.0),
                QVariant(12.0)]))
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
    self.assertAnswer(other.count(), 8)
    self.assertAnswer(other.sum(), 53.5)
    self.assertAnswer(
        other.values(),
        QList[QVariant](
            [
                QVariant(12.0),
                QVariant(2.5),
                QVariant(5.0),
                QVariant(12.0),
                QVariant(2.5),
                QVariant(5.0),
                QVariant(12.0),
                QVariant(2.5)]))

  def test_set_border_width(self) -> None:
    """What 'setBorderWidth' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setBorderWidth(qreal borderWidth)
    one.setBorderWidth(1.5)
    self.assertAnswer(one.borderWidth(), 1.5)
    other.setBorderWidth(0.25)
    self.assertAnswer(other.borderWidth(), 0.25)

  def test_set_bar_selected(self) -> None:
    """What 'setBarSelected' answers."""
    one, other = self.one, self.other
    #  void QBarSet::setBarSelected(qsizetype index, bool selected)
    one.setBarSelected(2, True)
    other.setBarSelected(3, False)

  def test_lshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QBarSet &QBarSet::operator<<(qreal value)
    one << 1.5
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.sum(), 1.5)
    self.assertAnswer(one.values(), QList[QVariant]([QVariant(1.5)]))
    other << 0.25
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.sum(), 0.25)
    self.assertAnswer(other.values(), QList[QVariant]([QVariant(0.25)]))

  def test_made(self) -> None:
    """What a new QBarSet answers."""
    #  QBarSet::QBarSet(QObject *parent)
    parent = QObject()
    made = QBarSet(parent)
    parent2 = QObject()
    made = QBarSet(parent2)
    made = QBarSet()
    #  QBarSet::QBarSet(const QString &label, QObject *parent)
    parent3 = QObject()
    made = QBarSet('Hello World', parent3)
    self.assertAnswer(made.label(), 'Hello World')
    parent4 = QObject()
    made = QBarSet('abcdefgh', parent4)
    self.assertAnswer(made.label(), 'abcdefgh')
    made = QBarSet('Hello World')
    self.assertAnswer(made.label(), 'Hello World')

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QBarSet::append(qreal value)
    one.append(1.5)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.sum(), 1.5)
    self.assertAnswer(one.values(), QList[QVariant]([QVariant(1.5)]))
    other.append(0.25)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.sum(), 0.25)
    self.assertAnswer(other.values(), QList[QVariant]([QVariant(0.25)]))
    #  void QBarSet::append(const QList<qreal> &values)
    one.append(QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(one.count(), 9)
    self.assertAnswer(one.sum(), 6.0)
    self.assertAnswer(
        one.values(),
        QList[QVariant](
            [
                QVariant(1.5),
                QVariant(1.5),
                QVariant(0.25),
                QVariant(3.0),
                QVariant(-2.5),
                QVariant(1.5),
                QVariant(0.25),
                QVariant(3.0),
                QVariant(-2.5)]))
    other.append(QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(other.count(), 9)
    self.assertAnswer(other.sum(), 4.75)
    self.assertAnswer(
        other.values(),
        QList[QVariant](
            [
                QVariant(0.25),
                QVariant(0.25),
                QVariant(3.0),
                QVariant(-2.5),
                QVariant(1.5),
                QVariant(0.25),
                QVariant(3.0),
                QVariant(-2.5),
                QVariant(1.5)]))

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  void QBarSet::remove(qsizetype index, qsizetype count)
    one.remove(2, 3)
    other.remove(3, 5)
    one.remove(2)

  def test_replace(self) -> None:
    """What 'replace' answers."""
    one, other = self.one, self.other
    #  void QBarSet::replace(qsizetype index, qreal value)
    one.replace(2, 1.5)
    other.replace(3, 0.25)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QBarSet::clear()
    one.clear()
    other.clear()

  def test_select_bar(self) -> None:
    """What 'selectBar' answers."""
    one, other = self.one, self.other
    #  void QBarSet::selectBar(qsizetype index)
    one.selectBar(2)
    other.selectBar(3)

  def test_deselect_bar(self) -> None:
    """What 'deselectBar' answers."""
    one, other = self.one, self.other
    #  void QBarSet::deselectBar(qsizetype index)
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
    #  void QBarSet::selectBars(const QList<qsizetype> &indexes)
    one.selectBars(QList['qsizetype']([2, 3, 5, 7, 2, 3, 5, 7]))
    other.selectBars(QList['qsizetype']([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_deselect_bars(self) -> None:
    """What 'deselectBars' answers."""
    one, other = self.one, self.other
    #  void QBarSet::deselectBars(const QList<qsizetype> &indexes)
    one.deselectBars(QList['qsizetype']([2, 3, 5, 7, 2, 3, 5, 7]))
    other.deselectBars(QList['qsizetype']([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_toggle_selection(self) -> None:
    """What 'toggleSelection' answers."""
    one, other = self.one, self.other
    #  void QBarSet::toggleSelection(const QList<qsizetype> &indexes)
    one.toggleSelection(QList['qsizetype']([2, 3, 5, 7, 2, 3, 5, 7]))
    other.toggleSelection(QList['qsizetype']([3, 5, 7, 2, 3, 5, 7, 2]))

  def test_update(self) -> None:
    """What 'update' answers."""
    one, other = self.one, self.other
    #  void QBarSet::update()
    self.assertEmits(one.update, (), ())
    self.assertEmits(other.update, (), ())

  def test_label_changed(self) -> None:
    """What 'labelChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::labelChanged()
    self.assertEmits(one.labelChanged, (), ())
    self.assertEmits(other.labelChanged, (), ())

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

  def test_values_changed(self) -> None:
    """What 'valuesChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::valuesChanged()
    self.assertEmits(one.valuesChanged, (), ())
    self.assertEmits(other.valuesChanged, (), ())

  def test_selected_color_changed(self) -> None:
    """What 'selectedColorChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::selectedColorChanged(QColor color)
    self.assertEmits(
        one.selectedColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.selectedColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_count_changed(self) -> None:
    """What 'countChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::countChanged()
    self.assertEmits(one.countChanged, (), ())
    self.assertEmits(other.countChanged, (), ())

  def test_border_width_changed(self) -> None:
    """What 'borderWidthChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::borderWidthChanged(qreal width)
    self.assertEmits(one.borderWidthChanged, (1.5,), (1.5,))
    self.assertEmits(other.borderWidthChanged, (0.25,), (0.25,))

  def test_values_added(self) -> None:
    """What 'valuesAdded' answers."""
    one, other = self.one, self.other
    #  void QBarSet::valuesAdded(qsizetype index, qsizetype count)
    self.assertEmits(one.valuesAdded, (2, 3), (2, 3))
    self.assertEmits(other.valuesAdded, (3, 5), (3, 5))

  def test_values_removed(self) -> None:
    """What 'valuesRemoved' answers."""
    one, other = self.one, self.other
    #  void QBarSet::valuesRemoved(qsizetype index, qsizetype count)
    self.assertEmits(one.valuesRemoved, (2, 3), (2, 3))
    self.assertEmits(other.valuesRemoved, (3, 5), (3, 5))

  def test_value_changed(self) -> None:
    """What 'valueChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::valueChanged(qsizetype index)
    self.assertEmits(one.valueChanged, (2,), (2,))
    self.assertEmits(other.valueChanged, (3,), (3,))

  def test_updated_bars(self) -> None:
    """What 'updatedBars' answers."""
    one, other = self.one, self.other
    #  void QBarSet::updatedBars()
    self.assertEmits(one.updatedBars, (), ())
    self.assertEmits(other.updatedBars, (), ())

  def test_value_added(self) -> None:
    """What 'valueAdded' answers."""
    one, other = self.one, self.other
    #  void QBarSet::valueAdded(qsizetype index, qsizetype count)
    self.assertEmits(one.valueAdded, (2, 3), (2, 3))
    self.assertEmits(other.valueAdded, (3, 5), (3, 5))

  def test_value_removed(self) -> None:
    """What 'valueRemoved' answers."""
    one, other = self.one, self.other
    #  void QBarSet::valueRemoved(qsizetype index, qsizetype count)
    self.assertEmits(one.valueRemoved, (2, 3), (2, 3))
    self.assertEmits(other.valueRemoved, (3, 5), (3, 5))

  def test_selected_bars_changed(self) -> None:
    """What 'selectedBarsChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSet::selectedBarsChanged(const QList<qsizetype> &indexes)
    self.assertEmits(
        one.selectedBarsChanged,
        (QList['qsizetype']([2, 3, 5, 7, 2, 3, 5, 7]),),
        (QList['qsizetype']([2, 3, 5, 7, 2, 3, 5, 7]),))
    self.assertEmits(
        other.selectedBarsChanged,
        (QList['qsizetype']([3, 5, 7, 2, 3, 5, 7, 2]),),
        (QList['qsizetype']([3, 5, 7, 2, 3, 5, 7, 2]),))
