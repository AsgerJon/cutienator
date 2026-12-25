"""
TestQWaylandObject asks each function of QWaylandObject what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandObject

from tests.charon_test import CharonTest


class TestQWaylandObject(CharonTest):
  """The functions of QWaylandObject."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaylandObject::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaylandObject.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWaylandObject.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaylandObject.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaylandObject.tr('Hello World', 'abcdefgh'), 'Hello World')
