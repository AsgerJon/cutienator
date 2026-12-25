"""
TestQTextTableCell asks each function of QTextTableCell what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QTextTableCell

from tests.charon_test import CharonTest


class TestQTextTableCell(CharonTest):
  """The functions of QTextTableCell."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextTableCell()
    self.other = QTextTableCell()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTextTableCell::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_made(self) -> None:
    """What a new QTextTableCell answers."""
    one, other = self.one, self.other
    #  QTextTableCell::QTextTableCell()
    made = QTextTableCell()
    #  QTextTableCell::QTextTableCell(const QTextTableCell &o)
    made = QTextTableCell(other)
    made = QTextTableCell(one)
