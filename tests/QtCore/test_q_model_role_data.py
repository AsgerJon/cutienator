"""
TestQModelRoleData asks each function of QModelRoleData what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QModelRoleData, QVariant

from tests.charon_test import CharonTest


class TestQModelRoleData(CharonTest):
  """The functions of QModelRoleData."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QModelRoleData(2)
    self.other = QModelRoleData(3)

  def test_role(self) -> None:
    """What 'role' answers."""
    one, other = self.one, self.other
    #  int QModelRoleData::role() const
    self.assertAnswer(one.role(), 2)
    self.assertAnswer(other.role(), 3)

  def test_made(self) -> None:
    """What a new QModelRoleData answers."""
    one, other = self.one, self.other
    #  QModelRoleData::QModelRoleData(int role)
    made = QModelRoleData(2)
    made = QModelRoleData(3)
    self.assertAnswer(made.role(), 3)
    made = QModelRoleData(2)
    made = QModelRoleData(3)
    self.assertAnswer(made.role(), 3)
    #  QModelRoleData::QModelRoleData(const QModelRoleData &other)
    made = QModelRoleData(other)
    self.assertAnswer(made.role(), 3)
    made = QModelRoleData(one)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QVariant &QModelRoleData::data()
    self.assertAnswer(one.data(), QVariant())
    self.assertAnswer(other.data(), QVariant())

  def test_clear_data(self) -> None:
    """What 'clearData' answers."""
    one, other = self.one, self.other
    #  void QModelRoleData::clearData()
    one.clearData()
    other.clearData()
