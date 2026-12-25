"""
TestQMorphTarget asks each function of QMorphTarget what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QMorphTarget
from cutienator.Qt3DCore import QAttribute, QGeometry
from cutienator.QtCore import QList, QObject, QStringList
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQMorphTarget(CharonTest):
  """The functions of QMorphTarget."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMorphTarget()
    self.other = QMorphTarget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QMorphTarget::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QMorphTarget.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QMorphTarget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMorphTarget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMorphTarget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_from_geometry(self) -> None:
    """What 'fromGeometry' answers."""
    #  QMorphTarget
    #      *Qt3DAnimation::QMorphTarget::fromGeometry(Qt3DCore::QGeometry
    #      *geometry, const QStringList &attributes)
    geometry = QGeometry()
    self.assertIs(
        type(
            QMorphTarget.fromGeometry(
                geometry,
                QStringList(
                    ['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))),
        QMorphTarget)
    geometry2 = QGeometry()
    self.assertIs(
        type(
            QMorphTarget.fromGeometry(
                geometry2,
                QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))),
        QMorphTarget)

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QMorphTarget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_attribute_list(self) -> None:
    """What 'attributeList' answers."""
    one, other = self.one, self.other
    #  QList<Qt3DCore::QAttribute *>
    #      Qt3DAnimation::QMorphTarget::attributeList() const
    self.assertEqual(len(one.attributeList()), 0)
    self.assertEqual(len(other.attributeList()), 0)

  def test_attribute_names(self) -> None:
    """What 'attributeNames' answers."""
    one, other = self.one, self.other
    #  QStringList Qt3DAnimation::QMorphTarget::attributeNames() const
    self.assertAnswer(one.attributeNames(), QStringList([]))
    self.assertAnswer(other.attributeNames(), QStringList([]))

  def test_set_attributes(self) -> None:
    """What 'setAttributes' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphTarget::setAttributes(const
    #      QList<Qt3DCore::QAttribute *> &attributes)
    one.setAttributes(QList[QAttribute]([QAttribute(), QAttribute()]))
    self.assertEqual(len(one.attributeList()), 2)
    self.assertAnswer(one.attributeNames(), QStringList(['', '']))
    other.setAttributes(QList[QAttribute]([QAttribute(), QAttribute()]))
    self.assertEqual(len(other.attributeList()), 2)
    self.assertAnswer(other.attributeNames(), QStringList(['', '']))

  def test_made(self) -> None:
    """What a new QMorphTarget answers."""
    #  Qt3DAnimation::QMorphTarget::QMorphTarget(QObject *parent)
    parent = QObject()
    made = QMorphTarget(parent)
    parent2 = QObject()
    made = QMorphTarget(parent2)
    made = QMorphTarget()

  def test_add_attribute(self) -> None:
    """What 'addAttribute' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphTarget::addAttribute(Qt3DCore::QAttribute
    #      *attribute)
    attribute = QAttribute()
    one.addAttribute(attribute)
    self.assertEqual(len(one.attributeList()), 1)
    self.assertAnswer(one.attributeNames(), QStringList(['']))
    attribute2 = QAttribute()
    other.addAttribute(attribute2)
    self.assertEqual(len(other.attributeList()), 1)
    self.assertAnswer(other.attributeNames(), QStringList(['']))

  def test_remove_attribute(self) -> None:
    """What 'removeAttribute' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphTarget::removeAttribute(Qt3DCore::QAttribute
    #      *attribute)
    attribute = QAttribute()
    one.removeAttribute(attribute)
    attribute2 = QAttribute()
    other.removeAttribute(attribute2)

  def test_attribute_names_changed(self) -> None:
    """What 'attributeNamesChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphTarget::attributeNamesChanged(const
    #      QStringList &attributeNames)
    self.assertEmits(
        one.attributeNamesChanged,
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),),
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),))
    self.assertEmits(
        other.attributeNamesChanged,
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),),
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),))
