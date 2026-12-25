"""
TestQDragEnterEvent asks each function of QDragEnterEvent what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMimeData, QPoint, QPointF, Qt
from cutienator.QtGui import QDragEnterEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQDragEnterEvent(CharonTest):
  """The functions of QDragEnterEvent."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QDragEnterEvent answers."""
    #  QDragEnterEvent::QDragEnterEvent(const QPoint &pos, Qt::DropActions
    #      actions, const QMimeData *data, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers)
    data5 = QMimeData()
    QDragEnterEvent(
        QPoint(3, -4),
        Qt.DropActions.CopyAction,
        data5,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier)
    #  QDragEnterEvent::QDragEnterEvent(QPointF pos, Qt::DropActions actions,
    #      const QMimeData *data, Qt::MouseButtons buttons,
    #      Qt::KeyboardModifiers modifiers)
    data7 = QMimeData()
    QDragEnterEvent(
        QPointF(1.5, -2.0),
        Qt.DropActions.CopyAction,
        data7,
        Qt.MouseButtons.LeftButton,
        Qt.KeyboardModifiers.ShiftModifier)
