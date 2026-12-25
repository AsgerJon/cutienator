"""
TestQShaderProgram asks each function of QShaderProgram what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QShaderProgram
from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQShaderProgram(CharonTest):
  """The functions of QShaderProgram."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QShaderProgram()
    self.other = QShaderProgram()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QShaderProgram::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QShaderProgram.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QShaderProgram.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QShaderProgram.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QShaderProgram.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QShaderProgram::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_vertex_shader_code(self) -> None:
    """What 'vertexShaderCode' answers."""
    one, other = self.one, self.other
    #  QByteArray Qt3DRender::QShaderProgram::vertexShaderCode() const
    self.assertAnswer(one.vertexShaderCode(), QByteArray(b''))
    self.assertAnswer(other.vertexShaderCode(), QByteArray(b''))

  def test_tessellation_control_shader_code(self) -> None:
    """What 'tessellationControlShaderCode' answers."""
    one, other = self.one, self.other
    #  QByteArray Qt3DRender::QShaderProgram::tessellationControlShaderCode()
    #      const
    self.assertAnswer(one.tessellationControlShaderCode(), QByteArray(b''))
    self.assertAnswer(other.tessellationControlShaderCode(), QByteArray(b''))

  def test_tessellation_evaluation_shader_code(self) -> None:
    """What 'tessellationEvaluationShaderCode' answers."""
    one, other = self.one, self.other
    #  QByteArray
    #      Qt3DRender::QShaderProgram::tessellationEvaluationShaderCode()
    #      const
    self.assertAnswer(
        one.tessellationEvaluationShaderCode(), QByteArray(b''))
    self.assertAnswer(
        other.tessellationEvaluationShaderCode(), QByteArray(b''))

  def test_geometry_shader_code(self) -> None:
    """What 'geometryShaderCode' answers."""
    one, other = self.one, self.other
    #  QByteArray Qt3DRender::QShaderProgram::geometryShaderCode() const
    self.assertAnswer(one.geometryShaderCode(), QByteArray(b''))
    self.assertAnswer(other.geometryShaderCode(), QByteArray(b''))

  def test_fragment_shader_code(self) -> None:
    """What 'fragmentShaderCode' answers."""
    one, other = self.one, self.other
    #  QByteArray Qt3DRender::QShaderProgram::fragmentShaderCode() const
    self.assertAnswer(one.fragmentShaderCode(), QByteArray(b''))
    self.assertAnswer(other.fragmentShaderCode(), QByteArray(b''))

  def test_compute_shader_code(self) -> None:
    """What 'computeShaderCode' answers."""
    one, other = self.one, self.other
    #  QByteArray Qt3DRender::QShaderProgram::computeShaderCode() const
    self.assertAnswer(one.computeShaderCode(), QByteArray(b''))
    self.assertAnswer(other.computeShaderCode(), QByteArray(b''))

  def test_shader_code(self) -> None:
    """What 'shaderCode' answers."""
    one, other = self.one, self.other
    #  QByteArray Qt3DRender::QShaderProgram::shaderCode(ShaderType type)
    #      const
    self.assertAnswer(
        one.shaderCode(QShaderProgram.ShaderType.Fragment), QByteArray(b''))
    self.assertAnswer(
        other.shaderCode(QShaderProgram.ShaderType.Compute), QByteArray(b''))

  def test_log(self) -> None:
    """What 'log' answers."""
    one, other = self.one, self.other
    #  QString Qt3DRender::QShaderProgram::log() const
    self.assertAnswer(one.log(), '')
    self.assertAnswer(other.log(), '')

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  Status Qt3DRender::QShaderProgram::status() const
    self.assertAnswer(one.status(), QShaderProgram.Status.NotReady)
    self.assertAnswer(other.status(), QShaderProgram.Status.NotReady)

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  Format Qt3DRender::QShaderProgram::format() const
    self.assertAnswer(one.format(), QShaderProgram.Format.GLSL)
    self.assertAnswer(other.format(), QShaderProgram.Format.GLSL)

  def test_set_shader_code(self) -> None:
    """What 'setShaderCode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::setShaderCode(ShaderType type, const
    #      QByteArray &shaderCode)
    one.setShaderCode(
        QShaderProgram.ShaderType.Fragment, QByteArray(b'Hello World'))
    self.assertAnswer(one.fragmentShaderCode(), QByteArray(b'Hello World'))
    other.setShaderCode(
        QShaderProgram.ShaderType.Compute, QByteArray(b'abcdefgh'))
    self.assertAnswer(other.computeShaderCode(), QByteArray(b'abcdefgh'))

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::setFormat(Format format)
    one.setFormat(QShaderProgram.Format.SPIRV)
    self.assertAnswer(one.format(), QShaderProgram.Format.SPIRV)
    other.setFormat(QShaderProgram.Format.SPIRV)
    self.assertAnswer(other.format(), QShaderProgram.Format.SPIRV)

  def test_set_vertex_shader_code(self) -> None:
    """What 'setVertexShaderCode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::setVertexShaderCode(const QByteArray
    #      &vertexShaderCode)
    one.setVertexShaderCode(QByteArray(b'Hello World'))
    self.assertAnswer(one.vertexShaderCode(), QByteArray(b'Hello World'))
    other.setVertexShaderCode(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.vertexShaderCode(), QByteArray(b'abcdefgh'))

  def test_set_tessellation_control_shader_code(self) -> None:
    """What 'setTessellationControlShaderCode' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DRender::QShaderProgram::setTessellationControlShaderCode(const
    #      QByteArray &tessellationControlShaderCode)
    one.setTessellationControlShaderCode(QByteArray(b'Hello World'))
    self.assertAnswer(
        one.tessellationControlShaderCode(), QByteArray(b'Hello World'))
    other.setTessellationControlShaderCode(QByteArray(b'abcdefgh'))
    self.assertAnswer(
        other.tessellationControlShaderCode(), QByteArray(b'abcdefgh'))

  def test_set_tessellation_evaluation_shader_code(self) -> None:
    """What 'setTessellationEvaluationShaderCode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::setTessellationEvaluationShaderCode(
    #      const QByteArray &tessellationEvaluationShaderCode)
    one.setTessellationEvaluationShaderCode(QByteArray(b'Hello World'))
    self.assertAnswer(
        one.tessellationEvaluationShaderCode(), QByteArray(b'Hello World'))
    other.setTessellationEvaluationShaderCode(QByteArray(b'abcdefgh'))
    self.assertAnswer(
        other.tessellationEvaluationShaderCode(), QByteArray(b'abcdefgh'))

  def test_set_geometry_shader_code(self) -> None:
    """What 'setGeometryShaderCode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::setGeometryShaderCode(const
    #      QByteArray &geometryShaderCode)
    one.setGeometryShaderCode(QByteArray(b'Hello World'))
    self.assertAnswer(one.geometryShaderCode(), QByteArray(b'Hello World'))
    other.setGeometryShaderCode(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.geometryShaderCode(), QByteArray(b'abcdefgh'))

  def test_set_fragment_shader_code(self) -> None:
    """What 'setFragmentShaderCode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::setFragmentShaderCode(const
    #      QByteArray &fragmentShaderCode)
    one.setFragmentShaderCode(QByteArray(b'Hello World'))
    self.assertAnswer(one.fragmentShaderCode(), QByteArray(b'Hello World'))
    other.setFragmentShaderCode(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.fragmentShaderCode(), QByteArray(b'abcdefgh'))

  def test_set_compute_shader_code(self) -> None:
    """What 'setComputeShaderCode' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::setComputeShaderCode(const QByteArray
    #      &computeShaderCode)
    one.setComputeShaderCode(QByteArray(b'Hello World'))
    self.assertAnswer(one.computeShaderCode(), QByteArray(b'Hello World'))
    other.setComputeShaderCode(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.computeShaderCode(), QByteArray(b'abcdefgh'))

  def test_made(self) -> None:
    """What a new QShaderProgram answers."""
    #  Qt3DRender::QShaderProgram::QShaderProgram(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QShaderProgram(parent)
    parent2 = QNode()
    made = QShaderProgram(parent2)
    made = QShaderProgram()

  def test_vertex_shader_code_changed(self) -> None:
    """What 'vertexShaderCodeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::vertexShaderCodeChanged(const
    #      QByteArray &vertexShaderCode)
    self.assertEmits(
        one.vertexShaderCodeChanged,
        (QByteArray(b'Hello World'),),
        (QByteArray(b'Hello World'),))
    self.assertEmits(
        other.vertexShaderCodeChanged,
        (QByteArray(b'abcdefgh'),),
        (QByteArray(b'abcdefgh'),))

  def test_tessellation_control_shader_code_changed(self) -> None:
    """What 'tessellationControlShaderCodeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::tessellationControlShaderCodeChanged(
    #      const QByteArray &tessellationControlShaderCode)
    self.assertEmits(
        one.tessellationControlShaderCodeChanged,
        (QByteArray(b'Hello World'),),
        (QByteArray(b'Hello World'),))
    self.assertEmits(
        other.tessellationControlShaderCodeChanged,
        (QByteArray(b'abcdefgh'),),
        (QByteArray(b'abcdefgh'),))

  def test_tessellation_evaluation_shader_code_changed(self) -> None:
    """What 'tessellationEvaluationShaderCodeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::tessellationEvaluationShaderCodeChang
    #      ed(const QByteArray &tessellationEvaluationShaderCode)
    self.assertEmits(
        one.tessellationEvaluationShaderCodeChanged,
        (QByteArray(b'Hello World'),),
        (QByteArray(b'Hello World'),))
    self.assertEmits(
        other.tessellationEvaluationShaderCodeChanged,
        (QByteArray(b'abcdefgh'),),
        (QByteArray(b'abcdefgh'),))

  def test_geometry_shader_code_changed(self) -> None:
    """What 'geometryShaderCodeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::geometryShaderCodeChanged(const
    #      QByteArray &geometryShaderCode)
    self.assertEmits(
        one.geometryShaderCodeChanged,
        (QByteArray(b'Hello World'),),
        (QByteArray(b'Hello World'),))
    self.assertEmits(
        other.geometryShaderCodeChanged,
        (QByteArray(b'abcdefgh'),),
        (QByteArray(b'abcdefgh'),))

  def test_fragment_shader_code_changed(self) -> None:
    """What 'fragmentShaderCodeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::fragmentShaderCodeChanged(const
    #      QByteArray &fragmentShaderCode)
    self.assertEmits(
        one.fragmentShaderCodeChanged,
        (QByteArray(b'Hello World'),),
        (QByteArray(b'Hello World'),))
    self.assertEmits(
        other.fragmentShaderCodeChanged,
        (QByteArray(b'abcdefgh'),),
        (QByteArray(b'abcdefgh'),))

  def test_compute_shader_code_changed(self) -> None:
    """What 'computeShaderCodeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::computeShaderCodeChanged(const
    #      QByteArray &computeShaderCode)
    self.assertEmits(
        one.computeShaderCodeChanged,
        (QByteArray(b'Hello World'),),
        (QByteArray(b'Hello World'),))
    self.assertEmits(
        other.computeShaderCodeChanged,
        (QByteArray(b'abcdefgh'),),
        (QByteArray(b'abcdefgh'),))

  def test_log_changed(self) -> None:
    """What 'logChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::logChanged(const QString &log)
    self.assertEmits(one.logChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.logChanged, ('abcdefgh',), ('abcdefgh',))

  def test_status_changed(self) -> None:
    """What 'statusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::statusChanged(Status status)
    self.assertEmits(
        one.statusChanged,
        (QShaderProgram.Status.Ready,),
        (QShaderProgram.Status.Ready,))
    self.assertEmits(
        other.statusChanged,
        (QShaderProgram.Status.Error,),
        (QShaderProgram.Status.Error,))

  def test_format_changed(self) -> None:
    """What 'formatChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgram::formatChanged(Format format)
    self.assertEmits(
        one.formatChanged,
        (QShaderProgram.Format.SPIRV,),
        (QShaderProgram.Format.SPIRV,))
    self.assertEmits(
        other.formatChanged,
        (QShaderProgram.Format.SPIRV,),
        (QShaderProgram.Format.SPIRV,))
