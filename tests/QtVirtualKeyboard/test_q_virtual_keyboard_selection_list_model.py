"""
TestQVirtualKeyboardSelectionListModel asks each function of
QVirtualKeyboardSelectionListModel what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtVirtualKeyboard import QVirtualKeyboardSelectionListModel

from tests.charon_test import CharonTest


class TestQVirtualKeyboardSelectionListModel(CharonTest):
  """The functions of QVirtualKeyboardSelectionListModel."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVirtualKeyboardSelectionListModel::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QVirtualKeyboardSelectionListModel.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QVirtualKeyboardSelectionListModel.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QVirtualKeyboardSelectionListModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVirtualKeyboardSelectionListModel.tr('Hello World', 'abcdefgh'),
        'Hello World')
