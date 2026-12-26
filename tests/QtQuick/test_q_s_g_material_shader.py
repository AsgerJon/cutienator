"""
TestQSGMaterialShader asks each function of QSGMaterialShader what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QSGMaterialShader

from tests.charon_test import CharonTest


class TestQSGMaterialShader(CharonTest):
  """The functions of QSGMaterialShader."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGMaterialShader()
    self.other = QSGMaterialShader()

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Flags QSGMaterialShader::flags() const
    self.assertAnswer(one.flags(), QSGMaterialShader.Flags(0))
    self.assertAnswer(other.flags(), QSGMaterialShader.Flags(0))

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QSGMaterialShader::setFlags(Flags flags)
    one.setFlags(QSGMaterialShader.Flags.UpdatesGraphicsPipelineState)
    self.assertAnswer(
        one.flags(), QSGMaterialShader.Flags.UpdatesGraphicsPipelineState)
    other.setFlags(QSGMaterialShader.Flags.UpdatesGraphicsPipelineState)
    self.assertAnswer(
        other.flags(), QSGMaterialShader.Flags.UpdatesGraphicsPipelineState)

  def test_made(self) -> None:
    """What a new QSGMaterialShader answers."""
    #  QSGMaterialShader::QSGMaterialShader()
    made = QSGMaterialShader()

class TestQSGMaterialShaderOfQt(TestQSGMaterialShader):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
