"""
TestPairInAVariant has a QVariant hold pairs of C++, which Python reads as
tuples. By hand: a function of Qt that gives a pair is rare, and Charon has
none to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from cutienator.QtCore import QMetaType, QPoint, QVariant

from worktoy.work_test import BaseTest


class TestPairInAVariant(BaseTest):
  """The ledger's P380."""

  def test_empty_halves(self) -> None:
    """A pair of two QVariants that hold nothing."""
    box = QVariant(QMetaType.fromName(b'QVariantPair'))
    self.assertEqual(box.typeName(), 'QVariantPair')
    self.assertEqual(box.value(), (None, None))
    self.assertEqual(box.value(tuple), (None, None))

  def test_what_is_no_pair(self) -> None:
    """A list of two is a list, and a point a point."""
    for one, wanted in ((QVariant([1, 2]), [1, 2]),
                        (QVariant(QPoint(1, 2)), QPoint(1, 2))):
      with self.subTest(wanted=wanted):
        self.assertEqual(one.value(), wanted)
        with self.assertRaises(TypeError):
          one.value(tuple)
