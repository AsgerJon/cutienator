"""
TestQRasterWindow asks each function of QRasterWindow what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QRasterWindow, QWindow

from tests.charon_test import CharonTest


class TestQRasterWindow(CharonTest):
  """The functions of QRasterWindow."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QRasterWindow answers."""
    #  QRasterWindow::QRasterWindow(QWindow *parent)
    parent = QWindow()
    QRasterWindow(parent)
    parent2 = QWindow()
    QRasterWindow(parent2)
