"""
TestQPageSetupDialog asks each function of QPageSetupDialog what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtPrintSupport import QPageSetupDialog
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQPageSetupDialog(CharonTest):
  """The functions of QPageSetupDialog."""

  __needed_application__ = QApplication


  def test_made(self) -> None:
    """What a new QPageSetupDialog answers."""
    #  QPageSetupDialog::QPageSetupDialog(QWidget *parent)
    parent = QWidget()
    QPageSetupDialog(parent)
    parent2 = QWidget()
    QPageSetupDialog(parent2)
