"""
TestQQuick3DExtensionHelpers asks each function of QQuick3DExtensionHelpers
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick3D import QQuick3DExtensionHelpers

from tests.charon_test import CharonTest


class TestQQuick3DExtensionHelpers(CharonTest):
  """The functions of QQuick3DExtensionHelpers."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuick3DExtensionHelpers()
    self.other = QQuick3DExtensionHelpers()

  def test_made(self) -> None:
    """What a new QQuick3DExtensionHelpers answers."""
    #  QQuick3DExtensionHelpers::QQuick3DExtensionHelpers()
    made = QQuick3DExtensionHelpers()
