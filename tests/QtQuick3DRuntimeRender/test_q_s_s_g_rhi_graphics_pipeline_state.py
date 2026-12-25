"""
TestQSSGRhiGraphicsPipelineState asks each function of
QSSGRhiGraphicsPipelineState what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick3DRuntimeRender import QSSGRhiGraphicsPipelineState

from tests.charon_test import CharonTest


class TestQSSGRhiGraphicsPipelineState(CharonTest):
  """The functions of QSSGRhiGraphicsPipelineState."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSSGRhiGraphicsPipelineState()
    self.other = QSSGRhiGraphicsPipelineState()

  def test_made(self) -> None:
    """What a new QSSGRhiGraphicsPipelineState answers."""
    one, other = self.one, self.other
    #  QSSGRhiGraphicsPipelineState::QSSGRhiGraphicsPipelineState()
    made = QSSGRhiGraphicsPipelineState()
    #  QSSGRhiGraphicsPipelineState::QSSGRhiGraphicsPipelineState(const
    #      QSSGRhiGraphicsPipelineState &other)
    made = QSSGRhiGraphicsPipelineState(other)
    made = QSSGRhiGraphicsPipelineState(one)
