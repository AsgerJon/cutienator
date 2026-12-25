"""
TestQSGRootNode asks each function of QSGRootNode what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QSGRootNode

from tests.charon_test import CharonTest


class TestQSGRootNode(CharonTest):
  """The functions of QSGRootNode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGRootNode()
    self.other = QSGRootNode()

  def test_made(self) -> None:
    """What a new QSGRootNode answers."""
    #  QSGRootNode::QSGRootNode()
    made = QSGRootNode()
