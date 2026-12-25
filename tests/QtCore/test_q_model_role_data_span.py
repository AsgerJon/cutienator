"""
TestQModelRoleDataSpan asks each function of QModelRoleDataSpan what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QModelRoleDataSpan

from tests.charon_test import CharonTest


class TestQModelRoleDataSpan(CharonTest):
  """The functions of QModelRoleDataSpan."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QModelRoleDataSpan()
    self.other = QModelRoleDataSpan()

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  qsizetype QModelRoleDataSpan::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  qsizetype QModelRoleDataSpan::length() const
    self.assertAnswer(one.length(), 0)
    self.assertAnswer(other.length(), 0)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QModelRoleData *QModelRoleDataSpan::data() const
    self.assertIsNone(one.data())
    self.assertIsNone(other.data())

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other = self.one, self.other
    #  QModelRoleData *QModelRoleDataSpan::begin() const
    self.assertIsNone(one.begin())
    self.assertIsNone(other.begin())

  def test_made(self) -> None:
    """What a new QModelRoleDataSpan answers."""
    one, other = self.one, self.other
    #  QModelRoleDataSpan::QModelRoleDataSpan()
    made = QModelRoleDataSpan()
    #  QModelRoleDataSpan::QModelRoleDataSpan(const QModelRoleDataSpan
    #      &other)
    made = QModelRoleDataSpan(other)
    made = QModelRoleDataSpan(one)
