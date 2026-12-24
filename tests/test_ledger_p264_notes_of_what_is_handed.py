"""
TestNotesOfWhatIsHanded tests that no note of an object handed to Qt outlives
the call it was made for.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import unittest
import weakref

from worktoy.work_test import BaseTest

from cutienator.QtCore import QList, QReadLocker, QReadWriteLock
from cutienator.QtGui import QStandardItem, QStandardItemModel
from cutienator.QtWidgets import QApplication, QGraphicsItemGroup
from cutienator.QtWidgets import QGraphicsRectItem, QTreeWidget
from cutienator.QtWidgets import QTreeWidgetItem
from cutienator.occult import Rituals, Ugly


class TestNotesOfWhatIsHanded(BaseTest):
  """The ledger's P264."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def setUp(self) -> None:
    """No note of another test."""
    Ugly.__handed_loose__.clear()

  def _noNote(self) -> None:
    """There is none."""
    self.assertEqual(dict(Ugly.__handed_loose__), {})

  def test_one_place(self) -> None:
    """Both classes mean the same notes."""
    self.assertIs(Ugly.__handed_loose__, Rituals.__handed_loose__)

  def test_a_constructor(self) -> None:
    """One that is handed an object leaves none."""
    lock = QReadWriteLock()
    locker = QReadLocker(lock)
    locker.unlock()
    self._noNote()
    parent = QTreeWidgetItem(['a'])
    child = QTreeWidgetItem(parent, ['b'])
    self.assertIs(child.parent(), parent)
    self._noNote()

  def test_a_function(self) -> None:
    """Nor does a function, and the one it was handed to is held as before:
    an item of a group holds the group."""
    group, item = QGraphicsItemGroup(), QGraphicsRectItem(0, 0, 2, 2)
    group.addToGroup(item)
    self._noNote()
    seen = weakref.ref(group)
    del group
    gc.collect()
    self.assertIsNotNone(seen())
    other = QGraphicsRectItem(0, 0, 2, 2)
    item.setParentItem(None)
    other.setParentItem(item)
    self._noNote()

  def test_a_list(self) -> None:
    """Nor does a list of objects, however it is made and changed."""
    items = [QStandardItem(str(number)) for number in range(4)]
    model = QStandardItemModel()
    model.appendRow(items[:2])
    self._noNote()
    held = QList[QStandardItem](items[2:])
    self.assertEqual(held.size(), 2)
    held.insert(0, QStandardItem('one more'))
    self.assertEqual(held.size(), 3)
    self._noNote()
    tree = QTreeWidget()
    tree.addTopLevelItems([QTreeWidgetItem([str(i)]) for i in range(3)])
    self._noNote()

  def test_a_call_that_raises(self) -> None:
    """Nor does a call Qt was never reached by."""
    lock = QReadWriteLock()
    with self.assertRaises(NotImplementedError):
      Rituals.callFrom('QtCore', 'ritual_there_is_none', self._hand(lock))
    self._noNote()

  @staticmethod
  def _hand(lock: QReadWriteLock) -> int:
    """Hands a lock over, as the argument of a call does."""
    address = lock.uglySide.getAddress()
    lock.uglySide.handOver(address)
    return address


if __name__ == '__main__':
  unittest.main()
