"""
TestQPainterStateGuard asks each function of QPainterStateGuard what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QPainter, QPainterStateGuard
from cutienator.QtGui import QPixmap

from tests.charon_test import CharonTest


class TestQPainterStateGuard(CharonTest):
  """The functions of QPainterStateGuard."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QPainterStateGuard answers."""
    #  QPainterStateGuard::QPainterStateGuard(QPainter *painter, InitialState
    #      state)
    painter3 = QPainter(QPixmap(40, 30))
    QPainterStateGuard(painter3, QPainterStateGuard.InitialState.NoSave)
    painter4 = QPainter(QPixmap(40, 30))
    QPainterStateGuard(painter4, QPainterStateGuard.InitialState.NoSave)
    painter5 = QPainter(QPixmap(40, 30))
    QPainterStateGuard(painter5)
