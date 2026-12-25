"""
TestQColormap asks each function of QColormap what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtGui import QColor
from cutienator.QtWidgets import QApplication, QColormap

from tests.charon_test import CharonTest


class TestQColormap(CharonTest):
  """The functions of QColormap."""

  __needed_application__ = QApplication


  def test_instance(self) -> None:
    """What 'instance' answers."""
    #  QColormap QColormap::instance(int screen)
    given = QColormap.instance(2)
    self.assertIs(type(given), QColormap)
    self.assertAnswer(given.mode(), QColormap.Mode.Direct)
    self.assertAnswer(given.size(), -1)
    self.assertAnswer(given.colormap(), QList[QColor]([]))
    given = QColormap.instance(3)
    self.assertIs(type(given), QColormap)
    self.assertAnswer(given.mode(), QColormap.Mode.Direct)
    self.assertAnswer(given.size(), -1)
    self.assertAnswer(given.colormap(), QList[QColor]([]))
    given = QColormap.instance()
    self.assertIs(type(given), QColormap)
    self.assertAnswer(given.mode(), QColormap.Mode.Direct)
    self.assertAnswer(given.size(), -1)
    self.assertAnswer(given.colormap(), QList[QColor]([]))
