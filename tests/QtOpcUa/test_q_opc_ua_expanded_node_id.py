"""
TestQOpcUaExpandedNodeId asks each function of QOpcUaExpandedNodeId what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaExpandedNodeId

from tests.charon_test import CharonTest


class TestQOpcUaExpandedNodeId(CharonTest):
  """The functions of QOpcUaExpandedNodeId."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaExpandedNodeId('Hello World', 'abcdefgh', 2)
    self.other = QOpcUaExpandedNodeId()

  def test_server_index(self) -> None:
    """What 'serverIndex' answers."""
    one, other = self.one, self.other
    #  quint32 QOpcUaExpandedNodeId::serverIndex() const
    self.assertAnswer(one.serverIndex(), 2)
    self.assertAnswer(other.serverIndex(), 0)

  def test_namespace_uri(self) -> None:
    """What 'namespaceUri' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaExpandedNodeId::namespaceUri() const
    self.assertAnswer(one.namespaceUri(), 'Hello World')
    self.assertAnswer(other.namespaceUri(), '')

  def test_node_id(self) -> None:
    """What 'nodeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaExpandedNodeId::nodeId() const
    self.assertAnswer(one.nodeId(), 'abcdefgh')
    self.assertAnswer(other.nodeId(), '')

  def test_set_server_index(self) -> None:
    """What 'setServerIndex' answers."""
    one, other = self.one, self.other
    #  void QOpcUaExpandedNodeId::setServerIndex(quint32 serverIndex)
    one.setServerIndex(2)
    other.setServerIndex(3)
    self.assertAnswer(other.serverIndex(), 3)

  def test_set_namespace_uri(self) -> None:
    """What 'setNamespaceUri' answers."""
    one, other = self.one, self.other
    #  void QOpcUaExpandedNodeId::setNamespaceUri(const QString
    #      &namespaceUri)
    one.setNamespaceUri('Hello World')
    other.setNamespaceUri('abcdefgh')
    self.assertAnswer(other.namespaceUri(), 'abcdefgh')

  def test_set_node_id(self) -> None:
    """What 'setNodeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaExpandedNodeId::setNodeId(const QString &nodeId)
    one.setNodeId('Hello World')
    self.assertAnswer(one.nodeId(), 'Hello World')
    other.setNodeId('abcdefgh')
    self.assertAnswer(other.nodeId(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaExpandedNodeId::operator==(const QOpcUaExpandedNodeId &a0)
    #      const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QOpcUaExpandedNodeId('Hello World', 'abcdefgh', 2), False)

  def test_made(self) -> None:
    """What a new QOpcUaExpandedNodeId answers."""
    one, other = self.one, self.other
    #  QOpcUaExpandedNodeId::QOpcUaExpandedNodeId()
    made = QOpcUaExpandedNodeId()
    self.assertAnswer(made.serverIndex(), 0)
    self.assertAnswer(made.namespaceUri(), '')
    self.assertAnswer(made.nodeId(), '')
    #  QOpcUaExpandedNodeId::QOpcUaExpandedNodeId(const QOpcUaExpandedNodeId
    #      &a0)
    made = QOpcUaExpandedNodeId(other)
    self.assertAnswer(made.serverIndex(), 0)
    self.assertAnswer(made.namespaceUri(), '')
    self.assertAnswer(made.nodeId(), '')
    made = QOpcUaExpandedNodeId(one)
    #  QOpcUaExpandedNodeId::QOpcUaExpandedNodeId(const QString &nodeId)
    made = QOpcUaExpandedNodeId('Hello World')
    self.assertAnswer(made.serverIndex(), 0)
    self.assertAnswer(made.namespaceUri(), '')
    self.assertAnswer(made.nodeId(), 'Hello World')
    made = QOpcUaExpandedNodeId('abcdefgh')
    self.assertAnswer(made.serverIndex(), 0)
    self.assertAnswer(made.namespaceUri(), '')
    #  QOpcUaExpandedNodeId::QOpcUaExpandedNodeId(const QString
    #      &namespaceUri, const QString &nodeId, quint32 serverIndex)
    made = QOpcUaExpandedNodeId('Hello World', 'abcdefgh', 2)
    made = QOpcUaExpandedNodeId('abcdefgh', 'x=1; y=2', 3)
    self.assertAnswer(made.serverIndex(), 3)
    self.assertAnswer(made.namespaceUri(), 'abcdefgh')
    self.assertAnswer(made.nodeId(), 'x=1; y=2')
    made = QOpcUaExpandedNodeId('Hello World', 'abcdefgh')
    self.assertAnswer(made.serverIndex(), 0)
