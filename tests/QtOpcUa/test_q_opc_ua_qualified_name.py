"""
TestQOpcUaQualifiedName asks each function of QOpcUaQualifiedName what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaQualifiedName

from tests.charon_test import CharonTest


class TestQOpcUaQualifiedName(CharonTest):
  """The functions of QOpcUaQualifiedName."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaQualifiedName(2, 'Hello World')
    self.other = QOpcUaQualifiedName()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaQualifiedName::name() const
    self.assertAnswer(one.name(), 'Hello World')
    self.assertAnswer(other.name(), '')

  def test_namespace_index(self) -> None:
    """What 'namespaceIndex' answers."""
    one, other = self.one, self.other
    #  quint16 QOpcUaQualifiedName::namespaceIndex() const
    self.assertAnswer(one.namespaceIndex(), 2)
    self.assertAnswer(other.namespaceIndex(), 0)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaQualifiedName::setName(const QString &name)
    one.setName('Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_namespace_index(self) -> None:
    """What 'setNamespaceIndex' answers."""
    one, other = self.one, self.other
    #  void QOpcUaQualifiedName::setNamespaceIndex(quint16 namespaceIndex)
    one.setNamespaceIndex(2)
    other.setNamespaceIndex(3)
    self.assertAnswer(other.namespaceIndex(), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaQualifiedName::operator==(const QOpcUaQualifiedName &rhs)
    #      const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaQualifiedName(2, 'Hello World'), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QOpcUaQualifiedName &qn)
    self.assertAnswer(
        self.debugged(one), 'QOpcUaQualifiedname(2, "Hello World") ')
    self.assertAnswer(self.debugged(other), 'QOpcUaQualifiedname(0, "") ')

  def test_made(self) -> None:
    """What a new QOpcUaQualifiedName answers."""
    one, other = self.one, self.other
    #  QOpcUaQualifiedName::QOpcUaQualifiedName()
    made = QOpcUaQualifiedName()
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.namespaceIndex(), 0)
    #  QOpcUaQualifiedName::QOpcUaQualifiedName(const QOpcUaQualifiedName
    #      &a0)
    made = QOpcUaQualifiedName(other)
    self.assertAnswer(made.name(), '')
    self.assertAnswer(made.namespaceIndex(), 0)
    made = QOpcUaQualifiedName(one)
    #  QOpcUaQualifiedName::QOpcUaQualifiedName(quint16 namespaceIndex, const
    #      QString &name)
    made = QOpcUaQualifiedName(2, 'Hello World')
    made = QOpcUaQualifiedName(3, 'abcdefgh')
    self.assertAnswer(made.name(), 'abcdefgh')
    self.assertAnswer(made.namespaceIndex(), 3)
