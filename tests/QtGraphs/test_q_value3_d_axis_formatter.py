"""
TestQValue3DAxisFormatter asks each function of QValue3DAxisFormatter what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QLocale, QObject, QStringList
from cutienator.QtGraphs import QValue3DAxis, QValue3DAxisFormatter
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQValue3DAxisFormatter(CharonTest):
  """The functions of QValue3DAxisFormatter."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QValue3DAxisFormatter()
    self.other = QValue3DAxisFormatter()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QValue3DAxisFormatter::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QValue3DAxisFormatter.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QValue3DAxisFormatter.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QValue3DAxisFormatter.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QValue3DAxisFormatter.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QValue3DAxisFormatter::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_allow_negatives(self) -> None:
    """What 'allowNegatives' answers."""
    one, other = self.one, self.other
    #  bool QValue3DAxisFormatter::allowNegatives() const
    self.assertAnswer(one.allowNegatives(), True)
    self.assertAnswer(other.allowNegatives(), True)

  def test_allow_zero(self) -> None:
    """What 'allowZero' answers."""
    one, other = self.one, self.other
    #  bool QValue3DAxisFormatter::allowZero() const
    self.assertAnswer(one.allowZero(), True)
    self.assertAnswer(other.allowZero(), True)

  def test_create_new_instance(self) -> None:
    """What 'createNewInstance' answers."""
    one, other = self.one, self.other
    #  QValue3DAxisFormatter *QValue3DAxisFormatter::createNewInstance()
    #      const
    self.assertIs(type(one.createNewInstance()), QValue3DAxisFormatter)
    self.assertIs(type(other.createNewInstance()), QValue3DAxisFormatter)

  def test_position_at(self) -> None:
    """What 'positionAt' answers."""
    one, other = self.one, self.other
    #  float QValue3DAxisFormatter::positionAt(float value) const
    self.assertAnswer(one.positionAt(1.5), float('inf'))
    self.assertAnswer(other.positionAt(0.25), float('inf'))

  def test_value_at(self) -> None:
    """What 'valueAt' answers."""
    one, other = self.one, self.other
    #  float QValue3DAxisFormatter::valueAt(float position) const
    self.assertAnswer(one.valueAt(1.5), 0.0)
    self.assertAnswer(other.valueAt(0.25), 0.0)

  def test_axis(self) -> None:
    """What 'axis' answers."""
    one, other = self.one, self.other
    #  QValue3DAxis *QValue3DAxisFormatter::axis() const
    self.assertIsNone(one.axis())
    self.assertIsNone(other.axis())

  def test_grid_positions(self) -> None:
    """What 'gridPositions' answers."""
    one, other = self.one, self.other
    #  const QList<float> &QValue3DAxisFormatter::gridPositions() const
    self.assertAnswer(one.gridPositions(), QList['float']([]))
    self.assertAnswer(other.gridPositions(), QList['float']([]))

  def test_sub_grid_positions(self) -> None:
    """What 'subGridPositions' answers."""
    one, other = self.one, self.other
    #  const QList<float> &QValue3DAxisFormatter::subGridPositions() const
    self.assertAnswer(one.subGridPositions(), QList['float']([]))
    self.assertAnswer(other.subGridPositions(), QList['float']([]))

  def test_label_positions(self) -> None:
    """What 'labelPositions' answers."""
    one, other = self.one, self.other
    #  const QList<float> &QValue3DAxisFormatter::labelPositions() const
    self.assertAnswer(one.labelPositions(), QList['float']([]))
    self.assertAnswer(other.labelPositions(), QList['float']([]))

  def test_label_strings(self) -> None:
    """What 'labelStrings' answers."""
    one, other = self.one, self.other
    #  const QStringList &QValue3DAxisFormatter::labelStrings() const
    self.assertAnswer(one.labelStrings(), QStringList([]))
    self.assertAnswer(other.labelStrings(), QStringList([]))

  def test_set_allow_negatives(self) -> None:
    """What 'setAllowNegatives' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxisFormatter::setAllowNegatives(bool allow)
    one.setAllowNegatives(True)
    other.setAllowNegatives(False)
    self.assertAnswer(other.allowNegatives(), False)

  def test_set_allow_zero(self) -> None:
    """What 'setAllowZero' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxisFormatter::setAllowZero(bool allow)
    one.setAllowZero(True)
    other.setAllowZero(False)
    self.assertAnswer(other.allowZero(), False)

  def test_set_axis(self) -> None:
    """What 'setAxis' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxisFormatter::setAxis(QValue3DAxis *axis)
    axis = QValue3DAxis()
    one.setAxis(axis)
    axis2 = QValue3DAxis()
    other.setAxis(axis2)

  def test_set_grid_poitions(self) -> None:
    """What 'setGridPoitions' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxisFormatter::setGridPoitions(QList<float>
    #      gridPositions)
    one.setGridPoitions(
        QList['float']([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(
        one.gridPositions(),
        QList['float']([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    other.setGridPoitions(
        QList['float']([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(
        other.gridPositions(),
        QList['float']([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))

  def test_set_sub_grid_positions(self) -> None:
    """What 'setSubGridPositions' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxisFormatter::setSubGridPositions(QList<float>
    #      subGridPositions)
    one.setSubGridPositions(
        QList['float']([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(
        one.subGridPositions(),
        QList['float']([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    other.setSubGridPositions(
        QList['float']([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(
        other.subGridPositions(),
        QList['float']([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))

  def test_set_label_strings(self) -> None:
    """What 'setLabelStrings' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxisFormatter::setLabelStrings(QStringList labelStrings)
    one.setLabelStrings(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.labelStrings(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setLabelStrings(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.labelStrings(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_locale(self) -> None:
    """What 'setLocale' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxisFormatter::setLocale(const QLocale &locale)
    one.setLocale(QLocale(QLocale.Language.German, QLocale.Country.Germany))
    self.assertAnswer(one.locale(), QLocale('de_DE'))
    other.setLocale(
        QLocale(QLocale.Language.English, QLocale.Country.UnitedStates))
    self.assertAnswer(other.locale(), QLocale('en_US'))

  def test_made(self) -> None:
    """What a new QValue3DAxisFormatter answers."""
    #  QValue3DAxisFormatter::QValue3DAxisFormatter(QObject *parent)
    parent = QObject()
    made = QValue3DAxisFormatter(parent)
    parent2 = QObject()
    made = QValue3DAxisFormatter(parent2)
    made = QValue3DAxisFormatter()

  def test_string_for_value(self) -> None:
    """What 'stringForValue' answers."""
    one, other = self.one, self.other
    #  QString QValue3DAxisFormatter::stringForValue(qreal value, const
    #      QString &format)
    self.assertAnswer(one.stringForValue(1.5, 'Hello World'), 'Hello World')
    self.assertAnswer(other.stringForValue(0.25, 'abcdefgh'), 'abcdefgh')

  def test_mark_dirty(self) -> None:
    """What 'markDirty' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxisFormatter::markDirty(bool labelsChange)
    one.markDirty(True)
    other.markDirty(False)
    one.markDirty()

  def test_setlabel_positions(self) -> None:
    """What 'setlabelPositions' answers."""
    one, other = self.one, self.other
    #  void QValue3DAxisFormatter::setlabelPositions(QList<float>
    #      labelPositions)
    one.setlabelPositions(
        QList['float']([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(
        one.labelPositions(),
        QList['float']([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    other.setlabelPositions(
        QList['float']([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(
        other.labelPositions(),
        QList['float']([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))

class TestQValue3DAxisFormatterOfQt(TestQValue3DAxisFormatter):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
