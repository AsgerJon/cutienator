"""
TestQShaderBaker asks each function of QShaderBaker what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication, QShader
from cutienator.QtShaderTools import QShaderBaker

from tests.charon_test import CharonTest


class TestQShaderBaker(CharonTest):
  """The functions of QShaderBaker."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QShaderBaker()
    self.other = QShaderBaker()

  def test_error_message(self) -> None:
    """What 'errorMessage' answers."""
    one, other = self.one, self.other
    #  QString QShaderBaker::errorMessage() const
    self.assertAnswer(one.errorMessage(), '')
    self.assertAnswer(other.errorMessage(), '')

  def test_set_source_file_name(self) -> None:
    """What 'setSourceFileName' answers."""
    one, other = self.one, self.other
    #  void QShaderBaker::setSourceFileName(const QString &fileName)
    one.setSourceFileName('Hello World')
    other.setSourceFileName('abcdefgh')

  def test_set_preamble(self) -> None:
    """What 'setPreamble' answers."""
    one, other = self.one, self.other
    #  void QShaderBaker::setPreamble(const QByteArray &preamble)
    one.setPreamble(QByteArray(b'Hello World'))
    other.setPreamble(QByteArray(b'abcdefgh'))

  def test_set_batchable_vertex_shader_extra_input_location(self) -> None:
    """What 'setBatchableVertexShaderExtraInputLocation' answers."""
    one, other = self.one, self.other
    #  void QShaderBaker::setBatchableVertexShaderExtraInputLocation(int
    #      location)
    one.setBatchableVertexShaderExtraInputLocation(2)
    other.setBatchableVertexShaderExtraInputLocation(3)

  def test_set_per_target_compilation(self) -> None:
    """What 'setPerTargetCompilation' answers."""
    one, other = self.one, self.other
    #  void QShaderBaker::setPerTargetCompilation(bool enable)
    one.setPerTargetCompilation(True)
    other.setPerTargetCompilation(False)

  def test_set_break_on_shader_translation_error(self) -> None:
    """What 'setBreakOnShaderTranslationError' answers."""
    one, other = self.one, self.other
    #  void QShaderBaker::setBreakOnShaderTranslationError(bool enable)
    one.setBreakOnShaderTranslationError(True)
    other.setBreakOnShaderTranslationError(False)

  def test_set_tessellation_output_vertex_count(self) -> None:
    """What 'setTessellationOutputVertexCount' answers."""
    one, other = self.one, self.other
    #  void QShaderBaker::setTessellationOutputVertexCount(int count)
    one.setTessellationOutputVertexCount(2)
    other.setTessellationOutputVertexCount(3)

  def test_set_multi_view_count(self) -> None:
    """What 'setMultiViewCount' answers."""
    one, other = self.one, self.other
    #  void QShaderBaker::setMultiViewCount(int count)
    one.setMultiViewCount(2)
    other.setMultiViewCount(3)

  def test_set_spirv_options(self) -> None:
    """What 'setSpirvOptions' answers."""
    one, other = self.one, self.other
    #  void QShaderBaker::setSpirvOptions(SpirvOptions options)
    one.setSpirvOptions(QShaderBaker.SpirvOptions.GenerateFullDebugInfo)
    other.setSpirvOptions(QShaderBaker.SpirvOptions.StripDebugAndVarInfo)

  def test_set_glsl_options(self) -> None:
    """What 'setGlslOptions' answers."""
    one, other = self.one, self.other
    #  void QShaderBaker::setGlslOptions(GlslOptions options)
    one.setGlslOptions(
        QShaderBaker.GlslOptions.GlslEsFragDefaultFloatPrecisionMedium)
    other.setGlslOptions(
        QShaderBaker.GlslOptions.GlslEsFragDefaultFloatPrecisionMedium)

  def test_made(self) -> None:
    """What a new QShaderBaker answers."""
    #  QShaderBaker::QShaderBaker()
    made = QShaderBaker()

  def test_bake(self) -> None:
    """What 'bake' answers."""
    one, other = self.one, self.other
    #  QShader QShaderBaker::bake()
    given = one.bake()
    self.assertIs(type(given), QShader)
    self.assertAnswer(
        one.errorMessage(), 'QShaderBaker: No source specified')
    given = other.bake()
    self.assertIs(type(given), QShader)
    self.assertAnswer(
        other.errorMessage(), 'QShaderBaker: No source specified')
