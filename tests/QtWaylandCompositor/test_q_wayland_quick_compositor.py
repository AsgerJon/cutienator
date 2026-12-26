"""
TestQWaylandQuickCompositor asks each function of QWaylandQuickCompositor
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandQuickCompositor

from tests.charon_test import CharonTest


class TestQWaylandQuickCompositor(CharonTest):
  """The functions of QWaylandQuickCompositor."""

  __needed_application__ = QGuiApplication


  def test_made(self) -> None:
    """What a new QWaylandQuickCompositor answers."""
    #  QWaylandQuickCompositor::QWaylandQuickCompositor(QObject *parent)
    parent = QObject()
    QWaylandQuickCompositor(parent)
    parent2 = QObject()
    QWaylandQuickCompositor(parent2)
