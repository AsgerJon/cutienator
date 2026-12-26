"""
TestQOpcUaEnumDefinition asks each function of QOpcUaEnumDefinition what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtOpcUa import QOpcUaEnumDefinition, QOpcUaEnumField

from tests.charon_test import CharonTest


class TestQOpcUaEnumDefinition(CharonTest):
  """The functions of QOpcUaEnumDefinition."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaEnumDefinition()
    self.other = QOpcUaEnumDefinition()

  def test_fields(self) -> None:
    """What 'fields' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUaEnumField> QOpcUaEnumDefinition::fields() const
    self.assertEqual(len(one.fields()), 0)
    self.assertEqual(len(other.fields()), 0)

  def test_set_fields(self) -> None:
    """What 'setFields' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEnumDefinition::setFields(const QList<QOpcUaEnumField>
    #      &fields)
    one.setFields(
        QList[QOpcUaEnumField](
            [QOpcUaEnumField(), QOpcUaEnumField(), QOpcUaEnumField()]))
    self.assertEqual(len(one.fields()), 3)
    other.setFields(
        QList[QOpcUaEnumField](
            [QOpcUaEnumField(), QOpcUaEnumField(), QOpcUaEnumField()]))
    self.assertEqual(len(other.fields()), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaEnumDefinition &lhs, const
    #      QOpcUaEnumDefinition &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaEnumDefinition(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaEnumDefinition &lhs, const
    #      QOpcUaEnumDefinition &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaEnumDefinition(), False)

  def test_made(self) -> None:
    """What a new QOpcUaEnumDefinition answers."""
    one, other = self.one, self.other
    #  QOpcUaEnumDefinition::QOpcUaEnumDefinition()
    made = QOpcUaEnumDefinition()
    #  QOpcUaEnumDefinition::QOpcUaEnumDefinition(const QOpcUaEnumDefinition
    #      &other)
    made = QOpcUaEnumDefinition(other)
    made = QOpcUaEnumDefinition(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEnumDefinition::swap(QOpcUaEnumDefinition &other)
    one.swap(other)
    other.swap(one)
