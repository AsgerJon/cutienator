"""
TestQTextureCubeMapArray asks each function of QTextureCubeMapArray what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QTextureCubeMapArray
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQTextureCubeMapArray(CharonTest):
  """The functions of QTextureCubeMapArray."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextureCubeMapArray()
    self.other = QTextureCubeMapArray()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QTextureCubeMapArray::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QTextureCubeMapArray.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTextureCubeMapArray.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTextureCubeMapArray.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTextureCubeMapArray.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QTextureCubeMapArray::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QTextureCubeMapArray answers."""
    #  Qt3DRender::QTextureCubeMapArray::QTextureCubeMapArray(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QTextureCubeMapArray(parent)
    parent2 = QNode()
    made = QTextureCubeMapArray(parent2)
    made = QTextureCubeMapArray()
