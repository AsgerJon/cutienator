"""
TestQAccessibleEvent asks each function of QAccessibleEvent what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QAccessible, QAccessibleEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQAccessibleEvent(CharonTest):
  """The functions of QAccessibleEvent."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QAccessibleEvent answers."""
    #  QAccessibleEvent::QAccessibleEvent(QObject *obj, QAccessible::Event
    #      typ)
    obj3 = QObject()
    QAccessibleEvent(obj3, QAccessible.Event.SoundPlayed)
    obj4 = QObject()
    QAccessibleEvent(obj4, QAccessible.Event.InvalidEvent)
