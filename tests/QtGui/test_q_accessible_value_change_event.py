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


  def test_made(self) -> None:
    """What a new QAccessibleValueChangeEvent answers."""
    #  QAccessibleValueChangeEvent::QAccessibleValueChangeEvent(QObject *obj,
    #      const QVariant &val)
    obj3 = QObject()
    QAccessibleValueChangeEvent(obj3, QVariant(5))
    obj4 = QObject()
    QAccessibleValueChangeEvent(obj4, QVariant('12'))
