"""
TestQTexture2D asks each function of QTexture2D what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QTexture2D
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQTexture2D(CharonTest):
  """The functions of QTexture2D."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTexture2D()
    self.other = QTexture2D()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QTexture2D::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QTexture2D.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTexture2D.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTexture2D.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTexture2D.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QTexture2D::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QTexture2D answers."""
    #  Qt3DRender::QTexture2D::QTexture2D(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QTexture2D(parent)
    parent2 = QNode()
    made = QTexture2D(parent2)
    made = QTexture2D()
