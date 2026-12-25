"""
TestQHelpLink asks each function of QHelpLink what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtHelp import QHelpLink
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHelpLink(CharonTest):
  """The functions of QHelpLink."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHelpLink()
    self.other = QHelpLink()

  def test_made(self) -> None:
    """What a new QHelpLink answers."""
    one, other = self.one, self.other
    #  QHelpLink::QHelpLink()
    made = QHelpLink()
    #  QHelpLink::QHelpLink(const QHelpLink &other)
    made = QHelpLink(other)
    made = QHelpLink(one)
