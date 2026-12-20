"""
TestLedgerAddressConstructors tests the two constructors of Qt that take
the address of an object of Qt's own as a number, which a program cannot
make, and crashed the program for any number (his word of 2026-12-20,
"Make it Eldritch"): QCollatorSortKey is eldritch, as 'QCollator.sortKey'
hands its objects out, and its copies are still made, by Qt's copy
constructor; QHelpEngineCore, which a program makes from a collection
file, no longer takes such an address.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import os
import sys
import tempfile
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestLedgerAddressConstructors(BaseTest):
  """QCollatorSortKey and QHelpEngineCore refuse an address as a
  number."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which QHelpEngineCore wants, and a folder for
    its collection file."""
    cls.app = _app()
    cls.folder = tempfile.TemporaryDirectory()

  @classmethod
  def tearDownClass(cls) -> None:
    """Removes the folder of the collection file."""
    cls.folder.cleanup()

  def test_sort_key_is_eldritch(self) -> None:
    """A program cannot make a QCollatorSortKey: Qt's constructor takes
    the address of Qt's own private object as a number; neither a key
    of Qt's nor a number is taken."""
    from cutienator.cute import EldritchError
    from cutienator.QtCore import QCollator, QCollatorSortKey
    self.assertTrue(QCollatorSortKey.isEldritch())
    key = QCollator().sortKey('pear')
    for given in (12345, 0, None, key):
      with self.assertRaises(EldritchError):
        QCollatorSortKey(given)

  def test_sort_keys_handed_out(self) -> None:
    """The keys 'QCollator.sortKey' hands out sort words, compare, and
    are copied by Qt's copy constructor: a key of its own, equal to the
    first, which outlives it."""
    from cutienator.QtCore import QCollator, QCollatorSortKey
    collator = QCollator()
    words = ['pear', 'apple', 'fig', 'banana']
    self.assertEqual(
        sorted(words, key=collator.sortKey),
        ['apple', 'banana', 'fig', 'pear'])
    apple, pear = collator.sortKey('apple'), collator.sortKey('pear')
    self.assertLess(apple.compare(pear), 0)
    self.assertTrue(apple < pear)
    for made in (copy.copy(apple), copy.deepcopy(apple)):
      self.assertIsInstance(made, QCollatorSortKey)
      self.assertIsNot(made, apple)
      self.assertNotEqual(made.uglySide.getAddress(),
                          apple.uglySide.getAddress())
      self.assertEqual(made.compare(apple), 0)
    kept = copy.copy(pear)
    del pear
    self.assertGreater(kept.compare(apple), 0)

  def test_help_engine_core_refuses_address(self) -> None:
    """QHelpEngineCore no longer takes the address of Qt's private
    QHelpEngineCorePrivate as a number: TypeError, before Qt is called;
    one made from a collection file is set up."""
    from cutienator.QtCore import QObject
    from cutienator.QtHelp import QHelpEngineCore
    parent = QObject()
    for given in ((12345, parent), (12345, None), (None, parent),
                  (None, None)):
      with self.assertRaises(TypeError):
        QHelpEngineCore(*given)
    path = os.path.join(self.folder.name, 'made.qhc')
    engine = QHelpEngineCore(path, parent)
    self.assertTrue(engine.setupData())
    self.assertEqual(engine.collectionFile(), path)
    self.assertIs(engine.parent(), parent)
