"""
TestPropertyCache asks each function of PropertyCache what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore.QRangeModelDetails import PropertyCache

from tests.charon_test import CharonTest


class TestPropertyCache(CharonTest):
  """The functions of PropertyCache."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = PropertyCache()
    self.other = PropertyCache()

  def test_made(self) -> None:
    """What a new PropertyCache answers."""
    one, other = self.one, self.other
    #  QRangeModelDetails::PropertyCache::PropertyCache()
    made = PropertyCache()
    #  QRangeModelDetails::PropertyCache::PropertyCache(const
    #      QRangeModelDetails::PropertyCache &other)
    made = PropertyCache(other)
    made = PropertyCache(one)

  def test_invalidate_caches(self) -> None:
    """What 'invalidateCaches' answers."""
    one, other = self.one, self.other
    #  void QRangeModelDetails::PropertyCache::invalidateCaches()
    one.invalidateCaches()
    other.invalidateCaches()
