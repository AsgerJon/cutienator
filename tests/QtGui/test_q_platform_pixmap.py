"""
TestQPlatformPixmap asks each function of QPlatformPixmap what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QPlatformPixmap

from tests.charon_test import CharonTest


class TestQPlatformPixmap(CharonTest):
  """The functions of QPlatformPixmap."""

  __needed_application__ = QGuiApplication


  def test_create(self) -> None:
    """What 'create' answers."""
    #  QPlatformPixmap *QPlatformPixmap::create(int w, int h, PixelType type)
    self.assertIsNotNone(
        QPlatformPixmap.create(2, 3, QPlatformPixmap.PixelType.BitmapType))
    self.assertIsNotNone(
        QPlatformPixmap.create(3, 5, QPlatformPixmap.PixelType.BitmapType))
