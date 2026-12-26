"""
TestQFocusEvent asks each function of QFocusEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, Qt
from cutienator.QtGui import QFocusEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQFocusEvent(CharonTest):
  """The functions of QFocusEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFocusEvent(
        QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    self.other = QFocusEvent(
        QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QFocusEvent *QFocusEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_got_focus(self) -> None:
    """What 'gotFocus' answers."""
    one, other = self.one, self.other
    #  bool QFocusEvent::gotFocus() const
    self.assertAnswer(one.gotFocus(), True)
    self.assertAnswer(other.gotFocus(), False)

  def test_lost_focus(self) -> None:
    """What 'lostFocus' answers."""
    one, other = self.one, self.other
    #  bool QFocusEvent::lostFocus() const
    self.assertAnswer(one.lostFocus(), False)
    self.assertAnswer(other.lostFocus(), True)

  def test_reason(self) -> None:
    """What 'reason' answers."""
    one, other = self.one, self.other
    #  Qt::FocusReason QFocusEvent::reason() const
    self.assertAnswer(one.reason(), Qt.FocusReason.MouseFocusReason)
    self.assertAnswer(other.reason(), Qt.FocusReason.TabFocusReason)

  def test_made(self) -> None:
    """What a new QFocusEvent answers."""
    one, other = self.one, self.other
    #  QFocusEvent::QFocusEvent(const QFocusEvent &a0)
    made = QFocusEvent(other)
    self.assertAnswer(made.gotFocus(), False)
    self.assertAnswer(made.lostFocus(), True)
    self.assertAnswer(made.reason(), Qt.FocusReason.TabFocusReason)
    self.assertAnswer(made.type(), QEvent.Type.FocusOut)
    made = QFocusEvent(one)
    #  QFocusEvent::QFocusEvent(Type type, Qt::FocusReason reason)
    made = QFocusEvent(QEvent.Type.Timer, Qt.FocusReason.TabFocusReason)
    self.assertAnswer(made.gotFocus(), False)
    self.assertAnswer(made.reason(), Qt.FocusReason.TabFocusReason)
    self.assertAnswer(made.type(), QEvent.Type.Timer)
    made = QFocusEvent(QEvent.Type.MaxUser, Qt.FocusReason.NoFocusReason)
    self.assertAnswer(made.gotFocus(), False)
    self.assertAnswer(made.reason(), Qt.FocusReason.NoFocusReason)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)
    made = QFocusEvent(QEvent.Type.Timer)
    self.assertAnswer(made.gotFocus(), False)
    self.assertAnswer(made.reason(), Qt.FocusReason.OtherFocusReason)
    self.assertAnswer(made.type(), QEvent.Type.Timer)

class TestQFocusEventOfQt(TestQFocusEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
