"""
TestQEvent asks each function of QEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent

from tests.charon_test import CharonTest


class TestQEvent(CharonTest):
  """The functions of QEvent."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QEvent(QEvent.Type.Timer)
    self.other = QEvent(QEvent.Type.MaxUser)

  def test_register_event_type(self) -> None:
    """What 'registerEventType' answers."""
    #  int QEvent::registerEventType(int hint)
    self.assertAnswer(QEvent.registerEventType(2), 65535)
    self.assertAnswer(QEvent.registerEventType(3), 65534)
    self.assertAnswer(QEvent.registerEventType(), 65533)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QEvent::type() const
    self.assertAnswer(one.type(), QEvent.Type.Timer)
    self.assertAnswer(other.type(), QEvent.Type.MaxUser)

  def test_spontaneous(self) -> None:
    """What 'spontaneous' answers."""
    one, other = self.one, self.other
    #  bool QEvent::spontaneous() const
    self.assertAnswer(one.spontaneous(), False)
    self.assertAnswer(other.spontaneous(), False)

  def test_is_accepted(self) -> None:
    """What 'isAccepted' answers."""
    one, other = self.one, self.other
    #  bool QEvent::isAccepted() const
    self.assertAnswer(one.isAccepted(), True)
    self.assertAnswer(other.isAccepted(), True)

  def test_is_input_event(self) -> None:
    """What 'isInputEvent' answers."""
    one, other = self.one, self.other
    #  bool QEvent::isInputEvent() const
    self.assertAnswer(one.isInputEvent(), False)
    self.assertAnswer(other.isInputEvent(), False)

  def test_is_pointer_event(self) -> None:
    """What 'isPointerEvent' answers."""
    one, other = self.one, self.other
    #  bool QEvent::isPointerEvent() const
    self.assertAnswer(one.isPointerEvent(), False)
    self.assertAnswer(other.isPointerEvent(), False)

  def test_is_single_point_event(self) -> None:
    """What 'isSinglePointEvent' answers."""
    one, other = self.one, self.other
    #  bool QEvent::isSinglePointEvent() const
    self.assertAnswer(one.isSinglePointEvent(), False)
    self.assertAnswer(other.isSinglePointEvent(), False)

  def test_set_accepted(self) -> None:
    """What 'setAccepted' answers."""
    one, other = self.one, self.other
    #  void QEvent::setAccepted(bool accepted)
    one.setAccepted(True)
    other.setAccepted(False)
    self.assertAnswer(other.isAccepted(), False)

  def test_made(self) -> None:
    """What a new QEvent answers."""
    #  QEvent::QEvent(Type type)
    made = QEvent(QEvent.Type.Timer)
    made = QEvent(QEvent.Type.MaxUser)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)

  def test_accept(self) -> None:
    """What 'accept' answers."""
    one, other = self.one, self.other
    #  void QEvent::accept()
    one.accept()
    other.accept()

  def test_ignore(self) -> None:
    """What 'ignore' answers."""
    one, other = self.one, self.other
    #  void QEvent::ignore()
    one.ignore()
    self.assertAnswer(one.isAccepted(), False)
    other.ignore()
    self.assertAnswer(other.isAccepted(), False)
