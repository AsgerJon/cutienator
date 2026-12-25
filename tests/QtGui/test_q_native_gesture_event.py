"""
TestQNativeGestureEvent asks each function of QNativeGestureEvent what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF, Qt
from cutienator.QtGui import QGuiApplication, QNativeGestureEvent
from cutienator.QtGui import QPointingDevice

from tests.charon_test import CharonTest


class TestQNativeGestureEvent(CharonTest):
  """The functions of QNativeGestureEvent."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QNativeGestureEvent answers."""
    #  QNativeGestureEvent::QNativeGestureEvent(Qt::NativeGestureType type,
    #      const QPointingDevice *dev, const QPointF &localPos, const QPointF
    #      &scenePos, const QPointF &globalPos, qreal value, quint64
    #      sequenceId, quint64 intArgument)
    dev5 = QPointingDevice()
    QNativeGestureEvent(
        Qt.NativeGestureType.EndNativeGesture,
        dev5,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        1.5,
        2,
        3)
    dev6 = QPointingDevice()
    QNativeGestureEvent(
        Qt.NativeGestureType.SwipeNativeGesture,
        dev6,
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QPointF(1.5, -2.0),
        0.25,
        3,
        5)
    #  QNativeGestureEvent::QNativeGestureEvent(Qt::NativeGestureType type,
    #      const QPointingDevice *dev, int fingerCount, const QPointF
    #      &localPos, const QPointF &scenePos, const QPointF &globalPos,
    #      qreal value, const QPointF &delta, quint64 sequenceId)
    dev7 = QPointingDevice()
    QNativeGestureEvent(
        Qt.NativeGestureType.EndNativeGesture,
        dev7,
        2,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        1.5,
        QPointF(1.5, -2.0),
        2)
    dev8 = QPointingDevice()
    QNativeGestureEvent(
        Qt.NativeGestureType.SwipeNativeGesture,
        dev8,
        3,
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        QPointF(1.5, -2.0),
        0.25,
        QPointF(-0.75, 3.25),
        3)
    dev9 = QPointingDevice()
    QNativeGestureEvent(
        Qt.NativeGestureType.EndNativeGesture,
        dev9,
        2,
        QPointF(1.5, -2.0),
        QPointF(-0.75, 3.25),
        QPointF(4.0, 0.5),
        1.5,
        QPointF(1.5, -2.0))
