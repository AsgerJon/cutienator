"""
TestQGraphicsAnchor asks each function of QGraphicsAnchor what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QGraphicsAnchor

from tests.charon_test import CharonTest


class TestQGraphicsAnchor(CharonTest):
  """The functions of QGraphicsAnchor."""

  __needed_application__ = QApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsAnchor::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphicsAnchor.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsAnchor.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsAnchor.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsAnchor.tr('Hello World', 'abcdefgh'), 'Hello World')
