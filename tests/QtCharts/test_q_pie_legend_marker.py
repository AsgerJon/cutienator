"""
TestQPieLegendMarker asks each function of QPieLegendMarker what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QPieLegendMarker
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQPieLegendMarker(CharonTest):
  """The functions of QPieLegendMarker."""

  __needed_application__ = QApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPieLegendMarker::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPieLegendMarker.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPieLegendMarker.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPieLegendMarker.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPieLegendMarker.tr('Hello World', 'abcdefgh'), 'Hello World')
