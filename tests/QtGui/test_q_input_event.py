"""
TestQInputEvent asks each function of QInputEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, Qt
from cutienator.QtGui import QGuiApplication, QInputDevice, QInputEvent

from tests.charon_test import CharonTest


class TestQInputEvent(CharonTest):
  """The functions of QInputEvent."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QInputEvent answers."""
    #  QInputEvent::QInputEvent(Type type, const QInputDevice *m_dev,
    #      Qt::KeyboardModifiers modifiers)
    m_dev3 = QInputDevice()
    QInputEvent(
        QEvent.Type.Timer, m_dev3, Qt.KeyboardModifiers.ShiftModifier)
    m_dev5 = QInputDevice()
    QInputEvent(QEvent.Type.Timer, m_dev5)
