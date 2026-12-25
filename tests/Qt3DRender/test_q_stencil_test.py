"""
TestQStencilTest asks each function of QStencilTest what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QStencilTest, QStencilTestArguments
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQStencilTest(CharonTest):
  """The functions of QStencilTest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStencilTest()
    self.other = QStencilTest()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QStencilTest::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QStencilTest.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QStencilTest.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QStencilTest.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QStencilTest.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QStencilTest::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_front(self) -> None:
    """What 'front' answers."""
    one, other = self.one, self.other
    #  QStencilTestArguments *Qt3DRender::QStencilTest::front() const
    self.assertIs(type(one.front()), QStencilTestArguments)
    self.assertIs(type(other.front()), QStencilTestArguments)

  def test_back(self) -> None:
    """What 'back' answers."""
    one, other = self.one, self.other
    #  QStencilTestArguments *Qt3DRender::QStencilTest::back() const
    self.assertIs(type(one.back()), QStencilTestArguments)
    self.assertIs(type(other.back()), QStencilTestArguments)

  def test_made(self) -> None:
    """What a new QStencilTest answers."""
    #  Qt3DRender::QStencilTest::QStencilTest(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QStencilTest(parent)
    parent2 = QNode()
    made = QStencilTest(parent2)
    made = QStencilTest()
