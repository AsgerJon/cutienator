"""
TestQStyleOptionComplex asks each function of QStyleOptionComplex what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionComplex

from tests.charon_test import CharonTest


class TestQStyleOptionComplex(CharonTest):
  """The functions of QStyleOptionComplex."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionComplex()
    self.other = QStyleOptionComplex()

  def test_made(self) -> None:
    """What a new QStyleOptionComplex answers."""
    one, other = self.one, self.other
    #  QStyleOptionComplex::QStyleOptionComplex(int version, int type)
    made = QStyleOptionComplex(2, 3)
    made = QStyleOptionComplex(3, 5)
    made = QStyleOptionComplex()
    made = QStyleOptionComplex(2)
    #  QStyleOptionComplex::QStyleOptionComplex(const QStyleOptionComplex
    #      &other)
    made = QStyleOptionComplex(other)
    made = QStyleOptionComplex(one)
