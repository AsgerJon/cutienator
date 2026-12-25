"""
TestQQuickStyle asks each function of QQuickStyle what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuickControls2 import QQuickStyle

from tests.charon_test import CharonTest


class TestQQuickStyle(CharonTest):
  """The functions of QQuickStyle."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuickStyle()
    self.other = QQuickStyle()

  def test_name(self) -> None:
    """What 'name' answers."""
    #  QString QQuickStyle::name()
    self.assertAnswer(QQuickStyle.name(), 'Fusion')

  def test_made(self) -> None:
    """What a new QQuickStyle answers."""
    one, other = self.one, self.other
    #  QQuickStyle::QQuickStyle()
    made = QQuickStyle()
    #  QQuickStyle::QQuickStyle(const QQuickStyle &other)
    made = QQuickStyle(other)
    made = QQuickStyle(one)
