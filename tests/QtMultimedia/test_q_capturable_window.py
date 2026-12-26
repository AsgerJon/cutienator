"""
TestQCapturableWindow asks each function of QCapturableWindow what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QWindow
from cutienator.QtMultimedia import QCapturableWindow

from tests.charon_test import CharonTest


class TestQCapturableWindow(CharonTest):
  """The functions of QCapturableWindow."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QCapturableWindow answers."""
    #  QCapturableWindow::QCapturableWindow(QWindow *window)
    window3 = QWindow()
    QCapturableWindow(window3)
    window4 = QWindow()
    QCapturableWindow(window4)
