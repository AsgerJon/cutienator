"""
TestQItemModelSurfaceDataProxy asks each function of
QItemModelSurfaceDataProxy what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QRegularExpression, QStringList
from cutienator.QtCore import QStringListModel
from cutienator.QtGraphs import QItemModelSurfaceDataProxy
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQItemModelSurfaceDataProxy(CharonTest):
  """The functions of QItemModelSurfaceDataProxy."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QItemModelSurfaceDataProxy()
    self.other = QItemModelSurfaceDataProxy()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QItemModelSurfaceDataProxy::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QItemModelSurfaceDataProxy.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QItemModelSurfaceDataProxy.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QItemModelSurfaceDataProxy.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QItemModelSurfaceDataProxy.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QItemModelSurfaceDataProxy::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_item_model(self) -> None:
    """What 'itemModel' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QItemModelSurfaceDataProxy::itemModel() const
    self.assertIsNone(one.itemModel())
    self.assertIsNone(other.itemModel())

  def test_row_role(self) -> None:
    """What 'rowRole' answers."""
    one, other = self.one, self.other
    #  QString QItemModelSurfaceDataProxy::rowRole() const
    self.assertAnswer(one.rowRole(), '')
    self.assertAnswer(other.rowRole(), '')

  def test_column_role(self) -> None:
    """What 'columnRole' answers."""
    one, other = self.one, self.other
    #  QString QItemModelSurfaceDataProxy::columnRole() const
    self.assertAnswer(one.columnRole(), '')
    self.assertAnswer(other.columnRole(), '')

  def test_x_pos_role(self) -> None:
    """What 'xPosRole' answers."""
    one, other = self.one, self.other
    #  QString QItemModelSurfaceDataProxy::xPosRole() const
    self.assertAnswer(one.xPosRole(), '')
    self.assertAnswer(other.xPosRole(), '')

  def test_y_pos_role(self) -> None:
    """What 'yPosRole' answers."""
    one, other = self.one, self.other
    #  QString QItemModelSurfaceDataProxy::yPosRole() const
    self.assertAnswer(one.yPosRole(), '')
    self.assertAnswer(other.yPosRole(), '')

  def test_z_pos_role(self) -> None:
    """What 'zPosRole' answers."""
    one, other = self.one, self.other
    #  QString QItemModelSurfaceDataProxy::zPosRole() const
    self.assertAnswer(one.zPosRole(), '')
    self.assertAnswer(other.zPosRole(), '')

  def test_row_categories(self) -> None:
    """What 'rowCategories' answers."""
    one, other = self.one, self.other
    #  QStringList QItemModelSurfaceDataProxy::rowCategories() const
    self.assertAnswer(one.rowCategories(), QStringList([]))
    self.assertAnswer(other.rowCategories(), QStringList([]))

  def test_column_categories(self) -> None:
    """What 'columnCategories' answers."""
    one, other = self.one, self.other
    #  QStringList QItemModelSurfaceDataProxy::columnCategories() const
    self.assertAnswer(one.columnCategories(), QStringList([]))
    self.assertAnswer(other.columnCategories(), QStringList([]))

  def test_use_model_categories(self) -> None:
    """What 'useModelCategories' answers."""
    one, other = self.one, self.other
    #  bool QItemModelSurfaceDataProxy::useModelCategories() const
    self.assertAnswer(one.useModelCategories(), False)
    self.assertAnswer(other.useModelCategories(), False)

  def test_auto_row_categories(self) -> None:
    """What 'autoRowCategories' answers."""
    one, other = self.one, self.other
    #  bool QItemModelSurfaceDataProxy::autoRowCategories() const
    self.assertAnswer(one.autoRowCategories(), True)
    self.assertAnswer(other.autoRowCategories(), True)

  def test_auto_column_categories(self) -> None:
    """What 'autoColumnCategories' answers."""
    one, other = self.one, self.other
    #  bool QItemModelSurfaceDataProxy::autoColumnCategories() const
    self.assertAnswer(one.autoColumnCategories(), True)
    self.assertAnswer(other.autoColumnCategories(), True)

  def test_row_role_pattern(self) -> None:
    """What 'rowRolePattern' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QItemModelSurfaceDataProxy::rowRolePattern() const
    self.assertAnswer(
        one.rowRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.rowRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_column_role_pattern(self) -> None:
    """What 'columnRolePattern' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QItemModelSurfaceDataProxy::columnRolePattern()
    #      const
    self.assertAnswer(
        one.columnRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.columnRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_x_pos_role_pattern(self) -> None:
    """What 'xPosRolePattern' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QItemModelSurfaceDataProxy::xPosRolePattern() const
    self.assertAnswer(
        one.xPosRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.xPosRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_y_pos_role_pattern(self) -> None:
    """What 'yPosRolePattern' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QItemModelSurfaceDataProxy::yPosRolePattern() const
    self.assertAnswer(
        one.yPosRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.yPosRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_z_pos_role_pattern(self) -> None:
    """What 'zPosRolePattern' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QItemModelSurfaceDataProxy::zPosRolePattern() const
    self.assertAnswer(
        one.zPosRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.zPosRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_row_role_replace(self) -> None:
    """What 'rowRoleReplace' answers."""
    one, other = self.one, self.other
    #  QString QItemModelSurfaceDataProxy::rowRoleReplace() const
    self.assertAnswer(one.rowRoleReplace(), '')
    self.assertAnswer(other.rowRoleReplace(), '')

  def test_column_role_replace(self) -> None:
    """What 'columnRoleReplace' answers."""
    one, other = self.one, self.other
    #  QString QItemModelSurfaceDataProxy::columnRoleReplace() const
    self.assertAnswer(one.columnRoleReplace(), '')
    self.assertAnswer(other.columnRoleReplace(), '')

  def test_x_pos_role_replace(self) -> None:
    """What 'xPosRoleReplace' answers."""
    one, other = self.one, self.other
    #  QString QItemModelSurfaceDataProxy::xPosRoleReplace() const
    self.assertAnswer(one.xPosRoleReplace(), '')
    self.assertAnswer(other.xPosRoleReplace(), '')

  def test_y_pos_role_replace(self) -> None:
    """What 'yPosRoleReplace' answers."""
    one, other = self.one, self.other
    #  QString QItemModelSurfaceDataProxy::yPosRoleReplace() const
    self.assertAnswer(one.yPosRoleReplace(), '')
    self.assertAnswer(other.yPosRoleReplace(), '')

  def test_z_pos_role_replace(self) -> None:
    """What 'zPosRoleReplace' answers."""
    one, other = self.one, self.other
    #  QString QItemModelSurfaceDataProxy::zPosRoleReplace() const
    self.assertAnswer(one.zPosRoleReplace(), '')
    self.assertAnswer(other.zPosRoleReplace(), '')

  def test_multi_match_behavior(self) -> None:
    """What 'multiMatchBehavior' answers."""
    one, other = self.one, self.other
    #  QItemModelSurfaceDataProxy::MultiMatchBehavior
    #      QItemModelSurfaceDataProxy::multiMatchBehavior() const
    self.assertAnswer(
        one.multiMatchBehavior(),
        QItemModelSurfaceDataProxy.MultiMatchBehavior.Last)
    self.assertAnswer(
        other.multiMatchBehavior(),
        QItemModelSurfaceDataProxy.MultiMatchBehavior.Last)

  def test_set_item_model(self) -> None:
    """What 'setItemModel' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setItemModel(QAbstractItemModel
    #      *itemModel)
    itemModel = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setItemModel(itemModel)
    itemModel2 = QStringListModel(QStringList(['x', 'gh']))
    other.setItemModel(itemModel2)

  def test_set_row_role(self) -> None:
    """What 'setRowRole' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setRowRole(const QString &role)
    one.setRowRole('Hello World')
    self.assertAnswer(one.rowRole(), 'Hello World')
    other.setRowRole('abcdefgh')
    self.assertAnswer(other.rowRole(), 'abcdefgh')

  def test_set_column_role(self) -> None:
    """What 'setColumnRole' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setColumnRole(const QString &role)
    one.setColumnRole('Hello World')
    self.assertAnswer(one.columnRole(), 'Hello World')
    other.setColumnRole('abcdefgh')
    self.assertAnswer(other.columnRole(), 'abcdefgh')

  def test_set_xpos_role(self) -> None:
    """What 'setXPosRole' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setXPosRole(const QString &role)
    one.setXPosRole('Hello World')
    self.assertAnswer(one.xPosRole(), 'Hello World')
    other.setXPosRole('abcdefgh')
    self.assertAnswer(other.xPosRole(), 'abcdefgh')

  def test_set_ypos_role(self) -> None:
    """What 'setYPosRole' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setYPosRole(const QString &role)
    one.setYPosRole('Hello World')
    self.assertAnswer(one.yPosRole(), 'Hello World')
    other.setYPosRole('abcdefgh')
    self.assertAnswer(other.yPosRole(), 'abcdefgh')

  def test_set_zpos_role(self) -> None:
    """What 'setZPosRole' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setZPosRole(const QString &role)
    one.setZPosRole('Hello World')
    self.assertAnswer(one.zPosRole(), 'Hello World')
    other.setZPosRole('abcdefgh')
    self.assertAnswer(other.zPosRole(), 'abcdefgh')

  def test_set_row_categories(self) -> None:
    """What 'setRowCategories' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setRowCategories(const QStringList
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
    #  void QItemModelSurfaceDataProxy::setColumnCategories(const QStringList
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
    #  void QItemModelSurfaceDataProxy::setUseModelCategories(bool enable)
    one.setUseModelCategories(True)
    self.assertAnswer(one.useModelCategories(), True)
    other.setUseModelCategories(False)

  def test_set_auto_row_categories(self) -> None:
    """What 'setAutoRowCategories' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setAutoRowCategories(bool enable)
    one.setAutoRowCategories(True)
    other.setAutoRowCategories(False)
    self.assertAnswer(other.autoRowCategories(), False)

  def test_set_auto_column_categories(self) -> None:
    """What 'setAutoColumnCategories' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setAutoColumnCategories(bool enable)
    one.setAutoColumnCategories(True)
    other.setAutoColumnCategories(False)
    self.assertAnswer(other.autoColumnCategories(), False)

  def test_set_row_role_pattern(self) -> None:
    """What 'setRowRolePattern' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setRowRolePattern(const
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
    #  void QItemModelSurfaceDataProxy::setColumnRolePattern(const
    #      QRegularExpression &pattern)
    one.setColumnRolePattern(QRegularExpression('l+(o)'))
    self.assertAnswer(
        one.columnRolePattern(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    other.setColumnRolePattern(QRegularExpression('[a-e]+'))
    self.assertAnswer(
        other.columnRolePattern(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))

  def test_set_xpos_role_pattern(self) -> None:
    """What 'setXPosRolePattern' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setXPosRolePattern(const
    #      QRegularExpression &pattern)
    one.setXPosRolePattern(QRegularExpression('l+(o)'))
    self.assertAnswer(
        one.xPosRolePattern(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    other.setXPosRolePattern(QRegularExpression('[a-e]+'))
    self.assertAnswer(
        other.xPosRolePattern(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))

  def test_set_ypos_role_pattern(self) -> None:
    """What 'setYPosRolePattern' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setYPosRolePattern(const
    #      QRegularExpression &pattern)
    one.setYPosRolePattern(QRegularExpression('l+(o)'))
    self.assertAnswer(
        one.yPosRolePattern(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    other.setYPosRolePattern(QRegularExpression('[a-e]+'))
    self.assertAnswer(
        other.yPosRolePattern(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))

  def test_set_zpos_role_pattern(self) -> None:
    """What 'setZPosRolePattern' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setZPosRolePattern(const
    #      QRegularExpression &pattern)
    one.setZPosRolePattern(QRegularExpression('l+(o)'))
    self.assertAnswer(
        one.zPosRolePattern(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    other.setZPosRolePattern(QRegularExpression('[a-e]+'))
    self.assertAnswer(
        other.zPosRolePattern(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))

  def test_set_row_role_replace(self) -> None:
    """What 'setRowRoleReplace' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setRowRoleReplace(const QString
    #      &replace)
    one.setRowRoleReplace('Hello World')
    self.assertAnswer(one.rowRoleReplace(), 'Hello World')
    other.setRowRoleReplace('abcdefgh')
    self.assertAnswer(other.rowRoleReplace(), 'abcdefgh')

  def test_set_column_role_replace(self) -> None:
    """What 'setColumnRoleReplace' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setColumnRoleReplace(const QString
    #      &replace)
    one.setColumnRoleReplace('Hello World')
    self.assertAnswer(one.columnRoleReplace(), 'Hello World')
    other.setColumnRoleReplace('abcdefgh')
    self.assertAnswer(other.columnRoleReplace(), 'abcdefgh')

  def test_set_xpos_role_replace(self) -> None:
    """What 'setXPosRoleReplace' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setXPosRoleReplace(const QString
    #      &replace)
    one.setXPosRoleReplace('Hello World')
    self.assertAnswer(one.xPosRoleReplace(), 'Hello World')
    other.setXPosRoleReplace('abcdefgh')
    self.assertAnswer(other.xPosRoleReplace(), 'abcdefgh')

  def test_set_ypos_role_replace(self) -> None:
    """What 'setYPosRoleReplace' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setYPosRoleReplace(const QString
    #      &replace)
    one.setYPosRoleReplace('Hello World')
    self.assertAnswer(one.yPosRoleReplace(), 'Hello World')
    other.setYPosRoleReplace('abcdefgh')
    self.assertAnswer(other.yPosRoleReplace(), 'abcdefgh')

  def test_set_zpos_role_replace(self) -> None:
    """What 'setZPosRoleReplace' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setZPosRoleReplace(const QString
    #      &replace)
    one.setZPosRoleReplace('Hello World')
    self.assertAnswer(one.zPosRoleReplace(), 'Hello World')
    other.setZPosRoleReplace('abcdefgh')
    self.assertAnswer(other.zPosRoleReplace(), 'abcdefgh')

  def test_set_multi_match_behavior(self) -> None:
    """What 'setMultiMatchBehavior' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::setMultiMatchBehavior(
    #      QItemModelSurfaceDataProxy::MultiMatchBehavior behavior)
    one.setMultiMatchBehavior(
        QItemModelSurfaceDataProxy.MultiMatchBehavior.Last)
    other.setMultiMatchBehavior(
        QItemModelSurfaceDataProxy.MultiMatchBehavior.CumulativeY)
    self.assertAnswer(
        other.multiMatchBehavior(),
        QItemModelSurfaceDataProxy.MultiMatchBehavior.CumulativeY)

  def test_made(self) -> None:
    """What a new QItemModelSurfaceDataProxy answers."""
    #  QItemModelSurfaceDataProxy::QItemModelSurfaceDataProxy(
    #      QAbstractItemModel *itemModel, QObject *parent)
    itemModel13 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent = QObject()
    made = QItemModelSurfaceDataProxy(itemModel13, parent)
    itemModel14 = QStringListModel(QStringList(['x', 'gh']))
    parent2 = QObject()
    made = QItemModelSurfaceDataProxy(itemModel14, parent2)
    itemModel15 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelSurfaceDataProxy(itemModel15)
    #  QItemModelSurfaceDataProxy::QItemModelSurfaceDataProxy(QObject
    #      *parent)
    parent3 = QObject()
    made = QItemModelSurfaceDataProxy(parent3)
    parent4 = QObject()
    made = QItemModelSurfaceDataProxy(parent4)
    made = QItemModelSurfaceDataProxy()
    #  QItemModelSurfaceDataProxy::QItemModelSurfaceDataProxy(
    #      QAbstractItemModel *itemModel, const QString &yPosRole, QObject
    #      *parent)
    itemModel16 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent5 = QObject()
    made = QItemModelSurfaceDataProxy(itemModel16, 'Hello World', parent5)
    self.assertAnswer(made.yPosRole(), 'Hello World')
    self.assertAnswer(made.useModelCategories(), True)
    itemModel17 = QStringListModel(QStringList(['x', 'gh']))
    parent6 = QObject()
    made = QItemModelSurfaceDataProxy(itemModel17, 'abcdefgh', parent6)
    self.assertAnswer(made.yPosRole(), 'abcdefgh')
    self.assertAnswer(made.useModelCategories(), True)
    itemModel18 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelSurfaceDataProxy(itemModel18, 'Hello World')
    self.assertAnswer(made.yPosRole(), 'Hello World')
    self.assertAnswer(made.useModelCategories(), True)
    #  QItemModelSurfaceDataProxy::QItemModelSurfaceDataProxy(
    #      QAbstractItemModel *itemModel, const QString &rowRole, const
    #      QString &columnRole, const QString &yPosRole, QObject *parent)
    itemModel19 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent7 = QObject()
    made = QItemModelSurfaceDataProxy(
        itemModel19, 'Hello World', 'abcdefgh', 'x=1; y=2', parent7)
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.xPosRole(), 'abcdefgh')
    self.assertAnswer(made.yPosRole(), 'x=1; y=2')
    self.assertAnswer(made.zPosRole(), 'Hello World')
    itemModel20 = QStringListModel(QStringList(['x', 'gh']))
    parent8 = QObject()
    made = QItemModelSurfaceDataProxy(
        itemModel20, 'abcdefgh', 'x=1; y=2', 'Hello World', parent8)
    self.assertAnswer(made.rowRole(), 'abcdefgh')
    self.assertAnswer(made.columnRole(), 'x=1; y=2')
    self.assertAnswer(made.xPosRole(), 'x=1; y=2')
    self.assertAnswer(made.yPosRole(), 'Hello World')
    self.assertAnswer(made.zPosRole(), 'abcdefgh')
    itemModel21 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelSurfaceDataProxy(
        itemModel21, 'Hello World', 'abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.xPosRole(), 'abcdefgh')
    self.assertAnswer(made.yPosRole(), 'x=1; y=2')
    self.assertAnswer(made.zPosRole(), 'Hello World')
    #  QItemModelSurfaceDataProxy::QItemModelSurfaceDataProxy(
    #      QAbstractItemModel *itemModel, const QString &rowRole, const
    #      QString &columnRole, const QString &xPosRole, const QString
    #      &yPosRole, const QString &zPosRole, QObject *parent)
    itemModel22 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent9 = QObject()
    made = QItemModelSurfaceDataProxy(
        itemModel22,
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        'abcdefgh',
        parent9)
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.xPosRole(), 'x=1; y=2')
    self.assertAnswer(made.yPosRole(), 'Hello World')
    self.assertAnswer(made.zPosRole(), 'abcdefgh')
    itemModel23 = QStringListModel(QStringList(['x', 'gh']))
    parent10 = QObject()
    made = QItemModelSurfaceDataProxy(
        itemModel23,
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        parent10)
    self.assertAnswer(made.rowRole(), 'abcdefgh')
    self.assertAnswer(made.columnRole(), 'x=1; y=2')
    self.assertAnswer(made.xPosRole(), 'Hello World')
    self.assertAnswer(made.yPosRole(), 'abcdefgh')
    self.assertAnswer(made.zPosRole(), 'x=1; y=2')
    itemModel24 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelSurfaceDataProxy(
        itemModel24,
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        'abcdefgh')
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.xPosRole(), 'x=1; y=2')
    self.assertAnswer(made.yPosRole(), 'Hello World')
    self.assertAnswer(made.zPosRole(), 'abcdefgh')
    #  QItemModelSurfaceDataProxy::QItemModelSurfaceDataProxy(
    #      QAbstractItemModel *itemModel, const QString &rowRole, const
    #      QString &columnRole, const QString &yPosRole, const QStringList
    #      &rowCategories, const QStringList &columnCategories, QObject
    #      *parent)
    itemModel25 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent11 = QObject()
    made = QItemModelSurfaceDataProxy(
        itemModel25,
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        parent11)
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.xPosRole(), 'abcdefgh')
    self.assertAnswer(made.yPosRole(), 'x=1; y=2')
    self.assertAnswer(made.zPosRole(), 'Hello World')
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
    made = QItemModelSurfaceDataProxy(
        itemModel26,
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w']),
        parent12)
    self.assertAnswer(made.rowRole(), 'abcdefgh')
    self.assertAnswer(made.columnRole(), 'x=1; y=2')
    self.assertAnswer(made.xPosRole(), 'x=1; y=2')
    self.assertAnswer(made.yPosRole(), 'Hello World')
    self.assertAnswer(made.zPosRole(), 'abcdefgh')
    self.assertAnswer(
        made.rowCategories(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        made.columnCategories(),
        QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w']))
    self.assertAnswer(made.autoRowCategories(), False)
    self.assertAnswer(made.autoColumnCategories(), False)
    itemModel27 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelSurfaceDataProxy(
        itemModel27,
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.xPosRole(), 'abcdefgh')
    self.assertAnswer(made.yPosRole(), 'x=1; y=2')
    self.assertAnswer(made.zPosRole(), 'Hello World')
    self.assertAnswer(
        made.rowCategories(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        made.columnCategories(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(made.autoRowCategories(), False)
    self.assertAnswer(made.autoColumnCategories(), False)
    #  QItemModelSurfaceDataProxy::QItemModelSurfaceDataProxy(
    #      QAbstractItemModel *itemModel, const QString &rowRole, const
    #      QString &columnRole, const QString &xPosRole, const QString
    #      &yPosRole, const QString &zPosRole, const QStringList
    #      &rowCategories, const QStringList &columnCategories, QObject
    #      *parent)
    itemModel28 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent13 = QObject()
    made = QItemModelSurfaceDataProxy(
        itemModel28,
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        'abcdefgh',
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        parent13)
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.xPosRole(), 'x=1; y=2')
    self.assertAnswer(made.yPosRole(), 'Hello World')
    self.assertAnswer(made.zPosRole(), 'abcdefgh')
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
    made = QItemModelSurfaceDataProxy(
        itemModel29,
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w']),
        parent14)
    self.assertAnswer(made.rowRole(), 'abcdefgh')
    self.assertAnswer(made.columnRole(), 'x=1; y=2')
    self.assertAnswer(made.xPosRole(), 'Hello World')
    self.assertAnswer(made.yPosRole(), 'abcdefgh')
    self.assertAnswer(made.zPosRole(), 'x=1; y=2')
    self.assertAnswer(
        made.rowCategories(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        made.columnCategories(),
        QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w']))
    self.assertAnswer(made.autoRowCategories(), False)
    self.assertAnswer(made.autoColumnCategories(), False)
    itemModel30 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelSurfaceDataProxy(
        itemModel30,
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        'abcdefgh',
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(made.rowRole(), 'Hello World')
    self.assertAnswer(made.columnRole(), 'abcdefgh')
    self.assertAnswer(made.xPosRole(), 'x=1; y=2')
    self.assertAnswer(made.yPosRole(), 'Hello World')
    self.assertAnswer(made.zPosRole(), 'abcdefgh')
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
    #  void QItemModelSurfaceDataProxy::remap(const QString &rowRole, const
    #      QString &columnRole, const QString &xPosRole, const QString
    #      &yPosRole, const QString &zPosRole, const QStringList
    #      &rowCategories, const QStringList &columnCategories)
    one.remap(
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        'abcdefgh',
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(one.rowRole(), 'Hello World')
    self.assertAnswer(one.columnRole(), 'abcdefgh')
    self.assertAnswer(one.xPosRole(), 'x=1; y=2')
    self.assertAnswer(one.yPosRole(), 'Hello World')
    self.assertAnswer(one.zPosRole(), 'abcdefgh')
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
        'x=1; y=2',
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),
        QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w']))
    self.assertAnswer(other.rowRole(), 'abcdefgh')
    self.assertAnswer(other.columnRole(), 'x=1; y=2')
    self.assertAnswer(other.xPosRole(), 'Hello World')
    self.assertAnswer(other.yPosRole(), 'abcdefgh')
    self.assertAnswer(other.zPosRole(), 'x=1; y=2')
    self.assertAnswer(
        other.rowCategories(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.columnCategories(),
        QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w']))

  def test_row_category_index(self) -> None:
    """What 'rowCategoryIndex' answers."""
    one, other = self.one, self.other
    #  qsizetype QItemModelSurfaceDataProxy::rowCategoryIndex(const QString
    #      &category)
    self.assertAnswer(one.rowCategoryIndex('Hello World'), -1)
    self.assertAnswer(other.rowCategoryIndex('abcdefgh'), -1)

  def test_column_category_index(self) -> None:
    """What 'columnCategoryIndex' answers."""
    one, other = self.one, self.other
    #  qsizetype QItemModelSurfaceDataProxy::columnCategoryIndex(const
    #      QString &category)
    self.assertAnswer(one.columnCategoryIndex('Hello World'), -1)
    self.assertAnswer(other.columnCategoryIndex('abcdefgh'), -1)

  def test_item_model_changed(self) -> None:
    """What 'itemModelChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::itemModelChanged(const
    #      QAbstractItemModel *itemModel)
    itemModel = QStringListModel(QStringList(['a', 'bc', 'def']))
    self.assertEmits(one.itemModelChanged, (itemModel,), (itemModel,))
    itemModel2 = QStringListModel(QStringList(['x', 'gh']))
    self.assertEmits(other.itemModelChanged, (itemModel2,), (itemModel2,))

  def test_row_role_changed(self) -> None:
    """What 'rowRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::rowRoleChanged(const QString &role)
    self.assertEmits(one.rowRoleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.rowRoleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_column_role_changed(self) -> None:
    """What 'columnRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::columnRoleChanged(const QString
    #      &role)
    self.assertEmits(
        one.columnRoleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.columnRoleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_x_pos_role_changed(self) -> None:
    """What 'xPosRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::xPosRoleChanged(const QString &role)
    self.assertEmits(one.xPosRoleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.xPosRoleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_y_pos_role_changed(self) -> None:
    """What 'yPosRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::yPosRoleChanged(const QString &role)
    self.assertEmits(one.yPosRoleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.yPosRoleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_z_pos_role_changed(self) -> None:
    """What 'zPosRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::zPosRoleChanged(const QString &role)
    self.assertEmits(one.zPosRoleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.zPosRoleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_row_categories_changed(self) -> None:
    """What 'rowCategoriesChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::rowCategoriesChanged()
    self.assertEmits(one.rowCategoriesChanged, (), ())
    self.assertEmits(other.rowCategoriesChanged, (), ())

  def test_column_categories_changed(self) -> None:
    """What 'columnCategoriesChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::columnCategoriesChanged()
    self.assertEmits(one.columnCategoriesChanged, (), ())
    self.assertEmits(other.columnCategoriesChanged, (), ())

  def test_use_model_categories_changed(self) -> None:
    """What 'useModelCategoriesChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::useModelCategoriesChanged(bool
    #      enable)
    self.assertEmits(one.useModelCategoriesChanged, (True,), (True,))
    self.assertEmits(other.useModelCategoriesChanged, (False,), (False,))

  def test_auto_row_categories_changed(self) -> None:
    """What 'autoRowCategoriesChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::autoRowCategoriesChanged(bool enable)
    self.assertEmits(one.autoRowCategoriesChanged, (True,), (True,))
    self.assertEmits(other.autoRowCategoriesChanged, (False,), (False,))

  def test_auto_column_categories_changed(self) -> None:
    """What 'autoColumnCategoriesChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::autoColumnCategoriesChanged(bool
    #      enable)
    self.assertEmits(one.autoColumnCategoriesChanged, (True,), (True,))
    self.assertEmits(other.autoColumnCategoriesChanged, (False,), (False,))

  def test_row_role_pattern_changed(self) -> None:
    """What 'rowRolePatternChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::rowRolePatternChanged(const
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
    #  void QItemModelSurfaceDataProxy::columnRolePatternChanged(const
    #      QRegularExpression &pattern)
    self.assertEmits(
        one.columnRolePatternChanged,
        (QRegularExpression('l+(o)'),),
        (QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)),))
    self.assertEmits(
        other.columnRolePatternChanged,
        (QRegularExpression('[a-e]+'),),
        (QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)),))

  def test_x_pos_role_pattern_changed(self) -> None:
    """What 'xPosRolePatternChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::xPosRolePatternChanged(const
    #      QRegularExpression &pattern)
    self.assertEmits(
        one.xPosRolePatternChanged,
        (QRegularExpression('l+(o)'),),
        (QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)),))
    self.assertEmits(
        other.xPosRolePatternChanged,
        (QRegularExpression('[a-e]+'),),
        (QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)),))

  def test_y_pos_role_pattern_changed(self) -> None:
    """What 'yPosRolePatternChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::yPosRolePatternChanged(const
    #      QRegularExpression &pattern)
    self.assertEmits(
        one.yPosRolePatternChanged,
        (QRegularExpression('l+(o)'),),
        (QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)),))
    self.assertEmits(
        other.yPosRolePatternChanged,
        (QRegularExpression('[a-e]+'),),
        (QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)),))

  def test_z_pos_role_pattern_changed(self) -> None:
    """What 'zPosRolePatternChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::zPosRolePatternChanged(const
    #      QRegularExpression &pattern)
    self.assertEmits(
        one.zPosRolePatternChanged,
        (QRegularExpression('l+(o)'),),
        (QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)),))
    self.assertEmits(
        other.zPosRolePatternChanged,
        (QRegularExpression('[a-e]+'),),
        (QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)),))

  def test_row_role_replace_changed(self) -> None:
    """What 'rowRoleReplaceChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::rowRoleReplaceChanged(const QString
    #      &replace)
    self.assertEmits(
        one.rowRoleReplaceChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.rowRoleReplaceChanged, ('abcdefgh',), ('abcdefgh',))

  def test_column_role_replace_changed(self) -> None:
    """What 'columnRoleReplaceChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::columnRoleReplaceChanged(const
    #      QString &replace)
    self.assertEmits(
        one.columnRoleReplaceChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.columnRoleReplaceChanged, ('abcdefgh',), ('abcdefgh',))

  def test_x_pos_role_replace_changed(self) -> None:
    """What 'xPosRoleReplaceChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::xPosRoleReplaceChanged(const QString
    #      &replace)
    self.assertEmits(
        one.xPosRoleReplaceChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.xPosRoleReplaceChanged, ('abcdefgh',), ('abcdefgh',))

  def test_y_pos_role_replace_changed(self) -> None:
    """What 'yPosRoleReplaceChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::yPosRoleReplaceChanged(const QString
    #      &replace)
    self.assertEmits(
        one.yPosRoleReplaceChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.yPosRoleReplaceChanged, ('abcdefgh',), ('abcdefgh',))

  def test_z_pos_role_replace_changed(self) -> None:
    """What 'zPosRoleReplaceChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::zPosRoleReplaceChanged(const QString
    #      &replace)
    self.assertEmits(
        one.zPosRoleReplaceChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.zPosRoleReplaceChanged, ('abcdefgh',), ('abcdefgh',))

  def test_multi_match_behavior_changed(self) -> None:
    """What 'multiMatchBehaviorChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelSurfaceDataProxy::multiMatchBehaviorChanged(
    #      QItemModelSurfaceDataProxy::MultiMatchBehavior behavior)
    self.assertEmits(
        one.multiMatchBehaviorChanged,
        (QItemModelSurfaceDataProxy.MultiMatchBehavior.Last,),
        (QItemModelSurfaceDataProxy.MultiMatchBehavior.Last,))
    self.assertEmits(
        other.multiMatchBehaviorChanged,
        (QItemModelSurfaceDataProxy.MultiMatchBehavior.CumulativeY,),
        (QItemModelSurfaceDataProxy.MultiMatchBehavior.CumulativeY,))
