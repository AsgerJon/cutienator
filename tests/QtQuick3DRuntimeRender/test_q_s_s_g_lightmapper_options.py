"""
TestQSSGLightmapperOptions asks each function of QSSGLightmapperOptions what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick3DRuntimeRender import QSSGLightmapperOptions

from tests.charon_test import CharonTest


class TestQSSGLightmapperOptions(CharonTest):
  """The functions of QSSGLightmapperOptions."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSSGLightmapperOptions()
    self.other = QSSGLightmapperOptions()

  def test_made(self) -> None:
    """What a new QSSGLightmapperOptions answers."""
    one, other = self.one, self.other
    #  QSSGLightmapperOptions::QSSGLightmapperOptions()
    made = QSSGLightmapperOptions()
    #  QSSGLightmapperOptions::QSSGLightmapperOptions(const
    #      QSSGLightmapperOptions &other)
    made = QSSGLightmapperOptions(other)
    made = QSSGLightmapperOptions(one)
