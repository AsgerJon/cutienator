"""
TestQShaderProgramBuilder asks each function of QShaderProgramBuilder what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QShaderProgram, QShaderProgramBuilder
from cutienator.QtCore import QByteArray, QStringList, QUrl
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQShaderProgramBuilder(CharonTest):
  """The functions of QShaderProgramBuilder."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QShaderProgramBuilder()
    self.other = QShaderProgramBuilder()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QShaderProgramBuilder::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QShaderProgramBuilder.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QShaderProgramBuilder.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QShaderProgramBuilder.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QShaderProgramBuilder.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QShaderProgramBuilder::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_shader_program(self) -> None:
    """What 'shaderProgram' answers."""
    one, other = self.one, self.other
    #  QShaderProgram *Qt3DRender::QShaderProgramBuilder::shaderProgram()
    #      const
    self.assertIsNone(one.shaderProgram())
    self.assertIsNone(other.shaderProgram())

  def test_enabled_layers(self) -> None:
    """What 'enabledLayers' answers."""
    one, other = self.one, self.other
    #  QStringList Qt3DRender::QShaderProgramBuilder::enabledLayers() const
    self.assertAnswer(one.enabledLayers(), QStringList([]))
    self.assertAnswer(other.enabledLayers(), QStringList([]))

  def test_vertex_shader_graph(self) -> None:
    """What 'vertexShaderGraph' answers."""
    one, other = self.one, self.other
    #  QUrl Qt3DRender::QShaderProgramBuilder::vertexShaderGraph() const
    self.assertAnswer(one.vertexShaderGraph(), QUrl())
    self.assertAnswer(other.vertexShaderGraph(), QUrl())

  def test_tessellation_control_shader_graph(self) -> None:
    """What 'tessellationControlShaderGraph' answers."""
    one, other = self.one, self.other
    #  QUrl
    #      Qt3DRender::QShaderProgramBuilder::tessellationControlShaderGraph(
    #      ) const
    self.assertAnswer(one.tessellationControlShaderGraph(), QUrl())
    self.assertAnswer(other.tessellationControlShaderGraph(), QUrl())

  def test_tessellation_evaluation_shader_graph(self) -> None:
    """What 'tessellationEvaluationShaderGraph' answers."""
    one, other = self.one, self.other
    #  QUrl
    #      Qt3DRender::QShaderProgramBuilder::tessellationEvaluationShaderGra
    #      ph() const
    self.assertAnswer(one.tessellationEvaluationShaderGraph(), QUrl())
    self.assertAnswer(other.tessellationEvaluationShaderGraph(), QUrl())

  def test_geometry_shader_graph(self) -> None:
    """What 'geometryShaderGraph' answers."""
    one, other = self.one, self.other
    #  QUrl Qt3DRender::QShaderProgramBuilder::geometryShaderGraph() const
    self.assertAnswer(one.geometryShaderGraph(), QUrl())
    self.assertAnswer(other.geometryShaderGraph(), QUrl())

  def test_fragment_shader_graph(self) -> None:
    """What 'fragmentShaderGraph' answers."""
    one, other = self.one, self.other
    #  QUrl Qt3DRender::QShaderProgramBuilder::fragmentShaderGraph() const
    self.assertAnswer(one.fragmentShaderGraph(), QUrl())
    self.assertAnswer(other.fragmentShaderGraph(), QUrl())

  def test_compute_shader_graph(self) -> None:
    """What 'computeShaderGraph' answers."""
    one, other = self.one, self.other
    #  QUrl Qt3DRender::QShaderProgramBuilder::computeShaderGraph() const
    self.assertAnswer(one.computeShaderGraph(), QUrl())
    self.assertAnswer(other.computeShaderGraph(), QUrl())

  def test_vertex_shader_code(self) -> None:
    """What 'vertexShaderCode' answers."""
    one, other = self.one, self.other
    #  QByteArray Qt3DRender::QShaderProgramBuilder::vertexShaderCode() const
    self.assertAnswer(one.vertexShaderCode(), QByteArray(b''))
    self.assertAnswer(other.vertexShaderCode(), QByteArray(b''))

  def test_tessellation_control_shader_code(self) -> None:
    """What 'tessellationControlShaderCode' answers."""
    one, other = self.one, self.other
    #  QByteArray
    #      Qt3DRender::QShaderProgramBuilder::tessellationControlShaderCode()
    #      const
    self.assertAnswer(one.tessellationControlShaderCode(), QByteArray(b''))
    self.assertAnswer(other.tessellationControlShaderCode(), QByteArray(b''))

  def test_tessellation_evaluation_shader_code(self) -> None:
    """What 'tessellationEvaluationShaderCode' answers."""
    one, other = self.one, self.other
    #  QByteArray
    #      Qt3DRender::QShaderProgramBuilder::tessellationEvaluationShaderCod
    #      e() const
    self.assertAnswer(
        one.tessellationEvaluationShaderCode(), QByteArray(b''))
    self.assertAnswer(
        other.tessellationEvaluationShaderCode(), QByteArray(b''))

  def test_geometry_shader_code(self) -> None:
    """What 'geometryShaderCode' answers."""
    one, other = self.one, self.other
    #  QByteArray Qt3DRender::QShaderProgramBuilder::geometryShaderCode()
    #      const
    self.assertAnswer(one.geometryShaderCode(), QByteArray(b''))
    self.assertAnswer(other.geometryShaderCode(), QByteArray(b''))

  def test_fragment_shader_code(self) -> None:
    """What 'fragmentShaderCode' answers."""
    one, other = self.one, self.other
    #  QByteArray Qt3DRender::QShaderProgramBuilder::fragmentShaderCode()
    #      const
    self.assertAnswer(one.fragmentShaderCode(), QByteArray(b''))
    self.assertAnswer(other.fragmentShaderCode(), QByteArray(b''))

  def test_compute_shader_code(self) -> None:
    """What 'computeShaderCode' answers."""
    one, other = self.one, self.other
    #  QByteArray Qt3DRender::QShaderProgramBuilder::computeShaderCode()
    #      const
    self.assertAnswer(one.computeShaderCode(), QByteArray(b''))
    self.assertAnswer(other.computeShaderCode(), QByteArray(b''))

  def test_set_shader_program(self) -> None:
    """What 'setShaderProgram' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::setShaderProgram(Qt3DRender::Q
    #      ShaderProgram *program)
    program = QShaderProgram()
    one.setShaderProgram(program)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    program2 = QShaderProgram()
    other.setShaderProgram(program2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_enabled_layers(self) -> None:
    """What 'setEnabledLayers' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::setEnabledLayers(const
    #      QStringList &layers)
    one.setEnabledLayers(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.enabledLayers(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setEnabledLayers(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.enabledLayers(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_vertex_shader_graph(self) -> None:
    """What 'setVertexShaderGraph' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::setVertexShaderGraph(const
    #      QUrl &vertexShaderGraph)
    one.setVertexShaderGraph(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.vertexShaderGraph(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setVertexShaderGraph(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        other.vertexShaderGraph(), QUrl('file:///home/me/notes.txt'))

  def test_set_tessellation_control_shader_graph(self) -> None:
    """What 'setTessellationControlShaderGraph' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::setTessellationControlShaderGr
    #      aph(const QUrl &tessellationControlShaderGraph)
    one.setTessellationControlShaderGraph(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.tessellationControlShaderGraph(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setTessellationControlShaderGraph(
        QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        other.tessellationControlShaderGraph(),
        QUrl('file:///home/me/notes.txt'))

  def test_set_tessellation_evaluation_shader_graph(self) -> None:
    """What 'setTessellationEvaluationShaderGraph' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::setTessellationEvaluationShade
    #      rGraph(const QUrl &tessellationEvaluationShaderGraph)
    one.setTessellationEvaluationShaderGraph(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.tessellationEvaluationShaderGraph(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setTessellationEvaluationShaderGraph(
        QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        other.tessellationEvaluationShaderGraph(),
        QUrl('file:///home/me/notes.txt'))

  def test_set_geometry_shader_graph(self) -> None:
    """What 'setGeometryShaderGraph' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::setGeometryShaderGraph(const
    #      QUrl &geometryShaderGraph)
    one.setGeometryShaderGraph(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.geometryShaderGraph(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setGeometryShaderGraph(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        other.geometryShaderGraph(), QUrl('file:///home/me/notes.txt'))

  def test_set_fragment_shader_graph(self) -> None:
    """What 'setFragmentShaderGraph' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::setFragmentShaderGraph(const
    #      QUrl &fragmentShaderGraph)
    one.setFragmentShaderGraph(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.fragmentShaderGraph(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setFragmentShaderGraph(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        other.fragmentShaderGraph(), QUrl('file:///home/me/notes.txt'))

  def test_set_compute_shader_graph(self) -> None:
    """What 'setComputeShaderGraph' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::setComputeShaderGraph(const
    #      QUrl &computeShaderGraph)
    one.setComputeShaderGraph(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.computeShaderGraph(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setComputeShaderGraph(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        other.computeShaderGraph(), QUrl('file:///home/me/notes.txt'))

  def test_made(self) -> None:
    """What a new QShaderProgramBuilder answers."""
    #  Qt3DRender::QShaderProgramBuilder::QShaderProgramBuilder(
    #      Qt3DCore::QNode *parent)
    parent = QNode()
    made = QShaderProgramBuilder(parent)
    parent2 = QNode()
    made = QShaderProgramBuilder(parent2)
    made = QShaderProgramBuilder()

  def test_shader_program_changed(self) -> None:
    """What 'shaderProgramChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::shaderProgramChanged(
    #      Qt3DRender::QShaderProgram *shaderProgram)
    shaderProgram = QShaderProgram()
    self.assertEmits(
        one.shaderProgramChanged, (shaderProgram,), (shaderProgram,))
    shaderProgram2 = QShaderProgram()
    self.assertEmits(
        other.shaderProgramChanged, (shaderProgram2,), (shaderProgram2,))

  def test_enabled_layers_changed(self) -> None:
    """What 'enabledLayersChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::enabledLayersChanged(const
    #      QStringList &layers)
    self.assertEmits(
        one.enabledLayersChanged,
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),),
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),))
    self.assertEmits(
        other.enabledLayersChanged,
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),),
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),))

  def test_vertex_shader_graph_changed(self) -> None:
    """What 'vertexShaderGraphChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::vertexShaderGraphChanged(const
    #      QUrl &vertexShaderGraph)
    self.assertEmits(
        one.vertexShaderGraphChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.vertexShaderGraphChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_tessellation_control_shader_graph_changed(self) -> None:
    """What 'tessellationControlShaderGraphChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::tessellationControlShaderGraph
    #      Changed(const QUrl &tessellationControlShaderGraph)
    self.assertEmits(
        one.tessellationControlShaderGraphChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.tessellationControlShaderGraphChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_tessellation_evaluation_shader_graph_changed(self) -> None:
    """What 'tessellationEvaluationShaderGraphChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::tessellationEvaluationShaderGr
    #      aphChanged(const QUrl &tessellationEvaluationShaderGraph)
    self.assertEmits(
        one.tessellationEvaluationShaderGraphChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.tessellationEvaluationShaderGraphChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_geometry_shader_graph_changed(self) -> None:
    """What 'geometryShaderGraphChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::geometryShaderGraphChanged(
    #      const QUrl &geometryShaderGraph)
    self.assertEmits(
        one.geometryShaderGraphChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.geometryShaderGraphChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_fragment_shader_graph_changed(self) -> None:
    """What 'fragmentShaderGraphChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::fragmentShaderGraphChanged(
    #      const QUrl &fragmentShaderGraph)
    self.assertEmits(
        one.fragmentShaderGraphChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.fragmentShaderGraphChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_compute_shader_graph_changed(self) -> None:
    """What 'computeShaderGraphChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DRender::QShaderProgramBuilder::computeShaderGraphChanged(const
    #      QUrl &computeShaderGraph)
    self.assertEmits(
        one.computeShaderGraphChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.computeShaderGraphChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_vertex_shader_code_changed(self) -> None:
    """What 'vertexShaderCodeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderProgramBuilder::vertexShaderCodeChanged(const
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
    #  void Qt3DRender::QShaderProgramBuilder::tessellationControlShaderCodeC
    #      hanged(const QByteArray &tessellationControlShaderCode)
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
    #  void Qt3DRender::QShaderProgramBuilder::tessellationEvaluationShaderCo
    #      deChanged(const QByteArray &tessellationEvaluationShaderCode)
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
    #  void
    #      Qt3DRender::QShaderProgramBuilder::geometryShaderCodeChanged(const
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
    #  void
    #      Qt3DRender::QShaderProgramBuilder::fragmentShaderCodeChanged(const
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
    #  void Qt3DRender::QShaderProgramBuilder::computeShaderCodeChanged(const
    #      QByteArray &computeShaderCode)
    self.assertEmits(
        one.computeShaderCodeChanged,
        (QByteArray(b'Hello World'),),
        (QByteArray(b'Hello World'),))
    self.assertEmits(
        other.computeShaderCodeChanged,
        (QByteArray(b'abcdefgh'),),
        (QByteArray(b'abcdefgh'),))
