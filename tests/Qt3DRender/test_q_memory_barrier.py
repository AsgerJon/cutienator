"""
TestQMemoryBarrier asks each function of QMemoryBarrier what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QMemoryBarrier
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQMemoryBarrier(CharonTest):
  """The functions of QMemoryBarrier."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMemoryBarrier()
    self.other = QMemoryBarrier()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QMemoryBarrier::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QMemoryBarrier.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QMemoryBarrier.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMemoryBarrier.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMemoryBarrier.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QMemoryBarrier::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_wait_operations(self) -> None:
    """What 'waitOperations' answers."""
    one, other = self.one, self.other
    #  Operations Qt3DRender::QMemoryBarrier::waitOperations() const
    self.assertAnswer(one.waitOperations(), QMemoryBarrier.Operations.NULL)
    self.assertAnswer(other.waitOperations(), QMemoryBarrier.Operations.NULL)

  def test_made(self) -> None:
    """What a new QMemoryBarrier answers."""
    #  Qt3DRender::QMemoryBarrier::QMemoryBarrier(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QMemoryBarrier(parent)
    parent2 = QNode()
    made = QMemoryBarrier(parent2)
    made = QMemoryBarrier()
