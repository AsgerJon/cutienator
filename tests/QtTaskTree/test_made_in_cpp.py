"""
TestMadeInCpp takes parts of a recipe that C++ makes and hands to Python: a
'When', which waits for a word of another task, and an iterator that asks
each time whether to go on. By hand: Python has no way to make one, only to
copy it, for each is made of a function of C++. The tasks around a socket
and a request are told of their events by hand.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import tempfile
from copy import copy
from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QCoreApplication, QEvent, QTimerEvent
from cutienator.occult import Rituals

from tests.charon_test import CharonTest
from tests.compiled_cpp import compiled
from tests.kept_test import KeptTest

if 'QtTaskTree' not in Rituals.getInstalledParts():
  raise SkipTest('QtTaskTree is not installed here')

from cutienator.QtTaskTree import Do, DoneWith, For, Group
from cutienator.QtTaskTree import QNetworkReplyWrapper, QSyncTask, QTaskTree
from cutienator.QtTaskTree import QTcpSocketWrapper, UntilIterator, When

PARTS = """
#include <QtTaskTree/qbarriertask.h>
#include <QtTaskTree/qtasktree.h>
using namespace QtTaskTree;
typedef void (*Note)(int);
//  A 'When' that lets go once its task has run, which notes a number.
extern "C" Q_DECL_EXPORT void *make_when(int number, Note note) {
  return new When([number, note](const QStoredBarrier &barrier) {
    return ExecutableItem(QSyncTask([number, note, barrier] {
      note(number);
      barrier->advance();
      return true;
    }));
  });
}
//  An iterator that goes on until it has been round so often.
extern "C" Q_DECL_EXPORT void *make_until(int count) {
  return new UntilIterator([count](qsizetype at) { return at < count; });
}
"""


class TestMadeInCpp(KeptTest, CharonTest):
  """When, UntilIterator, QNetworkReplyWrapper and QTcpSocketWrapper."""

  __library__ = None  # type: Any

  @classmethod
  def setUpClass(cls) -> None:
    """A task tree needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    cls.folder = tempfile.TemporaryDirectory()

  @classmethod
  def tearDownClass(cls) -> None:
    """The folder goes."""
    cls.folder.cleanup()
    super().tearDownClass()

  def setUp(self) -> None:
    """No task has run yet."""
    super().setUp()
    self.ran = []  # type: List[Any]
    self.note = ctypes.CFUNCTYPE(None, ctypes.c_int)(self.ran.append)

  def library(self) -> Any:
    """Gives what is compiled, once for all of the tests."""
    kind = type(self)
    if kind.__library__ is None:
      found = compiled(PARTS, self.folder.name, 'QtTaskTree')
      for name in ('make_when', 'make_until'):
        getattr(found, name).restype = ctypes.c_void_p
      kind.__library__ = found
    return kind.__library__

  def when(self, number: int) -> When:
    """Gives a 'When' whose task notes a number."""
    return When._cuteOwning(self.library().make_when(number, self.note))

  def body(self, word: str) -> Do:
    """Gives what is done then: it notes a word."""
    return Do([QSyncTask(lambda: self.ran.append(word) or True)])

  def assertRuns(self, recipe: Group, *wanted: Any) -> None:
    """Asserts what runs in a recipe, and in which order."""
    del self.ran[:]
    self.assertEqual(QTaskTree.runBlocking(recipe), DoneWith.Success)
    self.assertEqual(self.ran, [*wanted])

  def test_when(self) -> None:
    """What is to be done waits for the word of the first task."""
    one = self.when(1)
    whole = one >> self.body('a')
    self.assertIsInstance(whole, Group)
    self.assertRuns(whole, 1, 'a')
    #  It is not used up by that, nor is the group.
    self.assertRuns(whole, 1, 'a')
    self.assertRuns(one >> self.body('b'), 1, 'b')
    with self.assertRaises(TypeError):
      one >> 'a'

  def test_when_copied_and_changed_over(self) -> None:
    """A copy does what the first does, and two that change places do what
    the other did."""
    one, two = self.when(1), self.when(2)
    copied = When(one)
    self.assertNotEqual(
        copied.uglySide.getAddress(), one.uglySide.getAddress())
    self.assertRuns(copied >> self.body('a'), 1, 'a')
    one.swap(two)
    self.assertRuns(one >> self.body('b'), 2, 'b')
    self.assertRuns(two >> self.body('c'), 1, 'c')
    #  The copy has a life of its own.
    self.assertRuns(copied >> self.body('d'), 1, 'd')

  def test_until(self) -> None:
    """It goes on for as long as its function says so; a copy asks the same
    function."""
    for count in (0, 3):
      with self.subTest(count=count):
        one = UntilIterator._cuteOwning(self.library().make_until(count))
        for each in (UntilIterator(one), copy(one), one):
          self.assertRuns(For(each) >> self.body('x'), *'x' * count)

  def test_events(self) -> None:
    """Of the events that come to a task it takes one of a timer."""
    for kind in (QNetworkReplyWrapper, QTcpSocketWrapper):
      with self.subTest(kind=kind.__name__):
        one = kind()
        self.takeForQts(one)
        self.assertIs(one.event(QTimerEvent(12345)), True)
        self.assertIs(one.event(QEvent(QEvent.Type.Show)), False)
