"""
TestRegExpPlaces asks a QRegExp for the places of its match after it was
changed or copied. By hand, on what Charon found on 2026-12-25 (the ledger's
P317).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.work_test import BaseTest

from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestRegExpPlaces(BaseTest):
  """Qt read an address that was none, or another object's."""

  @classmethod
  def setUpClass(cls) -> None:
    """QtCore5Compat is a part of its own."""
    if 'QtCore5Compat' not in Rituals.getInstalledParts():
      raise SkipTest('QtCore5Compat is not installed here')

  @staticmethod
  def _match() -> Any:
    """Gives a QRegExp that has found something."""
    from cutienator.QtCore5Compat import QRegExp
    made = QRegExp('l+(o)')
    made.indexIn('Hello World')
    return made

  def assertPlaces(self, made: Any, *wanted: int) -> None:
    """Fails unless the length and the two places are the wanted ones."""
    self.assertEqual(
        (made.matchedLength(), made.pos(0), made.pos(1)), wanted)

  def test_changed(self) -> None:
    """Each change ended the program; one that changes nothing keeps the
    match."""
    from cutienator.QtCore import Qt
    from cutienator.QtCore5Compat import QRegExp
    insensitive = Qt.CaseSensitivity.CaseInsensitive
    for name, value in (
        ('setPattern', 'a'), ('setCaseSensitivity', insensitive),
        ('setPatternSyntax', QRegExp.PatternSyntax.Wildcard)):
      with self.subTest(name=name):
        made = self._match()
        self.assertPlaces(made, 3, 2, 4)
        getattr(made, name)(value)
        self.assertPlaces(made, -1, -1, -1)
        copied = QRegExp(self._match())
        getattr(copied, name)(value)
        self.assertPlaces(copied, -1, -1, -1)
    made = self._match()
    made.setPattern('l+(o)')
    self.assertPlaces(made, 3, 2, 4)
    self.assertEqual(made.pos(2), -1)

  def test_copied(self) -> None:
    """A copy has the places of the first one as it was."""
    from cutienator.QtCore5Compat import QRegExp
    for maker in (QRegExp, copy.copy):
      with self.subTest(maker=maker.__name__):
        first = self._match()
        made = maker(first)
        first.setPattern('W')
        first.indexIn('Hello World')
        self.assertPlaces(made, 3, 2, 4)
        del first
        gc.collect()
        self.assertPlaces(made, 3, 2, 4)
        self.assertEqual((made.pos(2), made.pos(-1)), (-1, -1))
        self.assertEqual([*made.capturedTexts()], ['llo', 'o'])
        self.assertEqual(made.cap(1), 'o')
        self.assertEqual(made.indexIn('lo'), 0)
        self.assertPlaces(made, 2, 0, 1)

  def test_swapped(self) -> None:
    """Two change places with all they have."""
    from cutienator.QtCore5Compat import QRegExp
    made, other = QRegExp(self._match()), QRegExp('x')
    made.swap(other)
    self.assertPlaces(other, 3, 2, 4)
    self.assertEqual((made.pattern(), made.matchedLength()), ('x', -1))
