"""
TestQChildEvent asks each function of QChildEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QChildEvent, QEvent, QObject

from tests.charon_test import CharonTest


class TestQChildEvent(CharonTest):
  """The functions of QChildEvent."""


  def test_made(self) -> None:
    """What a new QChildEvent answers."""
    #  QChildEvent::QChildEvent(Type type, QObject *child)
    child3 = QObject()
    QChildEvent(QEvent.Type.Timer, child3)
    child4 = QObject()
    QChildEvent(QEvent.Type.MaxUser, child4)
