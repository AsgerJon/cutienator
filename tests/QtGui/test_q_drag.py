"""
TestQDrag asks each function of QDrag what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QDrag, QGuiApplication

from tests.charon_test import CharonTest


class TestQDrag(CharonTest):
  """The functions of QDrag."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QDrag answers."""
    #  QDrag::QDrag(QObject *dragSource)
    dragSource3 = QObject()
    QDrag(dragSource3)
    dragSource4 = QObject()
    QDrag(dragSource4)
