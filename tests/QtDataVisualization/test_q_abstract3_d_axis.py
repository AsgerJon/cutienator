"""
TestQAbstract3DAxis asks each function of QAbstract3DAxis what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDataVisualization import QAbstract3DAxis
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstract3DAxis(CharonTest):
  """The functions of QAbstract3DAxis."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstract3DAxis::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstract3DAxis.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstract3DAxis.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstract3DAxis.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstract3DAxis.tr('Hello World', 'abcdefgh'), 'Hello World')
