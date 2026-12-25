"""
TestQStyleOption asks each function of QStyleOption what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QStyleOption, QWidget

from tests.charon_test import CharonTest


class TestQStyleOption(CharonTest):
  """The functions of QStyleOption."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStyleOption()
    self.other = QStyleOption()

  def test_made(self) -> None:
    """What a new QStyleOption answers."""
    one, other = self.one, self.other
    #  QStyleOption::QStyleOption(int version, int type)
    made = QStyleOption(2, 3)
    made = QStyleOption(3, 5)
    made = QStyleOption()
    made = QStyleOption(2)
    #  QStyleOption::QStyleOption(const QStyleOption &other)
    made = QStyleOption(other)
    made = QStyleOption(one)

  def test_init_from(self) -> None:
    """What 'initFrom' answers."""
    one, other = self.one, self.other
    #  void QStyleOption::initFrom(const QWidget *w)
    w = QWidget()
    one.initFrom(w)
    w2 = QWidget()
    other.initFrom(w2)
