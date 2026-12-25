"""
TestQPerVertexColorMaterial asks each function of QPerVertexColorMaterial
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QPerVertexColorMaterial
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQPerVertexColorMaterial(CharonTest):
  """The functions of QPerVertexColorMaterial."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPerVertexColorMaterial()
    self.other = QPerVertexColorMaterial()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QPerVertexColorMaterial::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QPerVertexColorMaterial.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QPerVertexColorMaterial.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QPerVertexColorMaterial.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPerVertexColorMaterial.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QPerVertexColorMaterial::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QPerVertexColorMaterial answers."""
    #  Qt3DExtras::QPerVertexColorMaterial::QPerVertexColorMaterial(
    #      Qt3DCore::QNode *parent)
    parent = QNode()
    made = QPerVertexColorMaterial(parent)
    parent2 = QNode()
    made = QPerVertexColorMaterial(parent2)
    made = QPerVertexColorMaterial()
