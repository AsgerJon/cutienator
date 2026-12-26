"""
TestQOpcUaElementOperand asks each function of QOpcUaElementOperand what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaElementOperand

from tests.charon_test import CharonTest


class TestQOpcUaElementOperand(CharonTest):
  """The functions of QOpcUaElementOperand."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaElementOperand(2)
    self.other = QOpcUaElementOperand()

  def test_index(self) -> None:
    """What 'index' answers."""
    one, other = self.one, self.other
    #  quint32 QOpcUaElementOperand::index() const
    self.assertAnswer(one.index(), 2)
    self.assertAnswer(other.index(), 0)

  def test_set_index(self) -> None:
    """What 'setIndex' answers."""
    one, other = self.one, self.other
    #  void QOpcUaElementOperand::setIndex(quint32 index)
    one.setIndex(2)
    other.setIndex(3)
    self.assertAnswer(other.index(), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaElementOperand &lhs, const
    #      QOpcUaElementOperand &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaElementOperand(2), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaElementOperand &lhs, const
    #      QOpcUaElementOperand &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaElementOperand(2), True)

  def test_made(self) -> None:
    """What a new QOpcUaElementOperand answers."""
    one, other = self.one, self.other
    #  QOpcUaElementOperand::QOpcUaElementOperand()
    made = QOpcUaElementOperand()
    self.assertAnswer(made.index(), 0)
    #  QOpcUaElementOperand::QOpcUaElementOperand(const QOpcUaElementOperand
    #      &a0)
    made = QOpcUaElementOperand(other)
    self.assertAnswer(made.index(), 0)
    made = QOpcUaElementOperand(one)
    #  QOpcUaElementOperand::QOpcUaElementOperand(quint32 index)
    made = QOpcUaElementOperand(2)
    made = QOpcUaElementOperand(3)
    self.assertAnswer(made.index(), 3)
