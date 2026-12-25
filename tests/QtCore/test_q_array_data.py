"""
TestQArrayData asks each function of QArrayData what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QArrayData

from tests.charon_test import CharonTest


class TestQArrayData(CharonTest):
  """The functions of QArrayData."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QArrayData()
    self.other = QArrayData()

  def test_const_allocated_capacity(self) -> None:
    """What 'constAllocatedCapacity' answers."""
    one, other = self.one, self.other
    #  qsizetype QArrayData::constAllocatedCapacity() const
    self.assertAnswer(one.constAllocatedCapacity(), 0)
    self.assertAnswer(other.constAllocatedCapacity(), 0)

  def test_is_shared(self) -> None:
    """What 'isShared' answers."""
    one, other = self.one, self.other
    #  bool QArrayData::isShared() const
    self.assertAnswer(one.isShared(), True)
    self.assertAnswer(other.isShared(), True)

  def test_detach_capacity(self) -> None:
    """What 'detachCapacity' answers."""
    one, other = self.one, self.other
    #  qsizetype QArrayData::detachCapacity(qsizetype newSize) const
    self.assertAnswer(one.detachCapacity(2), 2)
    self.assertAnswer(other.detachCapacity(3), 3)

  def test_made(self) -> None:
    """What a new QArrayData answers."""
    #  QArrayData::QArrayData()
    made = QArrayData()

  def test_allocated_capacity(self) -> None:
    """What 'allocatedCapacity' answers."""
    one, other = self.one, self.other
    #  qsizetype QArrayData::allocatedCapacity()
    self.assertAnswer(one.allocatedCapacity(), 0)
    self.assertAnswer(other.allocatedCapacity(), 0)

  def test_ref(self) -> None:
    """What 'ref' answers."""
    one, other = self.one, self.other
    #  bool QArrayData::ref()
    self.assertAnswer(one.ref(), True)
    self.assertAnswer(one.isShared(), False)
    self.assertAnswer(other.ref(), True)
    self.assertAnswer(other.isShared(), False)

  def test_deref(self) -> None:
    """What 'deref' answers."""
    one, other = self.one, self.other
    #  bool QArrayData::deref()
    self.assertAnswer(one.deref(), True)
    self.assertAnswer(other.deref(), True)

  def test_needs_detach(self) -> None:
    """What 'needsDetach' answers."""
    one, other = self.one, self.other
    #  bool QArrayData::needsDetach()
    self.assertAnswer(one.needsDetach(), False)
    self.assertAnswer(other.needsDetach(), False)
