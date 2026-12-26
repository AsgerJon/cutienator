"""
TestQPrintDialog asks each function of QPrintDialog what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtPrintSupport import QAbstractPrintDialog, QPrintDialog
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQPrintDialog(CharonTest):
  """The functions of QPrintDialog."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPrintDialog()
    self.other = QPrintDialog()

  def test_options(self) -> None:
    """What 'options' answers."""
    one, other = self.one, self.other
    #  PrintDialogOptions QPrintDialog::options() const
    self.assertAnswer(
        one.options(),
        QAbstractPrintDialog.PrintDialogOptions.PrintToFile |
        QAbstractPrintDialog.PrintDialogOptions.PrintPageRange |
        QAbstractPrintDialog.PrintDialogOptions.PrintShowPageSize |
        QAbstractPrintDialog.PrintDialogOptions.PrintCollateCopies)
    self.assertAnswer(
        other.options(),
        QAbstractPrintDialog.PrintDialogOptions.PrintToFile |
        QAbstractPrintDialog.PrintDialogOptions.PrintPageRange |
        QAbstractPrintDialog.PrintDialogOptions.PrintShowPageSize |
        QAbstractPrintDialog.PrintDialogOptions.PrintCollateCopies)

  def test_set_options(self) -> None:
    """What 'setOptions' answers."""
    one, other = self.one, self.other
    #  void QPrintDialog::setOptions(PrintDialogOptions options)
    one.setOptions(QAbstractPrintDialog.PrintDialogOptions.PrintToFile)
    self.assertAnswer(
        one.options(), QAbstractPrintDialog.PrintDialogOptions.PrintToFile)
    other.setOptions(
        QAbstractPrintDialog.PrintDialogOptions.PrintCurrentPage)
    self.assertAnswer(
        other.options(),
        QAbstractPrintDialog.PrintDialogOptions.PrintCurrentPage)

  def test_made(self) -> None:
    """What a new QPrintDialog answers."""
    #  QPrintDialog::QPrintDialog(QWidget *parent)
    parent = QWidget()
    made = QPrintDialog(parent)
    parent2 = QWidget()
    made = QPrintDialog(parent2)
    made = QPrintDialog()

class TestQPrintDialogOfQt(TestQPrintDialog):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
