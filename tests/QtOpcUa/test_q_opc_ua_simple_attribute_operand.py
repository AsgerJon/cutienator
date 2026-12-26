"""
TestQOpcUaSimpleAttributeOperand asks each function of
QOpcUaSimpleAttributeOperand what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtOpcUa import QOpcUa, QOpcUaQualifiedName
from cutienator.QtOpcUa import QOpcUaSimpleAttributeOperand

from tests.charon_test import CharonTest


class TestQOpcUaSimpleAttributeOperand(CharonTest):
  """The functions of QOpcUaSimpleAttributeOperand."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaSimpleAttributeOperand(
        'Hello World', 2, 'abcdefgh', QOpcUa.NodeAttribute.NodeId)
    self.other = QOpcUaSimpleAttributeOperand()

  def test_type_id(self) -> None:
    """What 'typeId' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaSimpleAttributeOperand::typeId() const
    self.assertAnswer(one.typeId(), 'abcdefgh')
    self.assertAnswer(other.typeId(), 'ns=0;i=2041')

  def test_browse_path(self) -> None:
    """What 'browsePath' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUaQualifiedName> QOpcUaSimpleAttributeOperand::browsePath()
    #      const
    self.assertEqual(len(one.browsePath()), 1)
    self.assertEqual(len(other.browsePath()), 0)

  def test_attribute_id(self) -> None:
    """What 'attributeId' answers."""
    one, other = self.one, self.other
    #  QOpcUa::NodeAttribute QOpcUaSimpleAttributeOperand::attributeId()
    #      const
    self.assertAnswer(one.attributeId(), QOpcUa.NodeAttribute.NodeId)
    self.assertAnswer(other.attributeId(), QOpcUa.NodeAttribute.Value)

  def test_index_range(self) -> None:
    """What 'indexRange' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaSimpleAttributeOperand::indexRange() const
    self.assertAnswer(one.indexRange(), '')
    self.assertAnswer(other.indexRange(), '')

  def test_set_type_id(self) -> None:
    """What 'setTypeId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaSimpleAttributeOperand::setTypeId(const QString &typeId)
    one.setTypeId('Hello World')
    self.assertAnswer(one.typeId(), 'Hello World')
    other.setTypeId('abcdefgh')
    self.assertAnswer(other.typeId(), 'abcdefgh')

  def test_set_browse_path(self) -> None:
    """What 'setBrowsePath' answers."""
    one, other = self.one, self.other
    #  void QOpcUaSimpleAttributeOperand::setBrowsePath(const
    #      QList<QOpcUaQualifiedName> &browsePath)
    one.setBrowsePath(
        QList[QOpcUaQualifiedName](
            [
                QOpcUaQualifiedName(2, 'Hello World'),
                QOpcUaQualifiedName(),
                QOpcUaQualifiedName(2, 'Hello World')]))
    self.assertEqual(len(one.browsePath()), 3)
    other.setBrowsePath(
        QList[QOpcUaQualifiedName](
            [
                QOpcUaQualifiedName(),
                QOpcUaQualifiedName(2, 'Hello World'),
                QOpcUaQualifiedName()]))
    self.assertEqual(len(other.browsePath()), 3)

  def test_set_attribute_id(self) -> None:
    """What 'setAttributeId' answers."""
    one, other = self.one, self.other
    #  void
    #      QOpcUaSimpleAttributeOperand::setAttributeId(QOpcUa::NodeAttribute
    #      attributeId)
    one.setAttributeId(QOpcUa.NodeAttribute.NodeId)
    other.setAttributeId(QOpcUa.NodeAttribute.AccessLevelEx)
    self.assertAnswer(
        other.attributeId(), QOpcUa.NodeAttribute.AccessLevelEx)

  def test_set_index_range(self) -> None:
    """What 'setIndexRange' answers."""
    one, other = self.one, self.other
    #  void QOpcUaSimpleAttributeOperand::setIndexRange(const QString
    #      &indexRange)
    one.setIndexRange('Hello World')
    self.assertAnswer(one.indexRange(), 'Hello World')
    other.setIndexRange('abcdefgh')
    self.assertAnswer(other.indexRange(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaSimpleAttributeOperand &lhs, const
    #      QOpcUaSimpleAttributeOperand &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QOpcUaSimpleAttributeOperand(
            'Hello World', 2, 'abcdefgh', QOpcUa.NodeAttribute.NodeId),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaSimpleAttributeOperand &lhs, const
    #      QOpcUaSimpleAttributeOperand &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QOpcUaSimpleAttributeOperand(
            'Hello World', 2, 'abcdefgh', QOpcUa.NodeAttribute.NodeId),
        True)

  def test_made(self) -> None:
    """What a new QOpcUaSimpleAttributeOperand answers."""
    one, other = self.one, self.other
    #  QOpcUaSimpleAttributeOperand::QOpcUaSimpleAttributeOperand()
    made = QOpcUaSimpleAttributeOperand()
    self.assertAnswer(made.typeId(), 'ns=0;i=2041')
    self.assertEqual(len(made.browsePath()), 0)
    self.assertAnswer(made.attributeId(), QOpcUa.NodeAttribute.Value)
    #  QOpcUaSimpleAttributeOperand::QOpcUaSimpleAttributeOperand(const
    #      QOpcUaSimpleAttributeOperand &a0)
    made = QOpcUaSimpleAttributeOperand(other)
    self.assertAnswer(made.typeId(), 'ns=0;i=2041')
    self.assertEqual(len(made.browsePath()), 0)
    self.assertAnswer(made.attributeId(), QOpcUa.NodeAttribute.Value)
    made = QOpcUaSimpleAttributeOperand(one)
    #  QOpcUaSimpleAttributeOperand::QOpcUaSimpleAttributeOperand(const
    #      QString &name, quint16 namespaceIndex, const QString &typeId,
    #      QOpcUa::NodeAttribute attributeId)
    made = QOpcUaSimpleAttributeOperand(
        'Hello World', 2, 'abcdefgh', QOpcUa.NodeAttribute.NodeId)
    made = QOpcUaSimpleAttributeOperand(
        'abcdefgh', 3, 'x=1; y=2', QOpcUa.NodeAttribute.AccessLevelEx)
    self.assertAnswer(made.typeId(), 'x=1; y=2')
    self.assertAnswer(made.attributeId(), QOpcUa.NodeAttribute.AccessLevelEx)
    made = QOpcUaSimpleAttributeOperand('Hello World', 2, 'abcdefgh')
    self.assertAnswer(made.attributeId(), QOpcUa.NodeAttribute.Value)
    #  QOpcUaSimpleAttributeOperand::QOpcUaSimpleAttributeOperand(
    #      QOpcUa::NodeAttribute attributeId, const QString &typeId)
    made = QOpcUaSimpleAttributeOperand(
        QOpcUa.NodeAttribute.NodeId, 'Hello World')
    self.assertAnswer(made.typeId(), 'Hello World')
    self.assertEqual(len(made.browsePath()), 0)
    made = QOpcUaSimpleAttributeOperand(
        QOpcUa.NodeAttribute.AccessLevelEx, 'abcdefgh')
    self.assertEqual(len(made.browsePath()), 0)
    self.assertAnswer(made.attributeId(), QOpcUa.NodeAttribute.AccessLevelEx)

  def test_browse_path_ref(self) -> None:
    """What 'browsePathRef' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUaQualifiedName>
    #      &QOpcUaSimpleAttributeOperand::browsePathRef()
    self.assertEqual(len(one.browsePathRef()), 1)
    self.assertEqual(len(other.browsePathRef()), 0)
