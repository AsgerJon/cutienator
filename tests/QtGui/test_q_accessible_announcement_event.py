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
from cutienator.QtGui import QAccessible, QAccessibleAnnouncementEvent
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAccessibleAnnouncementEvent(CharonTest):
  """The functions of QAccessibleAnnouncementEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccessibleAnnouncementEvent(QObject(), 'Hello World')
    self.other = QAccessibleAnnouncementEvent(QObject(), 'abcdefgh')

  def test_message(self) -> None:
    """What 'message' answers."""
    one, other = self.one, self.other
    #  QString QAccessibleAnnouncementEvent::message() const
    self.assertAnswer(one.message(), 'Hello World')
    self.assertAnswer(other.message(), 'abcdefgh')

  def test_politeness(self) -> None:
    """What 'politeness' answers."""
    one, other = self.one, self.other
    #  QAccessible::AnnouncementPoliteness
    #      QAccessibleAnnouncementEvent::politeness() const
    self.assertAnswer(
        one.politeness(), QAccessible.AnnouncementPoliteness.Polite)
    self.assertAnswer(
        other.politeness(), QAccessible.AnnouncementPoliteness.Polite)

  def test_set_politeness(self) -> None:
    """What 'setPoliteness' answers."""
    one, other = self.one, self.other
    #  void QAccessibleAnnouncementEvent::setPoliteness(QAccessible::Announce
    #      mentPoliteness politeness)
    one.setPoliteness(QAccessible.AnnouncementPoliteness.Assertive)
    self.assertAnswer(
        one.politeness(), QAccessible.AnnouncementPoliteness.Assertive)
    other.setPoliteness(QAccessible.AnnouncementPoliteness.Assertive)
    self.assertAnswer(
        other.politeness(), QAccessible.AnnouncementPoliteness.Assertive)

  def test_made(self) -> None:
    """What a new QAccessibleAnnouncementEvent answers."""
    #  QAccessibleAnnouncementEvent::QAccessibleAnnouncementEvent(QObject
    #      *object, const QString &message)
    object3 = QObject()
    made = QAccessibleAnnouncementEvent(object3, 'Hello World')
    object4 = QObject()
    made = QAccessibleAnnouncementEvent(object4, 'abcdefgh')
    self.assertAnswer(made.message(), 'abcdefgh')
