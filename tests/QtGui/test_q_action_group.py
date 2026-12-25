"""
TestQActionGroup asks each function of QActionGroup what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QActionGroup, QGuiApplication

from tests.charon_test import CharonTest


class TestQActionGroup(CharonTest):
  """The functions of QActionGroup."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QActionGroup::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QActionGroup.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QActionGroup.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QActionGroup.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QActionGroup.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_made(self) -> None:
    """What a new QActionGroup answers."""
    #  QActionGroup::QActionGroup(QObject *parent)
    parent3 = QObject()
    QActionGroup(parent3)
    parent4 = QObject()
    QActionGroup(parent4)
