"""
TestQTextBlockUserData asks each function of QTextBlockUserData what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QTextBlockUserData

from tests.charon_test import CharonTest


class TestQTextBlockUserData(CharonTest):
  """The functions of QTextBlockUserData."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextBlockUserData()
    self.other = QTextBlockUserData()

  def test_made(self) -> None:
    """What a new QTextBlockUserData answers."""
    one, other = self.one, self.other
    #  QTextBlockUserData::QTextBlockUserData()
    made = QTextBlockUserData()
    #  QTextBlockUserData::QTextBlockUserData(const QTextBlockUserData
    #      &other)
    made = QTextBlockUserData(other)
    made = QTextBlockUserData(one)
