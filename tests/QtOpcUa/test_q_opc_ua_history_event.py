"""
TestQOpcUaHistoryEvent asks each function of QOpcUaHistoryEvent what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QVariant
from cutienator.QtOpcUa import QOpcUa, QOpcUaHistoryEvent

from tests.charon_test import CharonTest


class TestQOpcUaHistoryEvent(CharonTest):
  """The functions of QOpcUaHistoryEvent."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaHistoryEvent('Hello World')
    self.other = QOpcUaHistoryEvent()

  def test_status_code(self) -> None:
    """What 'statusCode' answers."""
    one, other = self.one, self.other
    #  QOpcUa::UaStatusCode QOpcUaHistoryEvent::statusCode() const
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Good)
    self.assertAnswer(other.statusCode(), QOpcUa.UaStatusCode.Good)

  def test_events(self) -> None:
    """What 'events' answers."""
    one, other = self.one, self.other
    #  QList<QVariantList> QOpcUaHistoryEvent::events() const
    self.assertAnswer(one.events(), QList[QList[QVariant]]([]))
    self.assertAnswer(other.events(), QList[QList[QVariant]]([]))

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QOpcUaHistoryEvent::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_node_id(self) -> None:
    """What 'nodeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaHistoryEvent::nodeId() const
    self.assertAnswer(one.nodeId(), 'Hello World')
    self.assertAnswer(other.nodeId(), '')

  def test_set_status_code(self) -> None:
    """What 'setStatusCode' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryEvent::setStatusCode(QOpcUa::UaStatusCode
    #      statusCode)
    one.setStatusCode(QOpcUa.UaStatusCode.Uncertain)
    self.assertAnswer(one.statusCode(), QOpcUa.UaStatusCode.Uncertain)
    other.setStatusCode(QOpcUa.UaStatusCode.BadDataSetIdInvalid)
    self.assertAnswer(
        other.statusCode(), QOpcUa.UaStatusCode.BadDataSetIdInvalid)

  def test_set_node_id(self) -> None:
    """What 'setNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryEvent::setNodeId(const QString &nodeId)
    one.setNodeId('Hello World')
    other.setNodeId('abcdefgh')
    self.assertAnswer(other.nodeId(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaHistoryEvent &lhs, const
    #      QOpcUaHistoryEvent &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaHistoryEvent('Hello World'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaHistoryEvent &lhs, const
    #      QOpcUaHistoryEvent &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaHistoryEvent('Hello World'), True)

  def test_made(self) -> None:
    """What a new QOpcUaHistoryEvent answers."""
    one, other = self.one, self.other
    #  QOpcUaHistoryEvent::QOpcUaHistoryEvent()
    made = QOpcUaHistoryEvent()
    self.assertAnswer(made.nodeId(), '')
    #  QOpcUaHistoryEvent::QOpcUaHistoryEvent(const QString &nodeId)
    made = QOpcUaHistoryEvent('Hello World')
    made = QOpcUaHistoryEvent('abcdefgh')
    self.assertAnswer(made.nodeId(), 'abcdefgh')
    #  QOpcUaHistoryEvent::QOpcUaHistoryEvent(const QOpcUaHistoryEvent
    #      &other)
    made = QOpcUaHistoryEvent(other)
    self.assertAnswer(made.nodeId(), '')
    made = QOpcUaHistoryEvent(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryEvent::swap(QOpcUaHistoryEvent &other)
    one.swap(other)
    self.assertAnswer(one.nodeId(), '')
    other.swap(one)

  def test_add_event(self) -> None:
    """What 'addEvent' answers."""
    one, other = self.one, self.other
    #  void QOpcUaHistoryEvent::addEvent(const QVariantList &value)
    one.addEvent(
        QList[QVariant](
            [
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12')]))
    self.assertAnswer(
        one.events(),
        QList[QList[QVariant]](
            [
                [
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12')]]))
    self.assertAnswer(one.count(), 1)
    other.addEvent(
        QList[QVariant](
            [
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5),
                QVariant(5),
                QVariant('12'),
                QVariant(2.5)]))
    self.assertAnswer(
        other.events(),
        QList[QList[QVariant]](
            [
                [
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5),
                    QVariant(5),
                    QVariant('12'),
                    QVariant(2.5)]]))
    self.assertAnswer(other.count(), 1)
