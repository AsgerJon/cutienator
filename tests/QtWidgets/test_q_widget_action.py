"""
TestQWidgetAction asks each function of QWidgetAction what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtWidgets import QApplication, QWidgetAction

from tests.charon_test import CharonTest


class TestQWidgetAction(CharonTest):
  """The functions of QWidgetAction."""

  __needed_application__ = QApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWidgetAction::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWidgetAction.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWidgetAction.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWidgetAction.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWidgetAction.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_made(self) -> None:
    """What a new QWidgetAction answers."""
    #  QWidgetAction::QWidgetAction(QObject *parent)
    parent3 = QObject()
    QWidgetAction(parent3)
    parent4 = QObject()
    QWidgetAction(parent4)
