"""
TestQRhiShaderStage asks each function of QRhiShaderStage what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QRhiShaderStage, QShader

from tests.charon_test import CharonTest


class TestQRhiShaderStage(CharonTest):
  """The functions of QRhiShaderStage."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRhiShaderStage()
    self.other = QRhiShaderStage()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QRhiShaderStage::type() const
    self.assertAnswer(one.type(), QRhiShaderStage.Type.Vertex)
    self.assertAnswer(other.type(), QRhiShaderStage.Type.Vertex)

  def test_shader(self) -> None:
    """What 'shader' answers."""
    one, other = self.one, self.other
    #  QShader QRhiShaderStage::shader() const
    given = one.shader()
    self.assertIs(type(given), QShader)
    given = other.shader()
    self.assertIs(type(given), QShader)

  def test_shader_variant(self) -> None:
    """What 'shaderVariant' answers."""
    one, other = self.one, self.other
    #  QShader::Variant QRhiShaderStage::shaderVariant() const
    self.assertAnswer(one.shaderVariant(), QShader.Variant.StandardShader)
    self.assertAnswer(other.shaderVariant(), QShader.Variant.StandardShader)

  def test_set_type(self) -> None:
    """What 'setType' answers."""
    one, other = self.one, self.other
    #  void QRhiShaderStage::setType(Type t)
    one.setType(QRhiShaderStage.Type.TessellationControl)
    self.assertAnswer(one.type(), QRhiShaderStage.Type.TessellationControl)
    other.setType(QRhiShaderStage.Type.Compute)
    self.assertAnswer(other.type(), QRhiShaderStage.Type.Compute)

  def test_set_shader(self) -> None:
    """What 'setShader' answers."""
    one, other = self.one, self.other
    #  void QRhiShaderStage::setShader(const QShader &s)
    one.setShader(QShader())
    other.setShader(QShader())

  def test_set_shader_variant(self) -> None:
    """What 'setShaderVariant' answers."""
    one, other = self.one, self.other
    #  void QRhiShaderStage::setShaderVariant(QShader::Variant v)
    one.setShaderVariant(QShader.Variant.BatchableVertexShader)
    self.assertAnswer(
        one.shaderVariant(), QShader.Variant.BatchableVertexShader)
    other.setShaderVariant(QShader.Variant.HdrCapableFragmentShader)
    self.assertAnswer(
        other.shaderVariant(), QShader.Variant.HdrCapableFragmentShader)

  def test_made(self) -> None:
    """What a new QRhiShaderStage answers."""
    one, other = self.one, self.other
    #  QRhiShaderStage::QRhiShaderStage()
    made = QRhiShaderStage()
    #  QRhiShaderStage::QRhiShaderStage(Type type, const QShader &shader,
    #      QShader::Variant v)
    made = QRhiShaderStage(
        QRhiShaderStage.Type.TessellationControl,
        QShader(),
        QShader.Variant.BatchableVertexShader)
    self.assertAnswer(made.type(), QRhiShaderStage.Type.TessellationControl)
    self.assertAnswer(
        made.shaderVariant(), QShader.Variant.BatchableVertexShader)
    made = QRhiShaderStage(
        QRhiShaderStage.Type.Compute,
        QShader(),
        QShader.Variant.HdrCapableFragmentShader)
    self.assertAnswer(made.type(), QRhiShaderStage.Type.Compute)
    self.assertAnswer(
        made.shaderVariant(), QShader.Variant.HdrCapableFragmentShader)
    made = QRhiShaderStage(
        QRhiShaderStage.Type.TessellationControl, QShader())
    self.assertAnswer(made.type(), QRhiShaderStage.Type.TessellationControl)
    #  QRhiShaderStage::QRhiShaderStage(const QRhiShaderStage &other)
    made = QRhiShaderStage(other)
    made = QRhiShaderStage(one)
