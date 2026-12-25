"""
TestQDragMoveEvent asks each function of QDragMoveEvent what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QMimeData, QPoint, QPointF, Qt
from cutienator.QtGui import QDragMoveEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQDragMoveEvent(CharonTest):
  """The functions of QDragMoveEvent."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QDragMoveEvent answers."""
    #  QDragMoveEvent::QDragMoveEvent(const QPoint &pos, Qt::DropActions
    #      actions, const QMimeData *data, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers, Type type)
    data5 = QMimeData()
    QDragMoveEvent(
        QPoint(3, -4),
        Qt.DropActions.CopyAction,
        data5,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier,
        QEvent.Type.Timer)
    data7 = QMimeData()
    QDragMoveEvent(
        QPoint(3, -4),
        Qt.DropActions.CopyAction,
        data7,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier)
    #  QDragMoveEvent::QDragMoveEvent(QPointF pos, Qt::DropActions actions,
    #      const QMimeData *data, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers, Type type)
    data8 = QMimeData()
    QDragMoveEvent(
        QPointF(1.5, -2.0),
        Qt.DropActions.CopyAction,
        data8,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier,
        QEvent.Type.Timer)
    data10 = QMimeData()
    QDragMoveEvent(
        QPointF(1.5, -2.0),
        Qt.DropActions.CopyAction,
        data10,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier)
