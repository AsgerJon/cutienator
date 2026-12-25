"""
TestQNormalDiffuseMapAlphaMaterial asks each function of
QNormalDiffuseMapAlphaMaterial what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QNormalDiffuseMapAlphaMaterial
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQNormalDiffuseMapAlphaMaterial(CharonTest):
  """The functions of QNormalDiffuseMapAlphaMaterial."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNormalDiffuseMapAlphaMaterial()
    self.other = QNormalDiffuseMapAlphaMaterial()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QNormalDiffuseMapAlphaMaterial::tr(const char *s,
    #      const char *c, int n)
    self.assertAnswer(
        QNormalDiffuseMapAlphaMaterial.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QNormalDiffuseMapAlphaMaterial.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QNormalDiffuseMapAlphaMaterial.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QNormalDiffuseMapAlphaMaterial.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject
    #      *Qt3DExtras::QNormalDiffuseMapAlphaMaterial::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QNormalDiffuseMapAlphaMaterial answers."""
    #  Qt3DExtras::QNormalDiffuseMapAlphaMaterial::QNormalDiffuseMapAlphaMate
    #      rial(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QNormalDiffuseMapAlphaMaterial(parent)
    parent2 = QNode()
    made = QNormalDiffuseMapAlphaMaterial(parent2)
    made = QNormalDiffuseMapAlphaMaterial()
