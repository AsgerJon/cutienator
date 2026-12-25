"""
TestQGenericReturnArgument asks each function of QGenericReturnArgument what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QGenericReturnArgument

from tests.charon_test import CharonTest


class TestQGenericReturnArgument(CharonTest):
  """The functions of QGenericReturnArgument."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGenericReturnArgument()
    self.other = QGenericReturnArgument()

  def test_made(self) -> None:
    """What a new QGenericReturnArgument answers."""
    one, other = self.one, self.other
    #  QGenericReturnArgument::QGenericReturnArgument(const
    #      QGenericReturnArgument &other)
    made = QGenericReturnArgument(other)
    made = QGenericReturnArgument(one)
