"""
TestQActionEvent asks each function of QActionEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QAction, QActionEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQActionEvent(CharonTest):
  """The functions of QActionEvent."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QActionEvent answers."""
    #  QActionEvent::QActionEvent(int type, QAction *action, QAction *before)
    action3 = QAction('Hello World')
    before = QAction('Hello World')
    QActionEvent(2, action3, before)
    action4 = QAction('abcdefgh')
    before2 = QAction('abcdefgh')
    QActionEvent(3, action4, before2)
    action5 = QAction('Hello World')
    QActionEvent(2, action5)
