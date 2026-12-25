"""
TestQShaderKey asks each function of QShaderKey what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QShader, QShaderKey
from cutienator.QtGui import QShaderVersion

from tests.charon_test import CharonTest


class TestQShaderKey(CharonTest):
  """The functions of QShaderKey."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QShaderKey()
    self.other = QShaderKey()

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QShader::Source QShaderKey::source() const
    self.assertAnswer(one.source(), QShader.Source.SpirvShader)
    self.assertAnswer(other.source(), QShader.Source.SpirvShader)

  def test_source_version(self) -> None:
    """What 'sourceVersion' answers."""
    one, other = self.one, self.other
    #  QShaderVersion QShaderKey::sourceVersion() const
    given = one.sourceVersion()
    self.assertIs(type(given), QShaderVersion)
    given = other.sourceVersion()
    self.assertIs(type(given), QShaderVersion)

  def test_source_variant(self) -> None:
    """What 'sourceVariant' answers."""
    one, other = self.one, self.other
    #  QShader::Variant QShaderKey::sourceVariant() const
    self.assertAnswer(one.sourceVariant(), QShader.Variant.StandardShader)
    self.assertAnswer(other.sourceVariant(), QShader.Variant.StandardShader)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void QShaderKey::setSource(QShader::Source s)
    one.setSource(QShader.Source.GlslShader)
    self.assertAnswer(one.source(), QShader.Source.GlslShader)
    other.setSource(QShader.Source.WgslShader)
    self.assertAnswer(other.source(), QShader.Source.WgslShader)

  def test_set_source_version(self) -> None:
    """What 'setSourceVersion' answers."""
    one, other = self.one, self.other
    #  void QShaderKey::setSourceVersion(const QShaderVersion &sver)
    one.setSourceVersion(QShaderVersion(2, QShaderVersion.Flags.GlslEs))
    other.setSourceVersion(QShaderVersion())

  def test_set_source_variant(self) -> None:
    """What 'setSourceVariant' answers."""
    one, other = self.one, self.other
    #  void QShaderKey::setSourceVariant(QShader::Variant svar)
    one.setSourceVariant(QShader.Variant.BatchableVertexShader)
    self.assertAnswer(
        one.sourceVariant(), QShader.Variant.BatchableVertexShader)
    other.setSourceVariant(QShader.Variant.HdrCapableFragmentShader)
    self.assertAnswer(
        other.sourceVariant(), QShader.Variant.HdrCapableFragmentShader)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QShaderKey &lhs, const QShaderKey &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QShaderKey(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QShaderKey &lhs, const QShaderKey &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QShaderKey(), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QShaderKey &lhs, const QShaderKey &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QShaderKey(), False)

  def test_made(self) -> None:
    """What a new QShaderKey answers."""
    one, other = self.one, self.other
    #  QShaderKey::QShaderKey()
    made = QShaderKey()
    #  QShaderKey::QShaderKey(QShader::Source s, const QShaderVersion &sver,
    #      QShader::Variant svar)
    made = QShaderKey(
        QShader.Source.GlslShader,
        QShaderVersion(2, QShaderVersion.Flags.GlslEs),
        QShader.Variant.BatchableVertexShader)
    self.assertAnswer(made.source(), QShader.Source.GlslShader)
    self.assertAnswer(
        made.sourceVariant(), QShader.Variant.BatchableVertexShader)
    made = QShaderKey(
        QShader.Source.WgslShader,
        QShaderVersion(),
        QShader.Variant.HdrCapableFragmentShader)
    self.assertAnswer(made.source(), QShader.Source.WgslShader)
    self.assertAnswer(
        made.sourceVariant(), QShader.Variant.HdrCapableFragmentShader)
    made = QShaderKey(
        QShader.Source.GlslShader,
        QShaderVersion(2, QShaderVersion.Flags.GlslEs))
    self.assertAnswer(made.source(), QShader.Source.GlslShader)
    #  QShaderKey::QShaderKey(const QShaderKey &other)
    made = QShaderKey(other)
    made = QShaderKey(one)
