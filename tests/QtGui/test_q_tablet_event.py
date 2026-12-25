"""
TestQTabletEvent asks each function of QTabletEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPointF, Qt
from cutienator.QtGui import QGuiApplication, QPointingDevice, QTabletEvent

from tests.charon_test import CharonTest


class TestQTabletEvent(CharonTest):
  """The functions of QTabletEvent."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QTabletEvent answers."""
    #  QTabletEvent::QTabletEvent(Type t, const QPointingDevice *device,
    #      const QPointF &pos, const QPointF &globalPos, qreal pressure,
    #      float xTilt, float yTilt, float tangentialPressure, qreal
    #      rotation, float z, Qt::KeyboardModifiers keyState, Qt::MouseButton
    #      button, Qt::MouseButtons buttons)
    device3 = QPointingDevice()
    QTabletEvent(
        QEvent.Type.Timer,
        device3,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        1.5,
        1.5,
        0.25,
        3.0,
        0.25,
        -2.5,
        Qt.KeyboardModifiers.ShiftModifier,
        Qt.MouseButton.LeftButton,
        Qt.MouseButtons.LeftButton)
