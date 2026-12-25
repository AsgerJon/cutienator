"""
TestQDropEvent asks each function of QDropEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QMimeData, QPointF, Qt
from cutienator.QtGui import QDropEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQDropEvent(CharonTest):
  """The functions of QDropEvent."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QDropEvent answers."""
    #  QDropEvent::QDropEvent(const QPointF &pos, Qt::DropActions actions,
    #      const QMimeData *data, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers, Type type)
    data3 = QMimeData()
    QDropEvent(
        QPointF(1.5, -2.0),
        Qt.DropActions.CopyAction,
        data3,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier,
        QEvent.Type.Timer)
    data5 = QMimeData()
    QDropEvent(
        QPointF(1.5, -2.0),
        Qt.DropActions.CopyAction,
        data5,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier)
