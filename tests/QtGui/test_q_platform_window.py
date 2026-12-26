"""
TestQPlatformWindow asks each function of QPlatformWindow what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRectF
from cutienator.QtGui import QGuiApplication, QPlatformWindow, QWindow

from tests.charon_test import CharonTest


class TestQPlatformWindow(CharonTest):
  """The functions of QPlatformWindow."""

  __needed_application__ = QGuiApplication


  def test_closest_acceptable_geometry(self) -> None:
    """What 'closestAcceptableGeometry' answers."""
    #  QRectF QPlatformWindow::closestAcceptableGeometry(const QWindow *w,
    #      const QRectF &nativeRect)
    w = QWindow()
    self.assertAnswer(
        QPlatformWindow.closestAcceptableGeometry(
            w, QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(1.5, 2.0, 40.0, 30.5))
    w2 = QWindow()
    self.assertAnswer(
        QPlatformWindow.closestAcceptableGeometry(
            w2, QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 25.0, 15.0))
