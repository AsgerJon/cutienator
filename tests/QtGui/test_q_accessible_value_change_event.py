"""
TestQAccessibleValueChangeEvent asks each function of
QAccessibleValueChangeEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QVariant
from cutienator.QtGui import QAccessibleValueChangeEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQAccessibleValueChangeEvent(CharonTest):
  """The functions of QAccessibleValueChangeEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccessibleValueChangeEvent(QObject(), QVariant(5))
    self.other = QAccessibleValueChangeEvent(QObject(), QVariant('12'))

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QVariant QAccessibleValueChangeEvent::value() const
    self.assertAnswer(one.value(), QVariant(5))
    self.assertAnswer(other.value(), QVariant('12'))

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QAccessibleValueChangeEvent::setValue(const QVariant &val)
    one.setValue(QVariant(5))
    other.setValue(QVariant('12'))

  def test_made(self) -> None:
    """What a new QAccessibleValueChangeEvent answers."""
    #  QAccessibleValueChangeEvent::QAccessibleValueChangeEvent(QObject *obj,
    #      const QVariant &val)
    obj3 = QObject()
    made = QAccessibleValueChangeEvent(obj3, QVariant(5))
    obj4 = QObject()
    made = QAccessibleValueChangeEvent(obj4, QVariant('12'))
    self.assertAnswer(made.value(), QVariant('12'))
