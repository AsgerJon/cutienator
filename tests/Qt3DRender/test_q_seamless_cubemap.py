"""
TestQSeamlessCubemap asks each function of QSeamlessCubemap what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QSeamlessCubemap
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSeamlessCubemap(CharonTest):
  """The functions of QSeamlessCubemap."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSeamlessCubemap()
    self.other = QSeamlessCubemap()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QSeamlessCubemap::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QSeamlessCubemap.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSeamlessCubemap.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSeamlessCubemap.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSeamlessCubemap.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QSeamlessCubemap::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QSeamlessCubemap answers."""
    #  Qt3DRender::QSeamlessCubemap::QSeamlessCubemap(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QSeamlessCubemap(parent)
    parent2 = QNode()
    made = QSeamlessCubemap(parent2)
    made = QSeamlessCubemap()
