"""
TestQStatusTipEvent asks each function of QStatusTipEvent what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QStatusTipEvent

from tests.charon_test import CharonTest


class TestQStatusTipEvent(CharonTest):
  """The functions of QStatusTipEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStatusTipEvent('Hello World')
    self.other = QStatusTipEvent('Hello World')

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QStatusTipEvent *QStatusTipEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_tip(self) -> None:
    """What 'tip' answers."""
    one, other = self.one, self.other
    #  QString QStatusTipEvent::tip() const
    self.assertAnswer(one.tip(), 'Hello World')
    self.assertAnswer(other.tip(), 'Hello World')

  def test_made(self) -> None:
    """What a new QStatusTipEvent answers."""
    one, other = self.one, self.other
    #  QStatusTipEvent::QStatusTipEvent(const QStatusTipEvent &a0)
    made = QStatusTipEvent(other)
    made = QStatusTipEvent(one)
    #  QStatusTipEvent::QStatusTipEvent(const QString &tip)
    made = QStatusTipEvent('Hello World')
    made = QStatusTipEvent('abcdefgh')
    self.assertAnswer(made.tip(), 'abcdefgh')

class TestQStatusTipEventOfQt(TestQStatusTipEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
