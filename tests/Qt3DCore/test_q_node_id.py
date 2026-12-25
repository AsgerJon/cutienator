"""
TestQNodeId asks each function of QNodeId what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNodeId
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQNodeId(CharonTest):
  """The functions of QNodeId."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNodeId()
    self.other = QNodeId()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool Qt3DCore::QNodeId::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other = self.one, self.other
    #  quint64 Qt3DCore::QNodeId::id() const
    self.assertAnswer(one.id(), 0)
    self.assertAnswer(other.id(), 0)

  def test_bool(self) -> None:
    """What 'operator bool' answers."""
    one, other = self.one, self.other
    #  bool Qt3DCore::QNodeId::operator bool() const
    self.assertAnswer(bool(one), False)
    self.assertAnswer(bool(other), False)

  def test_made(self) -> None:
    """What a new QNodeId answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QNodeId::QNodeId()
    made = QNodeId()
    #  Qt3DCore::QNodeId::QNodeId(const Qt3DCore::QNodeId &other)
    made = QNodeId(other)
    made = QNodeId(one)
