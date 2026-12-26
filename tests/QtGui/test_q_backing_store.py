"""
TestQBackingStore asks each function of QBackingStore what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QBackingStore, QGuiApplication, QWindow

from tests.charon_test import CharonTest


class TestQBackingStore(CharonTest):
  """The functions of QBackingStore."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QBackingStore answers."""
    #  QBackingStore::QBackingStore(QWindow *window)
    window3 = QWindow()
    QBackingStore(window3)
    window4 = QWindow()
    QBackingStore(window4)
