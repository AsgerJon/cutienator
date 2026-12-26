"""
TestQStyleOptionTabBarBase asks each function of QStyleOptionTabBarBase what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOptionTabBarBase

from tests.charon_test import CharonTest


class TestQStyleOptionTabBarBase(CharonTest):
  """The functions of QStyleOptionTabBarBase."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOptionTabBarBase()
    self.other = QStyleOptionTabBarBase()

  def test_made(self) -> None:
    """What a new QStyleOptionTabBarBase answers."""
    one, other = self.one, self.other
    #  QStyleOptionTabBarBase::QStyleOptionTabBarBase()
    made = QStyleOptionTabBarBase()
    #  QStyleOptionTabBarBase::QStyleOptionTabBarBase(const
    #      QStyleOptionTabBarBase &other)
    made = QStyleOptionTabBarBase(other)
    made = QStyleOptionTabBarBase(one)
    #  QStyleOptionTabBarBase::QStyleOptionTabBarBase(int version)
    made = QStyleOptionTabBarBase(2)
    made = QStyleOptionTabBarBase(3)
