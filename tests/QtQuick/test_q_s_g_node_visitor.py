"""
TestQSGNodeVisitor asks each function of QSGNodeVisitor what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QSGNodeVisitor

from tests.charon_test import CharonTest


class TestQSGNodeVisitor(CharonTest):
  """The functions of QSGNodeVisitor."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGNodeVisitor()
    self.other = QSGNodeVisitor()

  def test_made(self) -> None:
    """What a new QSGNodeVisitor answers."""
    one, other = self.one, self.other
    #  QSGNodeVisitor::QSGNodeVisitor()
    made = QSGNodeVisitor()
    #  QSGNodeVisitor::QSGNodeVisitor(const QSGNodeVisitor &other)
    made = QSGNodeVisitor(other)
    made = QSGNodeVisitor(one)
