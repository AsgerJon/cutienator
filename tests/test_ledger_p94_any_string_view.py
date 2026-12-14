"""
TestLedgerP94AnyStringView tests that a cute QAnyStringView made of a
text of Python keeps the letters it reads (the ledger's P94, mended by
hand on 2026-12-14). Until then Qt was handed a QString made of the
text for the one call, and the view went on reading where that had
been: 'QAnyStringView('%1').arg(ref)' gave other text once in 37 runs.
The tests run against the real target file of QtCore.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

_TEXT = '%1 and %2, a text long enough not to lie in the QString itself'


class TestLedgerP94AnyStringView(BaseTest):
  """A QAnyStringView of a text of Python keeps its letters."""

  @staticmethod
  def _churn() -> List[Any]:
    """Has Qt make and remove texts, so that memory a view no longer
    owns is written anew, and gives texts that stay."""
    from cutienator.QtCore import QString
    for size in range(20, 90):
      QString('#' * size).size()
    gc.collect()
    kept = [QString('@' * size) for size in range(20, 90)]
    for one in kept:
      one.size()
    return kept

  def test_the_view_reads_its_text_after_other_texts(self) -> None:
    """The view gives its text whatever Qt has made and removed since.
    Without the letters kept, every run of this gave other text."""
    from cutienator.QtCore import QAnyStringView
    for _ in range(20):
      view = QAnyStringView(_TEXT)
      self.assertEqual(view.size(), len(_TEXT))
      kept = self._churn()
      self.assertEqual(view.toString(), _TEXT)
      self.assertEqual(
          view.arg('a', 'b'), _TEXT.replace('%1', 'a').replace('%2', 'b'))
      self.assertEqual(len(kept), 70)

  def test_the_view_keeps_the_letters_itself(self) -> None:
    """The letters lie in memory the cute view holds, two bytes each,
    with two bytes of zero after the last."""
    from cutienator.QtCore import QAnyStringView
    view = QAnyStringView('ab')
    keeper, = view.__kept_bytes__
    self.assertEqual(ctypes.sizeof(keeper), 6)
    self.assertEqual(bytes(keeper).decode('utf-16'), 'ab\x00')
    self.assertEqual(view.toString(), 'ab')

  def test_texts_at_the_edges(self) -> None:
    """The empty text, and half of a pair of surrogates, which stays."""
    from cutienator.QtCore import QAnyStringView
    empty = QAnyStringView('')
    self.assertEqual((empty.size(), empty.toString()), (0, ''))
    self.assertEqual(QAnyStringView('x\ud800y').size(), 3)
    self.assertEqual(QAnyStringView('täxt €').toString(), 'täxt €')

  def test_arg_of_a_pattern_made_of_a_text(self) -> None:
    """'arg' of a view made of a text fills its markers, again and
    again, as the test that failed once in 37 runs asks."""
    from cutienator.QtCore import QAnyStringView
    for _ in range(50):
      pattern = QAnyStringView('%1')
      self._churn()
      self.assertEqual(pattern.arg('two'), 'two')
