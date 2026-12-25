"""
TestQJSListIndexClamp asks each function of QJSListIndexClamp what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQml import QJSListIndexClamp

from tests.charon_test import CharonTest


class TestQJSListIndexClamp(CharonTest):
  """The functions of QJSListIndexClamp."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJSListIndexClamp()
    self.other = QJSListIndexClamp()

  def test_clamp(self) -> None:
    """What 'clamp' answers."""
    #  qsizetype QJSListIndexClamp::clamp(qsizetype start, qsizetype max,
    #      qsizetype min)
    self.assertAnswer(QJSListIndexClamp.clamp(2, 3), 2)

  def test_made(self) -> None:
    """What a new QJSListIndexClamp answers."""
    one, other = self.one, self.other
    #  QJSListIndexClamp::QJSListIndexClamp()
    made = QJSListIndexClamp()
    #  QJSListIndexClamp::QJSListIndexClamp(const QJSListIndexClamp &other)
    made = QJSListIndexClamp(other)
    made = QJSListIndexClamp(one)
