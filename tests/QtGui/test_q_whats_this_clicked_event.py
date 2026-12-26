"""
TestQWhatsThisClickedEvent asks each function of QWhatsThisClickedEvent what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QWhatsThisClickedEvent

from tests.charon_test import CharonTest


class TestQWhatsThisClickedEvent(CharonTest):
  """The functions of QWhatsThisClickedEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWhatsThisClickedEvent('Hello World')
    self.other = QWhatsThisClickedEvent('abcdefgh')

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QWhatsThisClickedEvent *QWhatsThisClickedEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_href(self) -> None:
    """What 'href' answers."""
    one, other = self.one, self.other
    #  QString QWhatsThisClickedEvent::href() const
    self.assertAnswer(one.href(), 'Hello World')
    self.assertAnswer(other.href(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QWhatsThisClickedEvent answers."""
    one, other = self.one, self.other
    #  QWhatsThisClickedEvent::QWhatsThisClickedEvent(const
    #      QWhatsThisClickedEvent &a0)
    made = QWhatsThisClickedEvent(other)
    self.assertAnswer(made.href(), 'abcdefgh')
    made = QWhatsThisClickedEvent(one)
    #  QWhatsThisClickedEvent::QWhatsThisClickedEvent(const QString &href)
    made = QWhatsThisClickedEvent('Hello World')
    made = QWhatsThisClickedEvent('abcdefgh')
    self.assertAnswer(made.href(), 'abcdefgh')

class TestQWhatsThisClickedEventOfQt(TestQWhatsThisClickedEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
