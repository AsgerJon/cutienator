"""
TestQItemModelScatterDataProxy asks each function of
QItemModelScatterDataProxy what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QRegularExpression, QStringList
from cutienator.QtCore import QStringListModel
from cutienator.QtGraphs import QItemModelScatterDataProxy
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQItemModelScatterDataProxy(CharonTest):
  """The functions of QItemModelScatterDataProxy."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QItemModelScatterDataProxy()
    self.other = QItemModelScatterDataProxy()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QItemModelScatterDataProxy::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QItemModelScatterDataProxy.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QItemModelScatterDataProxy.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QItemModelScatterDataProxy.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QItemModelScatterDataProxy.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QItemModelScatterDataProxy::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_item_model(self) -> None:
    """What 'itemModel' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QItemModelScatterDataProxy::itemModel() const
    self.assertIsNone(one.itemModel())
    self.assertIsNone(other.itemModel())

  def test_x_pos_role(self) -> None:
    """What 'xPosRole' answers."""
    one, other = self.one, self.other
    #  QString QItemModelScatterDataProxy::xPosRole() const
    self.assertAnswer(one.xPosRole(), '')
    self.assertAnswer(other.xPosRole(), '')

  def test_y_pos_role(self) -> None:
    """What 'yPosRole' answers."""
    one, other = self.one, self.other
    #  QString QItemModelScatterDataProxy::yPosRole() const
    self.assertAnswer(one.yPosRole(), '')
    self.assertAnswer(other.yPosRole(), '')

  def test_z_pos_role(self) -> None:
    """What 'zPosRole' answers."""
    one, other = self.one, self.other
    #  QString QItemModelScatterDataProxy::zPosRole() const
    self.assertAnswer(one.zPosRole(), '')
    self.assertAnswer(other.zPosRole(), '')

  def test_rotation_role(self) -> None:
    """What 'rotationRole' answers."""
    one, other = self.one, self.other
    #  QString QItemModelScatterDataProxy::rotationRole() const
    self.assertAnswer(one.rotationRole(), '')
    self.assertAnswer(other.rotationRole(), '')

  def test_scale_role(self) -> None:
    """What 'scaleRole' answers."""
    one, other = self.one, self.other
    #  QString QItemModelScatterDataProxy::scaleRole() const
    self.assertAnswer(one.scaleRole(), '')
    self.assertAnswer(other.scaleRole(), '')

  def test_x_pos_role_pattern(self) -> None:
    """What 'xPosRolePattern' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QItemModelScatterDataProxy::xPosRolePattern() const
    self.assertAnswer(
        one.xPosRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.xPosRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_y_pos_role_pattern(self) -> None:
    """What 'yPosRolePattern' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QItemModelScatterDataProxy::yPosRolePattern() const
    self.assertAnswer(
        one.yPosRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.yPosRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_z_pos_role_pattern(self) -> None:
    """What 'zPosRolePattern' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QItemModelScatterDataProxy::zPosRolePattern() const
    self.assertAnswer(
        one.zPosRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.zPosRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_rotation_role_pattern(self) -> None:
    """What 'rotationRolePattern' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QItemModelScatterDataProxy::rotationRolePattern()
    #      const
    self.assertAnswer(
        one.rotationRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.rotationRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_scale_role_pattern(self) -> None:
    """What 'scaleRolePattern' answers."""
    one, other = self.one, self.other
    #  QRegularExpression QItemModelScatterDataProxy::scaleRolePattern()
    #      const
    self.assertAnswer(
        one.scaleRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))
    self.assertAnswer(
        other.scaleRolePattern(),
        QRegularExpression('', QRegularExpression.PatternOption(0)))

  def test_x_pos_role_replace(self) -> None:
    """What 'xPosRoleReplace' answers."""
    one, other = self.one, self.other
    #  QString QItemModelScatterDataProxy::xPosRoleReplace() const
    self.assertAnswer(one.xPosRoleReplace(), '')
    self.assertAnswer(other.xPosRoleReplace(), '')

  def test_y_pos_role_replace(self) -> None:
    """What 'yPosRoleReplace' answers."""
    one, other = self.one, self.other
    #  QString QItemModelScatterDataProxy::yPosRoleReplace() const
    self.assertAnswer(one.yPosRoleReplace(), '')
    self.assertAnswer(other.yPosRoleReplace(), '')

  def test_z_pos_role_replace(self) -> None:
    """What 'zPosRoleReplace' answers."""
    one, other = self.one, self.other
    #  QString QItemModelScatterDataProxy::zPosRoleReplace() const
    self.assertAnswer(one.zPosRoleReplace(), '')
    self.assertAnswer(other.zPosRoleReplace(), '')

  def test_rotation_role_replace(self) -> None:
    """What 'rotationRoleReplace' answers."""
    one, other = self.one, self.other
    #  QString QItemModelScatterDataProxy::rotationRoleReplace() const
    self.assertAnswer(one.rotationRoleReplace(), '')
    self.assertAnswer(other.rotationRoleReplace(), '')

  def test_scale_role_replace(self) -> None:
    """What 'scaleRoleReplace' answers."""
    one, other = self.one, self.other
    #  QString QItemModelScatterDataProxy::scaleRoleReplace() const
    self.assertAnswer(one.scaleRoleReplace(), '')
    self.assertAnswer(other.scaleRoleReplace(), '')

  def test_set_item_model(self) -> None:
    """What 'setItemModel' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::setItemModel(QAbstractItemModel
    #      *itemModel)
    itemModel = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setItemModel(itemModel)
    itemModel2 = QStringListModel(QStringList(['x', 'gh']))
    other.setItemModel(itemModel2)

  def test_set_xpos_role(self) -> None:
    """What 'setXPosRole' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::setXPosRole(const QString &role)
    one.setXPosRole('Hello World')
    self.assertAnswer(one.xPosRole(), 'Hello World')
    other.setXPosRole('abcdefgh')
    self.assertAnswer(other.xPosRole(), 'abcdefgh')

  def test_set_ypos_role(self) -> None:
    """What 'setYPosRole' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::setYPosRole(const QString &role)
    one.setYPosRole('Hello World')
    self.assertAnswer(one.yPosRole(), 'Hello World')
    other.setYPosRole('abcdefgh')
    self.assertAnswer(other.yPosRole(), 'abcdefgh')

  def test_set_zpos_role(self) -> None:
    """What 'setZPosRole' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::setZPosRole(const QString &role)
    one.setZPosRole('Hello World')
    self.assertAnswer(one.zPosRole(), 'Hello World')
    other.setZPosRole('abcdefgh')
    self.assertAnswer(other.zPosRole(), 'abcdefgh')

  def test_set_rotation_role(self) -> None:
    """What 'setRotationRole' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::setRotationRole(const QString &role)
    one.setRotationRole('Hello World')
    self.assertAnswer(one.rotationRole(), 'Hello World')
    other.setRotationRole('abcdefgh')
    self.assertAnswer(other.rotationRole(), 'abcdefgh')

  def test_set_scale_role(self) -> None:
    """What 'setScaleRole' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::setScaleRole(const QString &role)
    one.setScaleRole('Hello World')
    self.assertAnswer(one.scaleRole(), 'Hello World')
    other.setScaleRole('abcdefgh')
    self.assertAnswer(other.scaleRole(), 'abcdefgh')

  def test_set_xpos_role_pattern(self) -> None:
    """What 'setXPosRolePattern' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::setXPosRolePattern(const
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
    #  void QItemModelScatterDataProxy::setYPosRolePattern(const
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
    #  void QItemModelScatterDataProxy::setZPosRolePattern(const
    #      QRegularExpression &pattern)
    one.setZPosRolePattern(QRegularExpression('l+(o)'))
    self.assertAnswer(
        one.zPosRolePattern(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    other.setZPosRolePattern(QRegularExpression('[a-e]+'))
    self.assertAnswer(
        other.zPosRolePattern(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))

  def test_set_rotation_role_pattern(self) -> None:
    """What 'setRotationRolePattern' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::setRotationRolePattern(const
    #      QRegularExpression &pattern)
    one.setRotationRolePattern(QRegularExpression('l+(o)'))
    self.assertAnswer(
        one.rotationRolePattern(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    other.setRotationRolePattern(QRegularExpression('[a-e]+'))
    self.assertAnswer(
        other.rotationRolePattern(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))

  def test_set_scale_role_pattern(self) -> None:
    """What 'setScaleRolePattern' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::setScaleRolePattern(const
    #      QRegularExpression &pattern)
    one.setScaleRolePattern(QRegularExpression('l+(o)'))
    self.assertAnswer(
        one.scaleRolePattern(),
        QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)))
    other.setScaleRolePattern(QRegularExpression('[a-e]+'))
    self.assertAnswer(
        other.scaleRolePattern(),
        QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)))

  def test_set_xpos_role_replace(self) -> None:
    """What 'setXPosRoleReplace' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::setXPosRoleReplace(const QString
    #      &replace)
    one.setXPosRoleReplace('Hello World')
    self.assertAnswer(one.xPosRoleReplace(), 'Hello World')
    other.setXPosRoleReplace('abcdefgh')
    self.assertAnswer(other.xPosRoleReplace(), 'abcdefgh')

  def test_set_ypos_role_replace(self) -> None:
    """What 'setYPosRoleReplace' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::setYPosRoleReplace(const QString
    #      &replace)
    one.setYPosRoleReplace('Hello World')
    self.assertAnswer(one.yPosRoleReplace(), 'Hello World')
    other.setYPosRoleReplace('abcdefgh')
    self.assertAnswer(other.yPosRoleReplace(), 'abcdefgh')

  def test_set_zpos_role_replace(self) -> None:
    """What 'setZPosRoleReplace' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::setZPosRoleReplace(const QString
    #      &replace)
    one.setZPosRoleReplace('Hello World')
    self.assertAnswer(one.zPosRoleReplace(), 'Hello World')
    other.setZPosRoleReplace('abcdefgh')
    self.assertAnswer(other.zPosRoleReplace(), 'abcdefgh')

  def test_set_rotation_role_replace(self) -> None:
    """What 'setRotationRoleReplace' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::setRotationRoleReplace(const QString
    #      &replace)
    one.setRotationRoleReplace('Hello World')
    self.assertAnswer(one.rotationRoleReplace(), 'Hello World')
    other.setRotationRoleReplace('abcdefgh')
    self.assertAnswer(other.rotationRoleReplace(), 'abcdefgh')

  def test_set_scale_role_replace(self) -> None:
    """What 'setScaleRoleReplace' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::setScaleRoleReplace(const QString
    #      &replace)
    one.setScaleRoleReplace('Hello World')
    self.assertAnswer(one.scaleRoleReplace(), 'Hello World')
    other.setScaleRoleReplace('abcdefgh')
    self.assertAnswer(other.scaleRoleReplace(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QItemModelScatterDataProxy answers."""
    #  QItemModelScatterDataProxy::QItemModelScatterDataProxy(
    #      QAbstractItemModel *itemModel, QObject *parent)
    itemModel7 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent = QObject()
    made = QItemModelScatterDataProxy(itemModel7, parent)
    itemModel8 = QStringListModel(QStringList(['x', 'gh']))
    parent2 = QObject()
    made = QItemModelScatterDataProxy(itemModel8, parent2)
    itemModel9 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelScatterDataProxy(itemModel9)
    #  QItemModelScatterDataProxy::QItemModelScatterDataProxy(QObject
    #      *parent)
    parent3 = QObject()
    made = QItemModelScatterDataProxy(parent3)
    parent4 = QObject()
    made = QItemModelScatterDataProxy(parent4)
    made = QItemModelScatterDataProxy()
    #  QItemModelScatterDataProxy::QItemModelScatterDataProxy(
    #      QAbstractItemModel *itemModel, const QString &xPosRole, const
    #      QString &yPosRole, const QString &zPosRole, QObject *parent)
    itemModel10 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent5 = QObject()
    made = QItemModelScatterDataProxy(
        itemModel10, 'Hello World', 'abcdefgh', 'x=1; y=2', parent5)
    self.assertAnswer(made.xPosRole(), 'Hello World')
    self.assertAnswer(made.yPosRole(), 'abcdefgh')
    self.assertAnswer(made.zPosRole(), 'x=1; y=2')
    itemModel11 = QStringListModel(QStringList(['x', 'gh']))
    parent6 = QObject()
    made = QItemModelScatterDataProxy(
        itemModel11, 'abcdefgh', 'x=1; y=2', 'Hello World', parent6)
    self.assertAnswer(made.xPosRole(), 'abcdefgh')
    self.assertAnswer(made.yPosRole(), 'x=1; y=2')
    self.assertAnswer(made.zPosRole(), 'Hello World')
    itemModel12 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelScatterDataProxy(
        itemModel12, 'Hello World', 'abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.xPosRole(), 'Hello World')
    self.assertAnswer(made.yPosRole(), 'abcdefgh')
    self.assertAnswer(made.zPosRole(), 'x=1; y=2')
    #  QItemModelScatterDataProxy::QItemModelScatterDataProxy(
    #      QAbstractItemModel *itemModel, const QString &xPosRole, const
    #      QString &yPosRole, const QString &zPosRole, const QString
    #      &rotationRole, QObject *parent)
    itemModel13 = QStringListModel(QStringList(['a', 'bc', 'def']))
    parent7 = QObject()
    made = QItemModelScatterDataProxy(
        itemModel13,
        'Hello World',
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        parent7)
    self.assertAnswer(made.xPosRole(), 'Hello World')
    self.assertAnswer(made.yPosRole(), 'abcdefgh')
    self.assertAnswer(made.zPosRole(), 'x=1; y=2')
    self.assertAnswer(made.rotationRole(), 'Hello World')
    itemModel14 = QStringListModel(QStringList(['x', 'gh']))
    parent8 = QObject()
    made = QItemModelScatterDataProxy(
        itemModel14,
        'abcdefgh',
        'x=1; y=2',
        'Hello World',
        'abcdefgh',
        parent8)
    self.assertAnswer(made.xPosRole(), 'abcdefgh')
    self.assertAnswer(made.yPosRole(), 'x=1; y=2')
    self.assertAnswer(made.zPosRole(), 'Hello World')
    self.assertAnswer(made.rotationRole(), 'abcdefgh')
    itemModel15 = QStringListModel(QStringList(['a', 'bc', 'def']))
    made = QItemModelScatterDataProxy(
        itemModel15, 'Hello World', 'abcdefgh', 'x=1; y=2', 'Hello World')
    self.assertAnswer(made.xPosRole(), 'Hello World')
    self.assertAnswer(made.yPosRole(), 'abcdefgh')
    self.assertAnswer(made.zPosRole(), 'x=1; y=2')
    self.assertAnswer(made.rotationRole(), 'Hello World')

  def test_remap(self) -> None:
    """What 'remap' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::remap(const QString &xPosRole, const
    #      QString &yPosRole, const QString &zPosRole, const QString
    #      &rotationRole)
    one.remap('Hello World', 'abcdefgh', 'x=1; y=2', 'Hello World')
    self.assertAnswer(one.xPosRole(), 'Hello World')
    self.assertAnswer(one.yPosRole(), 'abcdefgh')
    self.assertAnswer(one.zPosRole(), 'x=1; y=2')
    self.assertAnswer(one.rotationRole(), 'Hello World')
    other.remap('abcdefgh', 'x=1; y=2', 'Hello World', 'abcdefgh')
    self.assertAnswer(other.xPosRole(), 'abcdefgh')
    self.assertAnswer(other.yPosRole(), 'x=1; y=2')
    self.assertAnswer(other.zPosRole(), 'Hello World')
    self.assertAnswer(other.rotationRole(), 'abcdefgh')
    #  void QItemModelScatterDataProxy::remap(const QString &xPosRole, const
    #      QString &yPosRole, const QString &zPosRole, const QString
    #      &rotationRole, const QString &scaleRole)
    one.remap(
        'Hello World', 'abcdefgh', 'x=1; y=2', 'Hello World', 'abcdefgh')
    self.assertAnswer(one.scaleRole(), 'abcdefgh')
    other.remap(
        'abcdefgh', 'x=1; y=2', 'Hello World', 'abcdefgh', 'x=1; y=2')
    self.assertAnswer(other.scaleRole(), 'x=1; y=2')

  def test_item_model_changed(self) -> None:
    """What 'itemModelChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::itemModelChanged(const
    #      QAbstractItemModel *itemModel)
    itemModel = QStringListModel(QStringList(['a', 'bc', 'def']))
    self.assertEmits(one.itemModelChanged, (itemModel,), (itemModel,))
    itemModel2 = QStringListModel(QStringList(['x', 'gh']))
    self.assertEmits(other.itemModelChanged, (itemModel2,), (itemModel2,))

  def test_x_pos_role_changed(self) -> None:
    """What 'xPosRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::xPosRoleChanged(const QString &role)
    self.assertEmits(one.xPosRoleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.xPosRoleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_y_pos_role_changed(self) -> None:
    """What 'yPosRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::yPosRoleChanged(const QString &role)
    self.assertEmits(one.yPosRoleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.yPosRoleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_z_pos_role_changed(self) -> None:
    """What 'zPosRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::zPosRoleChanged(const QString &role)
    self.assertEmits(one.zPosRoleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.zPosRoleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_rotation_role_changed(self) -> None:
    """What 'rotationRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::rotationRoleChanged(const QString
    #      &role)
    self.assertEmits(
        one.rotationRoleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.rotationRoleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_scale_role_changed(self) -> None:
    """What 'scaleRoleChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::scaleRoleChanged(const QString &role)
    self.assertEmits(
        one.scaleRoleChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.scaleRoleChanged, ('abcdefgh',), ('abcdefgh',))

  def test_x_pos_role_pattern_changed(self) -> None:
    """What 'xPosRolePatternChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::xPosRolePatternChanged(const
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
    #  void QItemModelScatterDataProxy::yPosRolePatternChanged(const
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
    #  void QItemModelScatterDataProxy::zPosRolePatternChanged(const
    #      QRegularExpression &pattern)
    self.assertEmits(
        one.zPosRolePatternChanged,
        (QRegularExpression('l+(o)'),),
        (QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)),))
    self.assertEmits(
        other.zPosRolePatternChanged,
        (QRegularExpression('[a-e]+'),),
        (QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)),))

  def test_rotation_role_pattern_changed(self) -> None:
    """What 'rotationRolePatternChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::rotationRolePatternChanged(const
    #      QRegularExpression &pattern)
    self.assertEmits(
        one.rotationRolePatternChanged,
        (QRegularExpression('l+(o)'),),
        (QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)),))
    self.assertEmits(
        other.rotationRolePatternChanged,
        (QRegularExpression('[a-e]+'),),
        (QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)),))

  def test_scale_role_pattern_changed(self) -> None:
    """What 'scaleRolePatternChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::scaleRolePatternChanged(const
    #      QRegularExpression &pattern)
    self.assertEmits(
        one.scaleRolePatternChanged,
        (QRegularExpression('l+(o)'),),
        (QRegularExpression('l+(o)', QRegularExpression.PatternOption(0)),))
    self.assertEmits(
        other.scaleRolePatternChanged,
        (QRegularExpression('[a-e]+'),),
        (QRegularExpression('[a-e]+', QRegularExpression.PatternOption(0)),))

  def test_rotation_role_replace_changed(self) -> None:
    """What 'rotationRoleReplaceChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::rotationRoleReplaceChanged(const
    #      QString &replace)
    self.assertEmits(
        one.rotationRoleReplaceChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.rotationRoleReplaceChanged, ('abcdefgh',), ('abcdefgh',))

  def test_x_pos_role_replace_changed(self) -> None:
    """What 'xPosRoleReplaceChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::xPosRoleReplaceChanged(const QString
    #      &replace)
    self.assertEmits(
        one.xPosRoleReplaceChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.xPosRoleReplaceChanged, ('abcdefgh',), ('abcdefgh',))

  def test_y_pos_role_replace_changed(self) -> None:
    """What 'yPosRoleReplaceChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::yPosRoleReplaceChanged(const QString
    #      &replace)
    self.assertEmits(
        one.yPosRoleReplaceChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.yPosRoleReplaceChanged, ('abcdefgh',), ('abcdefgh',))

  def test_z_pos_role_replace_changed(self) -> None:
    """What 'zPosRoleReplaceChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::zPosRoleReplaceChanged(const QString
    #      &replace)
    self.assertEmits(
        one.zPosRoleReplaceChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.zPosRoleReplaceChanged, ('abcdefgh',), ('abcdefgh',))

  def test_scale_role_replace_changed(self) -> None:
    """What 'scaleRoleReplaceChanged' answers."""
    one, other = self.one, self.other
    #  void QItemModelScatterDataProxy::scaleRoleReplaceChanged(const QString
    #      &replace)
    self.assertEmits(
        one.scaleRoleReplaceChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(
        other.scaleRoleReplaceChanged, ('abcdefgh',), ('abcdefgh',))
