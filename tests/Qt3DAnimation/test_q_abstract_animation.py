"""
TestQAbstractAnimation asks each function of QAbstractAnimation what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAbstractAnimation
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractAnimation(CharonTest):
  """The functions of QAbstractAnimation."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QAbstractAnimation::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QAbstractAnimation.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractAnimation.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractAnimation.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractAnimation.tr('Hello World', 'abcdefgh'), 'Hello World')
