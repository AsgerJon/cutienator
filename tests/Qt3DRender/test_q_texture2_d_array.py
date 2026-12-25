"""
TestQTexture2DArray asks each function of QTexture2DArray what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QTexture2DArray
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQTexture2DArray(CharonTest):
  """The functions of QTexture2DArray."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTexture2DArray()
    self.other = QTexture2DArray()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QTexture2DArray::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QTexture2DArray.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTexture2DArray.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTexture2DArray.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTexture2DArray.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QTexture2DArray::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QTexture2DArray answers."""
    #  Qt3DRender::QTexture2DArray::QTexture2DArray(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QTexture2DArray(parent)
    parent2 = QNode()
    made = QTexture2DArray(parent2)
    made = QTexture2DArray()
