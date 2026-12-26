"""
TestRingOfAList joins the heads of linked lists of Qt 5 into a ring, by the
members they have. By hand: Charon makes one and has nothing to ask it, as
it has no function.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from unittest import SkipTest

from cutienator.occult import Rituals

from tests.charon_test import CharonTest

if 'QtCore5Compat' not in Rituals.getInstalledParts():
  raise SkipTest('QtCore5Compat is not installed here')

from cutienator.QtCore5Compat import QLinkedListData


class TestRingOfAList(CharonTest):
  """QLinkedListData."""

  def test_ring(self) -> None:
    """Each is made for itself; the one after the last is the first."""
    ring = [QLinkedListData() for _ in range(3)]
    self.assertEqual(len({one.uglySide.getAddress() for one in ring}), 3)
    for at, one in enumerate(ring):
      after = ring[(at + 1) % 3]
      one.n, after.p = after, one
      one.size = 10 + at
    one = ring[0]
    for at in (1, 2, 0):
      one = one.n
      self.assertIs(one, ring[at])
    self.assertIs(one.p, ring[2])
    self.assertEqual([each.size for each in ring], [10, 11, 12])
    one.n = None
    self.assertIsNone(one.n)
    self.assertIs(ring[1].p, one)

  def test_may_be_shared(self) -> None:
    """Whether it may be shared is one bit, and leaves the rest alone."""
    one = QLinkedListData()
    one.size = 7
    for given, kept in ((1, 1), (0, 0), (3, 1), (2, 0)):
      with self.subTest(given=given):
        one.sharable = given
        self.assertEqual((one.sharable, one.size), (kept, 7))
