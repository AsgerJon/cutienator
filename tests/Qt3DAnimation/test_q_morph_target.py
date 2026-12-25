"""
TestQMorphTarget asks each function of QMorphTarget what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QMorphTarget
from cutienator.QtCore import QObject, QStringList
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

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QMorphTarget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_attribute_names(self) -> None:
    """What 'attributeNames' answers."""
    one, other = self.one, self.other
    #  QStringList Qt3DAnimation::QMorphTarget::attributeNames() const
    self.assertAnswer(one.attributeNames(), QStringList([]))
    self.assertAnswer(other.attributeNames(), QStringList([]))

  def test_made(self) -> None:
    """What a new QMorphTarget answers."""
    #  Qt3DAnimation::QMorphTarget::QMorphTarget(QObject *parent)
    parent = QObject()
    made = QMorphTarget(parent)
    parent2 = QObject()
    made = QMorphTarget(parent2)
    made = QMorphTarget()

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
