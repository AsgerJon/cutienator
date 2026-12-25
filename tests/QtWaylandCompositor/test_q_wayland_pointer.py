"""
TestQWaylandPointer asks each function of QWaylandPointer what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandPointer

from tests.charon_test import CharonTest


class TestQWaylandPointer(CharonTest):
  """The functions of QWaylandPointer."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandPointer::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandPointer.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandPointer.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandPointer.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandPointer.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_to_wayland_button(self) -> None:
    """What 'toWaylandButton' answers."""
    #  uint32_t QWaylandPointer::toWaylandButton(Qt::MouseButton button)
    self.assertAnswer(
        QWaylandPointer.toWaylandButton(Qt.MouseButton.LeftButton), 272)
    self.assertAnswer(
        QWaylandPointer.toWaylandButton(Qt.MouseButton.MouseButtonMask), 287)
