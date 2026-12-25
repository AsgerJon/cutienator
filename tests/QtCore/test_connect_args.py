"""
TestConnectArgs asks 'QMetaObject.checkConnectArgs' with texts, as SIGNAL and
SLOT of C++ write them. By hand, on what Charon found on 2026-12-25 (the
ledger's P313).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from worktoy.work_test import BaseTest

from cutienator.QtCore import QMetaObject


class TestConnectArgs(BaseTest):
  """Whether a function takes what a signal hands over."""

  def test_what_fits(self) -> None:
    """The same arguments, fewer of them, or none."""
    ask = QMetaObject.checkConnectArgs
    for signal, method, wanted in (
        ('clicked(bool)', 'close()', True),
        ('clicked(bool)', 'setChecked(bool)', True),
        ('moved(int,int)', 'setValue(int)', True),
        ('clicked()', 'setChecked(bool)', False),
        ('valueChanged(int)', 'setText(QString)', False)):
      with self.subTest(signal=signal, method=method):
        self.assertIs(ask(signal, method), wanted)

  def test_text_with_no_brackets(self) -> None:
    """Qt looks for the bracket behind the end of the text."""
    for signal, method in (
        ('clicked', 'close()'), ('clicked()', 'close'), ('', 'close()'),
        (None, 'close()'), ('clicked()', None)):
      with self.subTest(signal=signal, method=method):
        with self.assertRaises(ValueError) as caught:
          QMetaObject.checkConnectArgs(signal, method)
        self.assertIn("written as 'clicked(bool)'", str(caught.exception))
