"""
TestQBlendEquation asks each function of QBlendEquation what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QBlendEquation
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQBlendEquation(CharonTest):
  """The functions of QBlendEquation."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBlendEquation()
    self.other = QBlendEquation()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QBlendEquation::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QBlendEquation.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QBlendEquation.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBlendEquation.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QBlendEquation.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QBlendEquation::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_blend_function(self) -> None:
    """What 'blendFunction' answers."""
    one, other = self.one, self.other
    #  BlendFunction Qt3DRender::QBlendEquation::blendFunction() const
    self.assertAnswer(one.blendFunction(), QBlendEquation.BlendFunction.Add)
    self.assertAnswer(
        other.blendFunction(), QBlendEquation.BlendFunction.Add)

  def test_set_blend_function(self) -> None:
    """What 'setBlendFunction' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquation::setBlendFunction(BlendFunction
    #      blendFunction)
    one.setBlendFunction(QBlendEquation.BlendFunction.Add)
    other.setBlendFunction(QBlendEquation.BlendFunction.Max)
    self.assertAnswer(
        other.blendFunction(), QBlendEquation.BlendFunction.Max)

  def test_made(self) -> None:
    """What a new QBlendEquation answers."""
    #  Qt3DRender::QBlendEquation::QBlendEquation(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QBlendEquation(parent)
    parent2 = QNode()
    made = QBlendEquation(parent2)
    made = QBlendEquation()

  def test_blend_function_changed(self) -> None:
    """What 'blendFunctionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlendEquation::blendFunctionChanged(BlendFunction
    #      blendFunction)
    self.assertEmits(
        one.blendFunctionChanged,
        (QBlendEquation.BlendFunction.Add,),
        (QBlendEquation.BlendFunction.Add,))
    self.assertEmits(
        other.blendFunctionChanged,
        (QBlendEquation.BlendFunction.Max,),
        (QBlendEquation.BlendFunction.Max,))
