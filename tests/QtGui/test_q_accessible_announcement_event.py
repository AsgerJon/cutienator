"""
TestQAccessibleAnnouncementEvent asks each function of
QAccessibleAnnouncementEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QAccessibleAnnouncementEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQAccessibleAnnouncementEvent(CharonTest):
  """The functions of QAccessibleAnnouncementEvent."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QAccessibleAnnouncementEvent answers."""
    #  QAccessibleAnnouncementEvent::QAccessibleAnnouncementEvent(QObject
    #      *object, const QString &message)
    object3 = QObject()
    QAccessibleAnnouncementEvent(object3, 'Hello World')
    object4 = QObject()
    QAccessibleAnnouncementEvent(object4, 'abcdefgh')
