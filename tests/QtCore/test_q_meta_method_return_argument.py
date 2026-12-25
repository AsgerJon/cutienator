"""
TestQMetaMethodReturnArgument asks each function of QMetaMethodReturnArgument
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaMethodReturnArgument

from tests.charon_test import CharonTest


class TestQMetaMethodReturnArgument(CharonTest):
  """The functions of QMetaMethodReturnArgument."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMetaMethodReturnArgument()
    self.other = QMetaMethodReturnArgument()

  def test_made(self) -> None:
    """What a new QMetaMethodReturnArgument answers."""
    one, other = self.one, self.other
    #  QMetaMethodReturnArgument::QMetaMethodReturnArgument()
    made = QMetaMethodReturnArgument()
    #  QMetaMethodReturnArgument::QMetaMethodReturnArgument(const
    #      QMetaMethodReturnArgument &other)
    made = QMetaMethodReturnArgument(other)
    made = QMetaMethodReturnArgument(one)
