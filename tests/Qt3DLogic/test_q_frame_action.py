"""
TestQFrameAction asks each function of QFrameAction what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DLogic import QFrameAction
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQFrameAction(CharonTest):
  """The functions of QFrameAction."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFrameAction()
    self.other = QFrameAction()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DLogic::QFrameAction::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QFrameAction.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QFrameAction.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QFrameAction.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QFrameAction.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DLogic::QFrameAction::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QFrameAction answers."""
    #  Qt3DLogic::QFrameAction::QFrameAction(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QFrameAction(parent)
    parent2 = QNode()
    made = QFrameAction(parent2)
    made = QFrameAction()

  def test_triggered(self) -> None:
    """What 'triggered' answers."""
    one, other = self.one, self.other
    #  void Qt3DLogic::QFrameAction::triggered(float dt)
    self.assertEmits(one.triggered, (1.5,), (1.5,))
    self.assertEmits(other.triggered, (0.25,), (0.25,))
