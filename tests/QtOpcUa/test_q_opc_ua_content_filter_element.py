"""
TestQOpcUaContentFilterElement asks each function of
QOpcUaContentFilterElement what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QVariant
from cutienator.QtOpcUa import QOpcUa, QOpcUaAttributeOperand
from cutienator.QtOpcUa import QOpcUaContentFilterElement
from cutienator.QtOpcUa import QOpcUaElementOperand, QOpcUaLiteralOperand
from cutienator.QtOpcUa import QOpcUaSimpleAttributeOperand

from tests.charon_test import CharonTest


class TestQOpcUaContentFilterElement(CharonTest):
  """The functions of QOpcUaContentFilterElement."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaContentFilterElement()
    self.other = QOpcUaContentFilterElement()

  def test_filter_operands(self) -> None:
    """What 'filterOperands' answers."""
    one, other = self.one, self.other
    #  QList<QVariant> QOpcUaContentFilterElement::filterOperands() const
    self.assertAnswer(one.filterOperands(), QList[QVariant]([]))
    self.assertAnswer(other.filterOperands(), QList[QVariant]([]))

  def test_set_filter_operator(self) -> None:
    """What 'setFilterOperator' answers."""
    one, other = self.one, self.other
    #  void QOpcUaContentFilterElement::setFilterOperator(
    #      QOpcUaContentFilterElement::FilterOperator filterOperator)
    one.setFilterOperator(QOpcUaContentFilterElement.FilterOperator.IsNull)
    self.assertAnswer(
        one.filterOperator(),
        QOpcUaContentFilterElement.FilterOperator.IsNull)
    other.setFilterOperator(
        QOpcUaContentFilterElement.FilterOperator.BitwiseOr)
    self.assertAnswer(
        other.filterOperator(),
        QOpcUaContentFilterElement.FilterOperator.BitwiseOr)

  def test_set_filter_operands(self) -> None:
    """What 'setFilterOperands' answers."""
    one, other = self.one, self.other
    #  void QOpcUaContentFilterElement::setFilterOperands(const
    #      QList<QVariant> &filterOperands)
    one.setFilterOperands(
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
        one.filterOperands(),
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
    other.setFilterOperands(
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
        other.filterOperands(),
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

  def test_lshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QOpcUaContentFilterElement
    #      &QOpcUaContentFilterElement::operator<<(FilterOperator op)
    one << QOpcUaContentFilterElement.FilterOperator.IsNull
    self.assertAnswer(
        one.filterOperator(),
        QOpcUaContentFilterElement.FilterOperator.IsNull)
    other << QOpcUaContentFilterElement.FilterOperator.BitwiseOr
    self.assertAnswer(
        other.filterOperator(),
        QOpcUaContentFilterElement.FilterOperator.BitwiseOr)
    #  QOpcUaContentFilterElement
    #      &QOpcUaContentFilterElement::operator<<(const
    #      QOpcUaSimpleAttributeOperand &op)
    one << QOpcUaSimpleAttributeOperand(
        'Hello World', 2, 'abcdefgh', QOpcUa.NodeAttribute.NodeId)
    other << QOpcUaSimpleAttributeOperand()
    #  QOpcUaContentFilterElement
    #      &QOpcUaContentFilterElement::operator<<(const
    #      QOpcUaAttributeOperand &op)
    one << QOpcUaAttributeOperand()
    other << QOpcUaAttributeOperand()
    #  QOpcUaContentFilterElement
    #      &QOpcUaContentFilterElement::operator<<(const QOpcUaLiteralOperand
    #      &op)
    one << QOpcUaLiteralOperand(QVariant(5), QOpcUa.Types.Int32)
    other << QOpcUaLiteralOperand()
    #  QOpcUaContentFilterElement
    #      &QOpcUaContentFilterElement::operator<<(const QOpcUaElementOperand
    #      &op)
    one << QOpcUaElementOperand(2)
    other << QOpcUaElementOperand()

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaContentFilterElement &lhs, const
    #      QOpcUaContentFilterElement &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaContentFilterElement(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaContentFilterElement &lhs, const
    #      QOpcUaContentFilterElement &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaContentFilterElement(), False)

  def test_made(self) -> None:
    """What a new QOpcUaContentFilterElement answers."""
    one, other = self.one, self.other
    #  QOpcUaContentFilterElement::QOpcUaContentFilterElement()
    made = QOpcUaContentFilterElement()
    #  QOpcUaContentFilterElement::QOpcUaContentFilterElement(const
    #      QOpcUaContentFilterElement &a0)
    made = QOpcUaContentFilterElement(other)
    made = QOpcUaContentFilterElement(one)

  def test_filter_operands_ref(self) -> None:
    """What 'filterOperandsRef' answers."""
    one, other = self.one, self.other
    #  QList<QVariant> &QOpcUaContentFilterElement::filterOperandsRef()
    self.assertAnswer(one.filterOperandsRef(), QList[QVariant]([]))
    self.assertAnswer(other.filterOperandsRef(), QList[QVariant]([]))
