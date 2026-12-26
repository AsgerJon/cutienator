"""
TestQBarCategoryAxis asks each function of QBarCategoryAxis what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList
from cutienator.QtGraphs import QAbstractAxis, QBarCategoryAxis
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQBarCategoryAxis(CharonTest):
  """The functions of QBarCategoryAxis."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBarCategoryAxis()
    self.other = QBarCategoryAxis()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QBarCategoryAxis::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QBarCategoryAxis.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QBarCategoryAxis.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBarCategoryAxis.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QBarCategoryAxis.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QBarCategoryAxis::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  AxisType QBarCategoryAxis::type() const
    self.assertAnswer(one.type(), QAbstractAxis.AxisType.BarCategory)
    self.assertAnswer(other.type(), QAbstractAxis.AxisType.BarCategory)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  qsizetype QBarCategoryAxis::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_label_position(self) -> None:
    """What 'labelPosition' answers."""
    one, other = self.one, self.other
    #  LabelPosition QBarCategoryAxis::labelPosition() const
    self.assertAnswer(
        one.labelPosition(), QBarCategoryAxis.LabelPosition.Center)
    self.assertAnswer(
        other.labelPosition(), QBarCategoryAxis.LabelPosition.Center)

  def test_min(self) -> None:
    """What 'min' answers."""
    one, other = self.one, self.other
    #  QString QBarCategoryAxis::min() const
    self.assertAnswer(one.min(), '')
    self.assertAnswer(other.min(), '')

  def test_max(self) -> None:
    """What 'max' answers."""
    one, other = self.one, self.other
    #  QString QBarCategoryAxis::max() const
    self.assertAnswer(one.max(), '')
    self.assertAnswer(other.max(), '')

  def test_set_categories(self) -> None:
    """What 'setCategories' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::setCategories(const QStringList &categories)
    one.setCategories(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(one.count(), 8)
    self.assertAnswer(one.min(), 'a')
    self.assertAnswer(one.max(), 'op')
    other.setCategories(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(other.count(), 8)
    self.assertAnswer(other.min(), 'x')
    self.assertAnswer(other.max(), 'e')

  def test_set_label_position(self) -> None:
    """What 'setLabelPosition' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::setLabelPosition(LabelPosition position)
    one.setLabelPosition(QBarCategoryAxis.LabelPosition.OnValue)
    self.assertAnswer(
        one.labelPosition(), QBarCategoryAxis.LabelPosition.OnValue)
    other.setLabelPosition(QBarCategoryAxis.LabelPosition.OnValue)
    self.assertAnswer(
        other.labelPosition(), QBarCategoryAxis.LabelPosition.OnValue)

  def test_set_min(self) -> None:
    """What 'setMin' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::setMin(const QString &minCategory)
    one.setMin('Hello World')
    other.setMin('abcdefgh')

  def test_set_max(self) -> None:
    """What 'setMax' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::setMax(const QString &maxCategory)
    one.setMax('Hello World')
    other.setMax('abcdefgh')

  def test_set_range(self) -> None:
    """What 'setRange' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::setRange(const QString &minCategory, const
    #      QString &maxCategory)
    one.setRange('Hello World', 'abcdefgh')
    other.setRange('abcdefgh', 'x=1; y=2')

  def test_made(self) -> None:
    """What a new QBarCategoryAxis answers."""
    #  QBarCategoryAxis::QBarCategoryAxis(QObject *parent)
    parent = QObject()
    made = QBarCategoryAxis(parent)
    parent2 = QObject()
    made = QBarCategoryAxis(parent2)
    made = QBarCategoryAxis()

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::append(const QStringList &categories)
    one.append(QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(one.count(), 8)
    self.assertAnswer(one.min(), 'a')
    self.assertAnswer(one.max(), 'op')
    other.append(QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(other.count(), 8)
    self.assertAnswer(other.min(), 'x')
    self.assertAnswer(other.max(), 'e')
    #  void QBarCategoryAxis::append(const QString &category)
    one.append('Hello World')
    self.assertAnswer(one.count(), 9)
    self.assertAnswer(one.max(), 'Hello World')
    other.append('abcdefgh')
    self.assertAnswer(other.count(), 9)
    self.assertAnswer(other.max(), 'abcdefgh')

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::remove(qsizetype index)
    one.remove(2)
    other.remove(3)

  def test_replace(self) -> None:
    """What 'replace' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::replace(const QString &oldCategory, const
    #      QString &newCategory)
    one.replace('Hello World', 'abcdefgh')
    other.replace('abcdefgh', 'x=1; y=2')

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::clear()
    one.clear()
    other.clear()

  def test_categories(self) -> None:
    """What 'categories' answers."""
    one, other = self.one, self.other
    #  QStringList QBarCategoryAxis::categories()
    self.assertAnswer(one.categories(), QStringList([]))
    self.assertAnswer(other.categories(), QStringList([]))

  def test_categories_changed(self) -> None:
    """What 'categoriesChanged' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::categoriesChanged()
    self.assertEmits(one.categoriesChanged, (), ())
    self.assertEmits(other.categoriesChanged, (), ())

  def test_min_changed(self) -> None:
    """What 'minChanged' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::minChanged(const QString &min)
    self.assertEmits(one.minChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.minChanged, ('abcdefgh',), ('abcdefgh',))

  def test_max_changed(self) -> None:
    """What 'maxChanged' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::maxChanged(const QString &max)
    self.assertEmits(one.maxChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.maxChanged, ('abcdefgh',), ('abcdefgh',))

  def test_category_range_changed(self) -> None:
    """What 'categoryRangeChanged' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::categoryRangeChanged(const QString &min, const
    #      QString &max)
    self.assertEmits(
        one.categoryRangeChanged,
        ('Hello World', 'abcdefgh'),
        ('Hello World', 'abcdefgh'))
    self.assertEmits(
        other.categoryRangeChanged,
        ('abcdefgh', 'x=1; y=2'),
        ('abcdefgh', 'x=1; y=2'))

  def test_count_changed(self) -> None:
    """What 'countChanged' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::countChanged()
    self.assertEmits(one.countChanged, (), ())
    self.assertEmits(other.countChanged, (), ())

  def test_label_position_changed(self) -> None:
    """What 'labelPositionChanged' answers."""
    one, other = self.one, self.other
    #  void QBarCategoryAxis::labelPositionChanged(LabelPosition position)
    self.assertEmits(
        one.labelPositionChanged,
        (QBarCategoryAxis.LabelPosition.OnValue,),
        (QBarCategoryAxis.LabelPosition.OnValue,))
    self.assertEmits(
        other.labelPositionChanged,
        (QBarCategoryAxis.LabelPosition.OnValue,),
        (QBarCategoryAxis.LabelPosition.OnValue,))

class TestQBarCategoryAxisOfQt(TestQBarCategoryAxis):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
