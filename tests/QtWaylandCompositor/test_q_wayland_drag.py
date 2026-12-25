"""
TestQWaylandDrag asks each function of QWaylandDrag what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandDrag

from tests.charon_test import CharonTest


class TestQWaylandDrag(CharonTest):
  """The functions of QWaylandDrag."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandDrag::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandDrag.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QWaylandDrag.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandDrag.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandDrag.tr('Hello World', 'abcdefgh'), 'Hello World')
