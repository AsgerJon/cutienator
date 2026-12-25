"""
TestQTextFrameLayoutData asks each function of QTextFrameLayoutData what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QTextFrameLayoutData

from tests.charon_test import CharonTest


class TestQTextFrameLayoutData(CharonTest):
  """The functions of QTextFrameLayoutData."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextFrameLayoutData()
    self.other = QTextFrameLayoutData()

  def test_made(self) -> None:
    """What a new QTextFrameLayoutData answers."""
    one, other = self.one, self.other
    #  QTextFrameLayoutData::QTextFrameLayoutData()
    made = QTextFrameLayoutData()
    #  QTextFrameLayoutData::QTextFrameLayoutData(const QTextFrameLayoutData
    #      &other)
    made = QTextFrameLayoutData(other)
    made = QTextFrameLayoutData(one)
