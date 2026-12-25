"""
TestQGenericArgument asks each function of QGenericArgument what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QGenericArgument

from tests.charon_test import CharonTest


class TestQGenericArgument(CharonTest):
  """The functions of QGenericArgument."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGenericArgument()
    self.other = QGenericArgument()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  const char *QGenericArgument::name() const
    one.name()
    other.name()

  def test_made(self) -> None:
    """What a new QGenericArgument answers."""
    one, other = self.one, self.other
    #  QGenericArgument::QGenericArgument(const QGenericArgument &other)
    made = QGenericArgument(other)
    made = QGenericArgument(one)
