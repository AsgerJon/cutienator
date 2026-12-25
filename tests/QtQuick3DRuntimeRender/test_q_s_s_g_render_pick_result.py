"""
TestQSSGRenderPickResult asks each function of QSSGRenderPickResult what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick3DRuntimeRender import QSSGRenderPickResult

from tests.charon_test import CharonTest


class TestQSSGRenderPickResult(CharonTest):
  """The functions of QSSGRenderPickResult."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSSGRenderPickResult()
    self.other = QSSGRenderPickResult()

  def test_made(self) -> None:
    """What a new QSSGRenderPickResult answers."""
    one, other = self.one, self.other
    #  QSSGRenderPickResult::QSSGRenderPickResult()
    made = QSSGRenderPickResult()
    #  QSSGRenderPickResult::QSSGRenderPickResult(const QSSGRenderPickResult
    #      &other)
    made = QSSGRenderPickResult(other)
    made = QSSGRenderPickResult(one)
