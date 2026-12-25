"""
TestQSetFence asks each function of QSetFence what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QSetFence
from cutienator.QtCore import QVariant
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSetFence(CharonTest):
  """The functions of QSetFence."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSetFence()
    self.other = QSetFence()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QSetFence::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSetFence.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSetFence.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSetFence.tr('Hello World'), 'Hello World')
    self.assertAnswer(QSetFence.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QSetFence::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_handle_type(self) -> None:
    """What 'handleType' answers."""
    one, other = self.one, self.other
    #  HandleType Qt3DRender::QSetFence::handleType() const
    self.assertAnswer(one.handleType(), QSetFence.HandleType.NoHandle)
    self.assertAnswer(other.handleType(), QSetFence.HandleType.NoHandle)

  def test_handle(self) -> None:
    """What 'handle' answers."""
    one, other = self.one, self.other
    #  QVariant Qt3DRender::QSetFence::handle() const
    self.assertAnswer(one.handle(), QVariant())
    self.assertAnswer(other.handle(), QVariant())

  def test_made(self) -> None:
    """What a new QSetFence answers."""
    #  Qt3DRender::QSetFence::QSetFence(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QSetFence(parent)
    parent2 = QNode()
    made = QSetFence(parent2)
    made = QSetFence()

  def test_handle_type_changed(self) -> None:
    """What 'handleTypeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSetFence::handleTypeChanged(HandleType handleType)
    self.assertEmits(
        one.handleTypeChanged,
        (QSetFence.HandleType.OpenGLFenceId,),
        (QSetFence.HandleType.OpenGLFenceId,))
    self.assertEmits(
        other.handleTypeChanged,
        (QSetFence.HandleType.OpenGLFenceId,),
        (QSetFence.HandleType.OpenGLFenceId,))

  def test_handle_changed(self) -> None:
    """What 'handleChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSetFence::handleChanged(QVariant handle)
    self.assertEmits(one.handleChanged, (QVariant(5),), (QVariant(5),))
    self.assertEmits(
        other.handleChanged, (QVariant('12'),), (QVariant('12'),))
