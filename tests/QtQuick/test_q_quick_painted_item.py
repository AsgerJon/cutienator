"""
TestQQuickPaintedItem asks each function of QQuickPaintedItem what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QQuickPaintedItem

from tests.charon_test import CharonTest


class TestQQuickPaintedItem(CharonTest):
  """The functions of QQuickPaintedItem."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQuickPaintedItem::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQuickPaintedItem.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QQuickPaintedItem.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQuickPaintedItem.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQuickPaintedItem.tr('Hello World', 'abcdefgh'), 'Hello World')
