"""
TestQItemModelBarDataProxy asks each function of QItemModelBarDataProxy what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QRegularExpression, QStringList
from cutienator.QtCore import QStringListModel
from cutienator.QtGraphs import QItemModelBarDataProxy
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQItemModelBarDataProxy(CharonTest):
  """The functions of QItemModelBarDataProxy."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QItemModelBarDataProxy()
    self.other = QItemModelBarDataProxy()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QItemModelBarDataProxy::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QItemModelBarDataProxy.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QItemModelBarDataProxy.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QItemModelBarDataProxy.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QItemModelBarDataProxy.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QItemModelBarDataProxy::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_item_model(self) -> None:
    """What 'itemModel' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QItemModelBarDataProxy::itemModel() const
    self.assertIsNone(one.itemModel())
    self.assertIsNone(other.itemModel())

  def test_row_role(self) -> None:
    """What 'rowRole' answers."""
    one, other = self.one, self.other
    #  QString QItemModelBarDataProxy::rowRole() const
    self.assertAnswer(one.rowRole(), '')
    self.assertAnswer(other.rowRole(), '')

  def test_column_role(self) -> None:
    """What 'columnRole' answers."""
    one, other = self.one, self.other
    #  QString QItemModelBarDataProxy::columnRole() const
    self.assertAnswer(one.columnRole(), '')
    self.assertAnswer(other.columnRole(), '')

  def test_value_role(self) -> None:
    """What 'valueRole' answers."""
    one, other = self.one, self.other
    #  QString QItemModelBarDataProxy::valueRole() const
    self.assertAnswer(one.valueRole(), '')
    self.assertAnswer(other.valueRole(), '')

  def test_rotation_role(self) -> None:
    """What 'rotationRole' answers."""
    one, other = self.one, self.other
    #  QString QItemModelBarDataProxy::rotationRole() const
    self.assertAnswer(one.rotationRole(), '')
    self.assertAnswer(other.rotationRole(), '')

  def test_row_categories(self) -> None:
    """What 'rowCategories' answers."""
    one, other = self.one, self.other
    #  QStringList QItemModelBarDataProxy::rowCategories() const
    self.assertAnswer(one.rowCategories(), QStringList([]))
    self.assertAnswer(other.rowCategories(), QStringList([]))

  def test_column_categories(self) -> None:
    """What 'columnCategories' answers."""
    one, other = self.one, self.other
    #  QStringList QItemModelBarDataProxy::columnCategories() const
    self.assertAnswer(one.columnCategories(), QStringList([]))
    self.assertAnswer(other.columnCategories(), QStringList([]))

  def test_use_model_categories(self) -> None:
    """What 'useModelCategories' answers."""
    one, other = self.one, self.other
    #  bool QItemModelBarDataProxy::useModelCategories() const
    self.assertAnswer(one.useModelCategories(), False)
    self.assertAnswer(other.useModelCategories(), False)

  def test_auto_row_categories(self) -> None:
    """What 'autoRowCategories' answers."""
    one, other = self.one, self.other
    #  bool QItemModelBarDataProxy::autoRowCategories() const
    self.assertAnswer(one.autoRowCategories(), True)
    self.assertAnswer(other.autoRowCategories(), True)

  def test_auto_column_categories(self) -> None:
    """What 'autoColumnCategories' answers."""
    one, other = self.one, self.other
    #  bool QItemModelBarDataProxy::autoColumnCategories() const
    self.assertAnswer(one.autoColumnCategories(), True)
    self.assertAnswer(other.autoColumnCategories(), True)

  def test_row_role_pattern(self) -> None:
    """What 'rowRolePattern' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QItemModelBarDataProxy::rowRolePattern() const
    self.assertAnswer(
        one.rowRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.rowRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_column_role_pattern(self) -> None:
    """What 'columnRolePattern' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QItemModelBarDataProxy::columnRolePattern() const
    self.assertAnswer(
        one.columnRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.columnRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_value_role_pattern(self) -> None:
    """What 'valueRolePattern' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QItemModelBarDataProxy::valueRolePattern() const
    self.assertAnswer(
        one.valueRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.valueRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_rotation_role_pattern(self) -> None:
    """What 'rotationRolePattern' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QItemModelBarDataProxy::rotationRolePattern() const
    self.assertAnswer(
        one.rotationRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.rotationRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_row_role_replace(self) -> None:
    """What 'rowRoleReplace' answers."""
    one, other = self.one, self.other
    #  QString QItemModelBarDataProxy::rowRoleReplace() const
    self.assertAnswer(one.rowRoleReplace(), '')
    self.assertAnswer(other.rowRoleReplace(), '')

  def test_column_role_replace(self) -> None:
    """What 'columnRoleReplace' answers."""
    one, other = self.one, self.other
    #  QString QItemModelBarDataProxy::columnRoleReplace() const
    self.assertAnswer(one.columnRoleReplace(), '')
    self.assertAnswer(other.columnRoleReplace(), '')

  def test_value_role_replace(self) -> None:
    """What 'valueRoleReplace' answers."""
    one, other = self.one, self.other
    #  QString QItemModelBarDataProxy::valueRoleReplace() const
    self.assertAnswer(one.valueRoleReplace(), '')
    self.assertAnswer(other.valueRoleReplace(), '')

  def test_rotation_role_replace(self) -> None:
    """What 'rotationRoleReplace' answers."""
    one, other = self.one, self.other
    #  QString QItemModelBarDataProxy::rotationRoleReplace() const
    self.assertAnswer(one.rotationRoleReplace(), '')
    self.assertAnswer(other.rotationRoleReplace(), '')

  def test_multi_match_behavior(self) -> None:
    """What 'multiMatchBehavior' answers."""
    one, other = self.one, self.other
    #  QItemModelBarDataProxy::MultiMatchBehavior
    #      QItemModelBarDataProxy::multiMatchBehavior() const
    self.assertAnswer(
        one.multiMatchBehavior(),
        QItemModelBarDataProxy.MultiMatchBehavior.Last)
    self.assertAnswer(
        other.multiMatchBehavior(),
        QItemModelBarDataProxy.MultiMatchBehavior.Last)

  def test_set_item_model(self) -> None:
    """What 'setItemModel' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setItemModel(QAbstractItemModel
    #      *itemModel)
    itemModel = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setItemModel(itemModel)
    itemModel2 = QStringListModel(QStringList(['x', 'gh']))
    other.setItemModel(itemModel2)

  def test_set_row_role(self) -> None:
    """What 'setRowRole' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setRowRole(const QString &role)
    one.setRowRole('Hello World')
    self.assertAnswer(one.rowRole(), 'Hello World')
    other.setRowRole('abcdefgh')
    self.assertAnswer(other.rowRole(), 'abcdefgh')

  def test_set_column_role(self) -> None:
    """What 'setColumnRole' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setColumnRole(const QString &role)
    one.setColumnRole('Hello World')
    self.assertAnswer(one.columnRole(), 'Hello World')
    other.setColumnRole('abcdefgh')
    self.assertAnswer(other.columnRole(), 'abcdefgh')

  def test_set_value_role(self) -> None:
    """What 'setValueRole' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setValueRole(const QString &role)
    one.setValueRole('Hello World')
    self.assertAnswer(one.valueRole(), 'Hello World')
    other.setValueRole('abcdefgh')
    self.assertAnswer(other.valueRole(), 'abcdefgh')

  def test_set_rotation_role(self) -> None:
    """What 'setRotationRole' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setRotationRole(const QString &role)
    one.setRotationRole('Hello World')
    self.assertAnswer(one.rotationRole(), 'Hello World')
    other.setRotationRole('abcdefgh')
    self.assertAnswer(other.rotationRole(), 'abcdefgh')

  def test_set_row_categories(self) -> None:
    """What 'setRowCategories' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setRowCategories(const QStringList
    #      &categories)
    one.setRowCategories(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.rowCategories(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setRowCategories(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.rowCategories(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_column_categories(self) -> None:
    """What 'setColumnCategories' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setColumnCategories(const QStringList
    #      &categories)
    one.setColumnCategories(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.columnCategories(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setColumnCategories(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.columnCategories(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_use_model_categories(self) -> None:
    """What 'setUseModelCategories' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setUseModelCategories(bool enable)
    one.setUseModelCategories(True)
    self.assertAnswer(one.useModelCategories(), True)
    other.setUseModelCategories(False)

  def test_set_auto_row_categories(self) -> None:
    """What 'setAutoRowCategories' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setAutoRowCategories(bool enable)
    one.setAutoRowCategories(True)
    other.setAutoRowCategories(False)
    self.assertAnswer(other.autoRowCategories(), False)

  def test_set_auto_column_categories(self) -> None:
    """What 'setAutoColumnCategories' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setAutoColumnCategories(bool enable)
    one.setAutoColumnCategories(True)
    other.setAutoColumnCategories(False)
    self.assertAnswer(other.autoColumnCategories(), False)

  def test_set_row_role_pattern(self) -> None:
    """What 'setRowRolePattern' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setRowRolePattern(const
    #      QRegularExpression &pattern)
    one.setRowRolePattern(QRegularExpression('l+(o)'))
    self.assertAnswer(
        one.rowRolePattern(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    other.setRowRolePattern(QRegularExpression('[a-e]+'))
    self.assertAnswer(
        other.rowRolePattern(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))

  def test_set_column_role_pattern(self) -> None:
    """What 'setColumnRolePattern' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setColumnRolePattern(const
    #      QRegularExpression &pattern)
    one.setColumnRolePattern(QRegularExpression('l+(o)'))
    self.assertAnswer(
        one.columnRolePattern(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    other.setColumnRolePattern(QRegularExpression('[a-e]+'))
    self.assertAnswer(
        other.columnRolePattern(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))

  def test_set_value_role_pattern(self) -> None:
    """What 'setValueRolePattern' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setValueRolePattern(const
    #      QRegularExpression &pattern)
    one.setValueRolePattern(QRegularExpression('l+(o)'))
    self.assertAnswer(
        one.valueRolePattern(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    other.setValueRolePattern(QRegularExpression('[a-e]+'))
    self.assertAnswer(
        other.valueRolePattern(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))

  def test_set_rotation_role_pattern(self) -> None:
    """What 'setRotationRolePattern' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setRotationRolePattern(const
    #      QRegularExpression &pattern)
    one.setRotationRolePattern(QRegularExpression('l+(o)'))
    self.assertAnswer(
        one.rotationRolePattern(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    other.setRotationRolePattern(QRegularExpression('[a-e]+'))
    self.assertAnswer(
        other.rotationRolePattern(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))

  def test_set_row_role_replace(self) -> None:
    """What 'setRowRoleReplace' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setRowRoleReplace(const QString &replace)
    one.setRowRoleReplace('Hello World')
    self.assertAnswer(one.rowRoleReplace(), 'Hello World')
    other.setRowRoleReplace('abcdefgh')
    self.assertAnswer(other.rowRoleReplace(), 'abcdefgh')

  def test_set_column_role_replace(self) -> None:
    """What 'setColumnRoleReplace' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setColumnRoleReplace(const QString
    #      &replace)
    one.setColumnRoleReplace('Hello World')
    self.assertAnswer(one.columnRoleReplace(), 'Hello World')
    other.setColumnRoleReplace('abcdefgh')
    self.assertAnswer(other.columnRoleReplace(), 'abcdefgh')

  def test_set_value_role_replace(self) -> None:
    """What 'setValueRoleReplace' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setValueRoleReplace(const QString
    #      &replace)
    one.setValueRoleReplace('Hello World')
    self.assertAnswer(one.valueRoleReplace(), 'Hello World')
    other.setValueRoleReplace('abcdefgh')
    self.assertAnswer(other.valueRoleReplace(), 'abcdefgh')

  def test_set_rotation_role_replace(self) -> None:
    """What 'setRotationRoleReplace' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setRotationRoleReplace(const QString
    #      &replace)
    one.setRotationRoleReplace('Hello World')
    self.assertAnswer(one.rotationRoleReplace(), 'Hello World')
    other.setRotationRoleReplace('abcdefgh')
    self.assertAnswer(other.rotationRoleReplace(), 'abcdefgh')

  def test_set_multi_match_behavior(self) -> None:
    """What 'setMultiMatchBehavior' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::setMultiMatchBehavior(
    #      QItemModelBarDataProxy::MultiMatchBehavior behavior)
    one.setMultiMatchBehavior(QItemModelBarDataProxy.MultiMatchBehavior.Last)
    other.setMultiMatchBehavior(
        QItemModelBarDataProxy.MultiMatchBehavior.Cumulative)
    self.assertAnswer(
        other.multiMatchBehavior(),
        QItemModelBarDataProxy.MultiMatchBehavior.Cumulative)

  def test_made(self) -> None:
    """What a new QItemModelBarDataProxy answers."""
    #  QItemModelBarDataProxy::QItemModelBarDataProxy(QAbstractItemModel
    #      *itemModel, QObject *parent)
    itemModel13 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent = QObject()
    made = QItemModelBarDataProxy(itemModel13, parent)
    itemModel14 = QStringListModel(QStringList(['x', 'gh']))
    parent2 = QObject()
    made = QItemModelBarDataProxy(itemModel14, parent2)
    itemModel15 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelBarDataProxy(itemModel15)
    #  QItemModelBarDataProxy::QItemModelBarDataProxy(QObject *parent)
    parent3 = QObject()
    made = QItemModelBarDataProxy(parent3)
    parent4 = QObject()
    made = QItemModelBarDataProxy(parent4)
    made = QItemModelBarDataProxy()
    #  QItemModelBarDataProxy::QItemModelBarDataProxy(QAbstractItemModel
    #      *itemModel, const QString &valueRole, QObject *parent)
    itemModel16 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent5 = QObject()
    made = QItemModelBarDataProxy(itemModel16, 'Hello World', parent5)
    self.assertAnswer(made.valueRole(), 'Hello World')
    self.assertAnswer(made.useModelCategories(), True)
    itemModel17 = QStringListModel(QStringList(['x', 'gh']))
    parent6 = QObject()
    made = QItemModelBarDataProxy(itemModel17, 'abcdefgh', parent6)
    self.assertAnswer(made.valueRole(), 'abcdefgh')
    self.assertAnswer(made.useModelCategories(), True)
    itemModel18 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelBarDataProxy(itemModel18, 'Hello World')
    self.assertAnswer(made.valueRole(), 'Hello World')
    self.assertAnswer(made.useModelCategories(), True)
    #  QItemModelBarDataProxy::QItemModelBarDataProxy(QAbstractItemModel
    #      *itemModel, const QString &rowRole, const QString &columnRole,
    #      const QString &valueRole, QObject *parent)
    itemModel19 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent7 = QObject()
    made = QItemModelBarDataProxy(
        itemModel19, 'Hello World', 'abcdefgh', 'x=1; y=2', parent7)
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.valueRole(), 'x=1; y=2')
    itemModel20 = QStringListModel(QStringList(['x', 'gh']))
    parent8 = QObject()
    made = QItemModelBarDataProxy(
        itemModel20, 'abcdefgh', 'x=1; y=2', 'Hello World', parent8)
    self.assertAnswer(made.rowRole(), 'abcdefgh')
    self.assertAnswer(made.columnRole(), 'x=1; y=2')
    self.assertAnswer(made.valueRole(), 'Hello World')
    itemModel21 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelBarDataProxy(
        itemModel21, 'Hello World', 'abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.valueRole(), 'x=1; y=2')
    #  QItemModelBarDataProxy::QItemModelBarDataProxy(QAbstractItemModel
    #      *itemModel, const QString &rowRole, const QString &columnRole,
    #      const QString &valueRole, const QString &rotationRole, QObject
    #      *parent)
    itemModel22 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent9 = QObject()
    made = QItemModelBarDataProxy(
        itemModel22,
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        parent9)
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.valueRole(), 'x=1; y=2')
    self.assertAnswer(made.rotationRole(), 'Hello World')
    itemModel23 = QStringListModel(QStringList(['x', 'gh']))
    parent10 = QObject()
    made = QItemModelBarDataProxy(
        itemModel23,
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        'abcdefgh',
        parent10)
    self.assertAnswer(made.rowRole(), 'abcdefgh')
    self.assertAnswer(made.columnRole(), 'x=1; y=2')
    self.assertAnswer(made.valueRole(), 'Hello World')
    self.assertAnswer(made.rotationRole(), 'abcdefgh')
    itemModel24 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelBarDataProxy(
        itemModel24, 'Hello World', 'abcdefgh', 'x=1; y=2', 'Hello World')
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.valueRole(), 'x=1; y=2')
    self.assertAnswer(made.rotationRole(), 'Hello World')
    #  QItemModelBarDataProxy::QItemModelBarDataProxy(QAbstractItemModel
    #      *itemModel, const QString &rowRole, const QString &columnRole,
    #      const QString &valueRole, const QStringList &rowCategories, const
    #      QStringList &columnCategories, QObject *parent)
    itemModel25 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent11 = QObject()
    made = QItemModelBarDataProxy(
        itemModel25,
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        parent11)
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.valueRole(), 'x=1; y=2')
    self.assertAnswer(
        made.rowCategories(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        made.columnCategories(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(made.autoRowCategories(), False)
    self.assertAnswer(made.autoColumnCategories(), False)
    itemModel26 = QStringListModel(QStringList(['x', 'gh']))
    parent12 = QObject()
    made = QItemModelBarDataProxy(
        itemModel26,
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w']),
        parent12)
    self.assertAnswer(made.rowRole(), 'abcdefgh')
    self.assertAnswer(made.columnRole(), 'x=1; y=2')
    self.assertAnswer(made.valueRole(), 'Hello World')
    self.assertAnswer(
        made.rowCategories(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        made.columnCategories(),
        QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w']))
    self.assertAnswer(made.autoRowCategories(), False)
    self.assertAnswer(made.autoColumnCategories(), False)
    itemModel27 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelBarDataProxy(
        itemModel27,
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.valueRole(), 'x=1; y=2')
    self.assertAnswer(
        made.rowCategories(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        made.columnCategories(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(made.autoRowCategories(), False)
    self.assertAnswer(made.autoColumnCategories(), False)
    #  QItemModelBarDataProxy::QItemModelBarDataProxy(QAbstractItemModel
    #      *itemModel, const QString &rowRole, const QString &columnRole,
    #      const QString &valueRole, const QString &rotationRole, const
    #      QStringList &rowCategories, const QStringList &columnCategories,
    #      QObject *parent)
    itemModel28 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent13 = QObject()
    made = QItemModelBarDataProxy(
        itemModel28,
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        parent13)
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.valueRole(), 'x=1; y=2')
    self.assertAnswer(made.rotationRole(), 'Hello World')
    self.assertAnswer(
        made.rowCategories(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        made.columnCategories(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(made.autoRowCategories(), False)
    self.assertAnswer(made.autoColumnCategories(), False)
    itemModel29 = QStringListModel(QStringList(['x', 'gh']))
    parent14 = QObject()
    made = QItemModelBarDataProxy(
        itemModel29,
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        'abcdefgh',
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w']),
        parent14)
    self.assertAnswer(made.rowRole(), 'abcdefgh')
    self.assertAnswer(made.columnRole(), 'x=1; y=2')
    self.assertAnswer(made.valueRole(), 'Hello World')
    self.assertAnswer(made.rotationRole(), 'abcdefgh')
    self.assertAnswer(
        made.rowCategories(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        made.columnCategories(),
        QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w']))
    self.assertAnswer(made.autoRowCategories(), False)
    self.assertAnswer(made.autoColumnCategories(), False)
    itemModel30 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelBarDataProxy(
        itemModel30,
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.valueRole(), 'x=1; y=2')
    self.assertAnswer(made.rotationRole(), 'Hello World')
    self.assertAnswer(
        made.rowCategories(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        made.columnCategories(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(made.autoRowCategories(), False)
    self.assertAnswer(made.autoColumnCategories(), False)

  def test_remap(self) -> None:
    """What 'remap' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::remap(const QString &rowRole, const
    #      QString &columnRole, const QString &valueRole, const QString
    #      &rotationRole, const QStringList &rowCategories, const QStringList
    #      &columnCategories)
    one.remap(
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(one.rowRole(), 'Hello World')
    self.assertAnswer(one.columnRole(), 'abcdefgh')
    self.assertAnswer(one.valueRole(), 'x=1; y=2')
    self.assertAnswer(one.rotationRole(), 'Hello World')
    self.assertAnswer(
        one.rowCategories(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.columnCategories(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    other.remap(
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        'abcdefgh',
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w']))
    self.assertAnswer(other.rowRole(), 'abcdefgh')
    self.assertAnswer(other.columnRole(), 'x=1; y=2')
    self.assertAnswer(other.valueRole(), 'Hello World')
    self.assertAnswer(other.rotationRole(), 'abcdefgh')
    self.assertAnswer(
        other.rowCategories(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.columnCategories(),
        QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w']))

  def test_row_category_index(self) -> None:
    """What 'rowCategoryIndex' answers."""
    one, other = self.one, self.other
    #  qsizetype QItemModelBarDataProxy::rowCategoryIndex(const QString
    #      &category)
    self.assertAnswer(one.rowCategoryIndex('Hello World'), -1)
    self.assertAnswer(other.rowCategoryIndex('abcdefgh'), -1)

  def test_column_category_index(self) -> None:
    """What 'columnCategoryIndex' answers."""
    one, other = self.one, self.other
    #  qsizetype QItemModelBarDataProxy::columnCategoryIndex(const QString
    #      &category)
    self.assertAnswer(one.columnCategoryIndex('Hello World'), -1)
    self.assertAnswer(other.columnCategoryIndex('abcdefgh'), -1)

  def test_item_model_changed(self) -> None:
    """What 'itemModelChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::itemModelChanged(const QAbstractItemModel
    #      *itemModel)
    itemModel = QStringListModel(QStringList(['a', 'bc', 'def']))
    self.assertEmits(one.itemModelChanged, (itemModel,), (itemModel,))
    itemModel2 = QStringListModel(QStringList(['x', 'gh']))
    self.assertEmits(other.itemModelChanged, (itemModel2,), (itemModel2,))

  def test_row_role_changed(self) -> None:
    """What 'rowRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::rowRoleChanged(const QString &role)
    self.assertEmits(one.rowRoleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.rowRoleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_column_role_changed(self) -> None:
    """What 'columnRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::columnRoleChanged(const QString &role)
    self.assertEmits(
        one.columnRoleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.columnRoleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_value_role_changed(self) -> None:
    """What 'valueRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::valueRoleChanged(const QString &role)
    self.assertEmits(
        one.valueRoleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.valueRoleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_rotation_role_changed(self) -> None:
    """What 'rotationRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::rotationRoleChanged(const QString &role)
    self.assertEmits(
        one.rotationRoleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.rotationRoleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_row_categories_changed(self) -> None:
    """What 'rowCategoriesChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::rowCategoriesChanged()
    self.assertEmits(one.rowCategoriesChanged, (), ())
    self.assertEmits(other.rowCategoriesChanged, (), ())

  def test_column_categories_changed(self) -> None:
    """What 'columnCategoriesChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::columnCategoriesChanged()
    self.assertEmits(one.columnCategoriesChanged, (), ())
    self.assertEmits(other.columnCategoriesChanged, (), ())

  def test_use_model_categories_changed(self) -> None:
    """What 'useModelCategoriesChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::useModelCategoriesChanged(bool enable)
    self.assertEmits(one.useModelCategoriesChanged, (True,), (True,))
    self.assertEmits(other.useModelCategoriesChanged, (False,), (False,))

  def test_auto_row_categories_changed(self) -> None:
    """What 'autoRowCategoriesChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::autoRowCategoriesChanged(bool enable)
    self.assertEmits(one.autoRowCategoriesChanged, (True,), (True,))
    self.assertEmits(other.autoRowCategoriesChanged, (False,), (False,))

  def test_auto_column_categories_changed(self) -> None:
    """What 'autoColumnCategoriesChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::autoColumnCategoriesChanged(bool enable)
    self.assertEmits(one.autoColumnCategoriesChanged, (True,), (True,))
    self.assertEmits(other.autoColumnCategoriesChanged, (False,), (False,))

  def test_row_role_pattern_changed(self) -> None:
    """What 'rowRolePatternChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::rowRolePatternChanged(const
    #      QRegularExpression &pattern)
    self.assertEmits(
        one.rowRolePatternChanged,
        (QRegularExpression('l+(o)'),),
        (QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)),))
    self.assertEmits(
        other.rowRolePatternChanged,
        (QRegularExpression('[a-e]+'),),
        (QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)),))

  def test_column_role_pattern_changed(self) -> None:
    """What 'columnRolePatternChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::columnRolePatternChanged(const
    #      QRegularExpression &pattern)
    self.assertEmits(
        one.columnRolePatternChanged,
        (QRegularExpression('l+(o)'),),
        (QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)),))
    self.assertEmits(
        other.columnRolePatternChanged,
        (QRegularExpression('[a-e]+'),),
        (QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)),))

  def test_value_role_pattern_changed(self) -> None:
    """What 'valueRolePatternChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::valueRolePatternChanged(const
    #      QRegularExpression &pattern)
    self.assertEmits(
        one.valueRolePatternChanged,
        (QRegularExpression('l+(o)'),),
        (QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)),))
    self.assertEmits(
        other.valueRolePatternChanged,
        (QRegularExpression('[a-e]+'),),
        (QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)),))

  def test_rotation_role_pattern_changed(self) -> None:
    """What 'rotationRolePatternChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::rotationRolePatternChanged(const
    #      QRegularExpression &pattern)
    self.assertEmits(
        one.rotationRolePatternChanged,
        (QRegularExpression('l+(o)'),),
        (QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)),))
    self.assertEmits(
        other.rotationRolePatternChanged,
        (QRegularExpression('[a-e]+'),),
        (QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)),))

  def test_row_role_replace_changed(self) -> None:
    """What 'rowRoleReplaceChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::rowRoleReplaceChanged(const QString
    #      &replace)
    self.assertEmits(
        one.rowRoleReplaceChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.rowRoleReplaceChanged, ('abcdefgh',), ('abcdefgh',))

  def test_column_role_replace_changed(self) -> None:
    """What 'columnRoleReplaceChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::columnRoleReplaceChanged(const QString
    #      &replace)
    self.assertEmits(
        one.columnRoleReplaceChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.columnRoleReplaceChanged, ('abcdefgh',), ('abcdefgh',))

  def test_value_role_replace_changed(self) -> None:
    """What 'valueRoleReplaceChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::valueRoleReplaceChanged(const QString
    #      &replace)
    self.assertEmits(
        one.valueRoleReplaceChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.valueRoleReplaceChanged, ('abcdefgh',), ('abcdefgh',))

  def test_rotation_role_replace_changed(self) -> None:
    """What 'rotationRoleReplaceChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::rotationRoleReplaceChanged(const QString
    #      &replace)
    self.assertEmits(
        one.rotationRoleReplaceChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.rotationRoleReplaceChanged, ('abcdefgh',), ('abcdefgh',))

  def test_multi_match_behavior_changed(self) -> None:
    """What 'multiMatchBehaviorChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelBarDataProxy::multiMatchBehaviorChanged(
    #      QItemModelBarDataProxy::MultiMatchBehavior behavior)
    self.assertEmits(
        one.multiMatchBehaviorChanged,
        (QItemModelBarDataProxy.MultiMatchBehavior.Last,),
        (QItemModelBarDataProxy.MultiMatchBehavior.Last,))
    self.assertEmits(
        other.multiMatchBehaviorChanged,
        (QItemModelBarDataProxy.MultiMatchBehavior.Cumulative,),
        (QItemModelBarDataProxy.MultiMatchBehavior.Cumulative,))
