"""
TestQHelpEngine asks each function of QHelpEngine what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtHelp import QHelpEngine
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHelpEngine(CharonTest):
  """The functions of QHelpEngine."""

  __needed_application__ = QApplication


  def test_made(self) -> None:
    """What a new QHelpEngine answers."""
    #  QHelpEngine::QHelpEngine(const QString &collectionFile, QObject
    #      *parent)
    parent = QObject()
    QHelpEngine('Hello World', parent)
    parent2 = QObject()
    QHelpEngine('abcdefgh', parent2)
