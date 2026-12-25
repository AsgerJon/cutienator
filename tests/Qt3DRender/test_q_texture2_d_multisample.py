"""
TestQTexture2DMultisample asks each function of QTexture2DMultisample what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QTexture2DMultisample
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQTexture2DMultisample(CharonTest):
  """The functions of QTexture2DMultisample."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTexture2DMultisample()
    self.other = QTexture2DMultisample()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QTexture2DMultisample::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QTexture2DMultisample.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QTexture2DMultisample.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTexture2DMultisample.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTexture2DMultisample.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QTexture2DMultisample::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QTexture2DMultisample answers."""
    #  Qt3DRender::QTexture2DMultisample::QTexture2DMultisample(
    #      Qt3DCore::QNode *parent)
    parent = QNode()
    made = QTexture2DMultisample(parent)
    parent2 = QNode()
    made = QTexture2DMultisample(parent2)
    made = QTexture2DMultisample()
