"""
TestQApplicationStateChangeEvent asks each function of
QApplicationStateChangeEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtGui import QApplicationStateChangeEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQApplicationStateChangeEvent(CharonTest):
  """The functions of QApplicationStateChangeEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QApplicationStateChangeEvent(
        Qt.ApplicationState.ApplicationHidden)
    self.other = QApplicationStateChangeEvent(
        Qt.ApplicationState.ApplicationActive)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QApplicationStateChangeEvent *QApplicationStateChangeEvent::clone()
    #      const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_application_state(self) -> None:
    """What 'applicationState' answers."""
    one, other = self.one, self.other
    #  Qt::ApplicationState QApplicationStateChangeEvent::applicationState()
    #      const
    self.assertAnswer(
        one.applicationState(), Qt.ApplicationState.ApplicationHidden)
    self.assertAnswer(
        other.applicationState(), Qt.ApplicationState.ApplicationActive)

  def test_made(self) -> None:
    """What a new QApplicationStateChangeEvent answers."""
    one, other = self.one, self.other
    #  QApplicationStateChangeEvent::QApplicationStateChangeEvent(const
    #      QApplicationStateChangeEvent &a0)
    made = QApplicationStateChangeEvent(other)
    self.assertAnswer(
        made.applicationState(), Qt.ApplicationState.ApplicationActive)
    made = QApplicationStateChangeEvent(one)
    #  QApplicationStateChangeEvent::QApplicationStateChangeEvent(Qt::Applica
    #      tionState state)
    made = QApplicationStateChangeEvent(
        Qt.ApplicationState.ApplicationHidden)
    made = QApplicationStateChangeEvent(
        Qt.ApplicationState.ApplicationActive)
    self.assertAnswer(
        made.applicationState(), Qt.ApplicationState.ApplicationActive)

class TestQApplicationStateChangeEventOfQt(TestQApplicationStateChangeEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
