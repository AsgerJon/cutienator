"""
TestQPlatformCursor asks each function of QPlatformCursor what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QPlatformCursor

from tests.charon_test import CharonTest


class TestQPlatformCursor(CharonTest):
  """The functions of QPlatformCursor."""

  __needed_application__ = QGuiApplication


  def test_capabilities(self) -> None:
    """What 'capabilities' answers."""
    #  QPlatformCursor::Capabilities QPlatformCursor::capabilities()
    self.assertAnswer(
        QPlatformCursor.capabilities(), QPlatformCursor.Capabilities(0))
