"""
TestQGraphicsSceneEvent asks each function of QGraphicsSceneEvent what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent
from cutienator.QtWidgets import QApplication, QGraphicsSceneEvent, QWidget

from tests.charon_test import CharonTest


class TestQGraphicsSceneEvent(CharonTest):
  """The functions of QGraphicsSceneEvent."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsSceneEvent(QEvent.Type.Timer)
    self.other = QGraphicsSceneEvent(QEvent.Type.MaxUser)

  def test_widget(self) -> None:
    """What 'widget' answers."""
    one, other = self.one, self.other
    #  QWidget *QGraphicsSceneEvent::widget() const
    self.assertIsNone(one.widget())
    self.assertIsNone(other.widget())

  def test_timestamp(self) -> None:
    """What 'timestamp' answers."""
    one, other = self.one, self.other
    #  quint64 QGraphicsSceneEvent::timestamp() const
    self.assertAnswer(one.timestamp(), 0)
    self.assertAnswer(other.timestamp(), 0)

  def test_set_widget(self) -> None:
    """What 'setWidget' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneEvent::setWidget(QWidget *widget)
    widget = QWidget()
    one.setWidget(widget)
    widget2 = QWidget()
    other.setWidget(widget2)

  def test_set_timestamp(self) -> None:
    """What 'setTimestamp' answers."""
    one, other = self.one, self.other
    #  void QGraphicsSceneEvent::setTimestamp(quint64 ts)
    one.setTimestamp(2)
    self.assertAnswer(one.timestamp(), 2)
    other.setTimestamp(3)
    self.assertAnswer(other.timestamp(), 3)

  def test_made(self) -> None:
    """What a new QGraphicsSceneEvent answers."""
    #  QGraphicsSceneEvent::QGraphicsSceneEvent(Type type)
    made = QGraphicsSceneEvent(QEvent.Type.Timer)
    made = QGraphicsSceneEvent(QEvent.Type.MaxUser)
    self.assertAnswer(made.type(), QEvent.Type.MaxUser)

  def test_d_func(self) -> None:
    """What 'd_func' answers."""
    one, other = self.one, self.other
    #  QGraphicsSceneEventPrivate *QGraphicsSceneEvent::d_func()
    self.assertIsNotNone(one.d_func())
    self.assertIsNotNone(other.d_func())
