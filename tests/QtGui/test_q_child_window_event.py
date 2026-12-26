"""
TestQChildWindowEvent asks each function of QChildWindowEvent what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent
from cutienator.QtGui import QChildWindowEvent, QGuiApplication, QWindow

from tests.charon_test import CharonTest


class TestQChildWindowEvent(CharonTest):
  """The functions of QChildWindowEvent."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QChildWindowEvent answers."""
    #  QChildWindowEvent::QChildWindowEvent(Type type, QWindow *childWindow)
    childWindow3 = QWindow()
    QChildWindowEvent(QEvent.Type.Timer, childWindow3)
    childWindow4 = QWindow()
    QChildWindowEvent(QEvent.Type.MaxUser, childWindow4)
