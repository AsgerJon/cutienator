"""
TestQWebEngineFindTextResult asks each function of QWebEngineFindTextResult
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineFindTextResult

from tests.charon_test import CharonTest


class TestQWebEngineFindTextResult(CharonTest):
  """The functions of QWebEngineFindTextResult."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineFindTextResult()
    self.other = QWebEngineFindTextResult()

  def test_number_of_matches(self) -> None:
    """What 'numberOfMatches' answers."""
    one, other = self.one, self.other
    #  int QWebEngineFindTextResult::numberOfMatches() const
    self.assertAnswer(one.numberOfMatches(), 0)
    self.assertAnswer(other.numberOfMatches(), 0)

  def test_active_match(self) -> None:
    """What 'activeMatch' answers."""
    one, other = self.one, self.other
    #  int QWebEngineFindTextResult::activeMatch() const
    self.assertAnswer(one.activeMatch(), 0)
    self.assertAnswer(other.activeMatch(), 0)

  def test_made(self) -> None:
    """What a new QWebEngineFindTextResult answers."""
    one, other = self.one, self.other
    #  QWebEngineFindTextResult::QWebEngineFindTextResult()
    made = QWebEngineFindTextResult()
    #  QWebEngineFindTextResult::QWebEngineFindTextResult(const
    #      QWebEngineFindTextResult &other)
    made = QWebEngineFindTextResult(other)
    made = QWebEngineFindTextResult(one)
