"""
TestQGraphicsSceneResizeEvent asks each function of QGraphicsSceneResizeEvent
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSizeF
from cutienator.QtWidgets import QApplication, QGraphicsSceneResizeEvent

from tests.charon_test import CharonTest


class TestQGraphicsSceneResizeEvent(CharonTest):
  """The functions of QGraphicsSceneResizeEvent."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsSceneResizeEvent()
    self.other = QGraphicsSceneResizeEvent()

  def test_old_size(self) -> None:
    """What 'oldSize' answers."""
    one, other = self.one, self.other
    #  QSizeF QGraphicsSceneResizeEvent::oldSize() const
    self.assertAnswer(one.oldSize(), QSizeF(-1.0, -1.0))
    self.assertAnswer(other.oldSize(), QSizeF(-1.0, -1.0))

  def test_new_size(self) -> None:
    """What 'newSize' answers."""
    one, other = self.one, self.other
    #  QSizeF QGraphicsSceneResizeEvent::newSize() const
    self.assertAnswer(one.newSize(), QSizeF(-1.0, -1.0))
    self.assertAnswer(other.newSize(), QSizeF(-1.0, -1.0))

  def test_set_old_size(self) -> None:
    """What 'setOldSize' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneResizeEvent::setOldSize(const QSizeF &size)
    one.setOldSize(QSizeF(2.5, 4.0))
    self.assertAnswer(one.oldSize(), QSizeF(2.5, 4.0))
    other.setOldSize(QSizeF(6.25, 1.5))
    self.assertAnswer(other.oldSize(), QSizeF(6.25, 1.5))

  def test_set_new_size(self) -> None:
    """What 'setNewSize' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneResizeEvent::setNewSize(const QSizeF &size)
    one.setNewSize(QSizeF(2.5, 4.0))
    self.assertAnswer(one.newSize(), QSizeF(2.5, 4.0))
    other.setNewSize(QSizeF(6.25, 1.5))
    self.assertAnswer(other.newSize(), QSizeF(6.25, 1.5))

  def test_made(self) -> None:
    """What a new QGraphicsSceneResizeEvent answers."""
    #  QGraphicsSceneResizeEvent::QGraphicsSceneResizeEvent()
    made = QGraphicsSceneResizeEvent()
