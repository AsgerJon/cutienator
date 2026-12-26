"""
TestQInputMethodQueryEvent asks each function of QInputMethodQueryEvent what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant, Qt
from cutienator.QtGui import QGuiApplication, QInputMethodQueryEvent

from tests.charon_test import CharonTest


class TestQInputMethodQueryEvent(CharonTest):
  """The functions of QInputMethodQueryEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QInputMethodQueryEvent(Qt.InputMethodQueries.ImEnabled)
    self.other = QInputMethodQueryEvent(Qt.InputMethodQueries.ImQueryAll)

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QInputMethodQueryEvent *QInputMethodQueryEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_queries(self) -> None:
    """What 'queries' answers."""
    one, other = self.one, self.other
    #  Qt::InputMethodQueries QInputMethodQueryEvent::queries() const
    self.assertAnswer(one.queries(), Qt.InputMethodQueries.ImEnabled)
    self.assertAnswer(other.queries(), Qt.InputMethodQueries.ImQueryAll)

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QInputMethodQueryEvent::value(Qt::InputMethodQuery query)
    #      const
    self.assertAnswer(one.value(Qt.InputMethodQuery.ImEnabled), QVariant())
    self.assertAnswer(
        other.value(Qt.InputMethodQuery.ImQueryAll), QVariant())

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QInputMethodQueryEvent::setValue(Qt::InputMethodQuery query,
    #      const QVariant &value)
    one.setValue(Qt.InputMethodQuery.ImEnabled, QVariant(5))
    other.setValue(Qt.InputMethodQuery.ImQueryAll, QVariant('12'))

  def test_made(self) -> None:
    """What a new QInputMethodQueryEvent answers."""
    one, other = self.one, self.other
    #  QInputMethodQueryEvent::QInputMethodQueryEvent(const
    #      QInputMethodQueryEvent &a0)
    made = QInputMethodQueryEvent(other)
    self.assertAnswer(made.queries(), Qt.InputMethodQueries.ImQueryAll)
    made = QInputMethodQueryEvent(one)
    #  QInputMethodQueryEvent::QInputMethodQueryEvent(Qt::InputMethodQueries
    #      queries)
    made = QInputMethodQueryEvent(Qt.InputMethodQueries.ImEnabled)
    made = QInputMethodQueryEvent(Qt.InputMethodQueries.ImQueryAll)
    self.assertAnswer(made.queries(), Qt.InputMethodQueries.ImQueryAll)

class TestQInputMethodQueryEventOfQt(TestQInputMethodQueryEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
