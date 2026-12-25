"""
TestQRenderPass asks each function of QRenderPass what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QRenderPass
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQRenderPass(CharonTest):
  """The functions of QRenderPass."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRenderPass()
    self.other = QRenderPass()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QRenderPass::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QRenderPass.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QRenderPass.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRenderPass.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRenderPass.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QRenderPass::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_shader_program(self) -> None:
    """What 'shaderProgram' answers."""
    one, other = self.one, self.other
    #  QShaderProgram *Qt3DRender::QRenderPass::shaderProgram() const
    self.assertIsNone(one.shaderProgram())
    self.assertIsNone(other.shaderProgram())
