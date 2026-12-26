"""
TestQStringTokenizerBaseBase asks each function of QStringTokenizerBaseBase
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringTokenizerBaseBase, Qt

from tests.charon_test import CharonTest


class TestQStringTokenizerBaseBase(CharonTest):
  """The functions of QStringTokenizerBaseBase."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStringTokenizerBaseBase(
        Qt.SplitBehavior.SkipEmptyParts, Qt.CaseSensitivity.CaseSensitive)
    self.other = QStringTokenizerBaseBase(
        Qt.SplitBehavior.SkipEmptyParts, Qt.CaseSensitivity.CaseSensitive)

  def test_made(self) -> None:
    """What a new QStringTokenizerBaseBase answers."""
    one, other = self.one, self.other
    #  QStringTokenizerBaseBase::QStringTokenizerBaseBase(Qt::SplitBehavior
    #      sb, Qt::CaseSensitivity cs)
    made = QStringTokenizerBaseBase(
        Qt.SplitBehavior.SkipEmptyParts, Qt.CaseSensitivity.CaseSensitive)
    made = QStringTokenizerBaseBase(
        Qt.SplitBehavior.SkipEmptyParts, Qt.CaseSensitivity.CaseSensitive)
    #  QStringTokenizerBaseBase::QStringTokenizerBaseBase(const
    #      QStringTokenizerBaseBase &other)
    made = QStringTokenizerBaseBase(other)
    made = QStringTokenizerBaseBase(one)
