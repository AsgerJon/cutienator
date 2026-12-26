"""
TestQPrintPreviewDialog asks each function of QPrintPreviewDialog what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtPrintSupport import QPrintPreviewDialog
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQPrintPreviewDialog(CharonTest):
  """The functions of QPrintPreviewDialog."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPrintPreviewDialog()
    self.other = QPrintPreviewDialog()

  def test_made(self) -> None:
    """What a new QPrintPreviewDialog answers."""
    #  QPrintPreviewDialog::QPrintPreviewDialog(QWidget *parent,
    #      Qt::WindowFlags flags)
    parent = QWidget()
    made = QPrintPreviewDialog(parent, Qt.WindowFlags.Window)
    parent2 = QWidget()
    made = QPrintPreviewDialog(
        parent2, Qt.WindowFlags.WindowFullscreenButtonHint)
    made = QPrintPreviewDialog()
    parent3 = QWidget()
    made = QPrintPreviewDialog(parent3)

class TestQPrintPreviewDialogOfQt(TestQPrintPreviewDialog):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
