"""
TestShortNames begins groups of tasks with the constants Qt has in its
namespace QtTaskTree, and with what 'workflowPolicy' gives. By hand: what
each means shows in which tasks run, and how the group ends.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QCoreApplication
from cutienator.occult import Rituals

from tests.kept_test import KeptTest

if 'QtTaskTree' not in Rituals.getInstalledParts():
  raise SkipTest('QtTaskTree is not installed here')

from cutienator import QtTaskTree
from cutienator.QtTaskTree import DoneWith, ExecutableItem, ExecutionMode
from cutienator.QtTaskTree import Group, GroupItem, QSyncTask, QTaskTree
from cutienator.QtTaskTree import WorkflowPolicy, continueOnError
from cutienator.QtTaskTree import continueOnSuccess, errorItem
from cutienator.QtTaskTree import finishAllAndError, finishAllAndSuccess
from cutienator.QtTaskTree import nullItem, parallel
from cutienator.QtTaskTree import parallelIdealThreadCountLimit, sequential
from cutienator.QtTaskTree import stopOnError, stopOnSuccess
from cutienator.QtTaskTree import stopOnSuccessOrError, successItem
from cutienator.QtTaskTree import workflowPolicy

FINE, BAD = DoneWith.Success, DoneWith.Error


class TestShortNames(KeptTest):
  """The constants of QtTaskTree."""

  @classmethod
  def setUpClass(cls) -> None:
    """A task tree needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def setUp(self) -> None:
    """No task has run."""
    super().setUp()
    self.ran = []  # type: List[str]

  def run_(self, *items: Any) -> Any:
    """Runs a group of these: a letter is a task, a capital one that
    fails."""
    del self.ran[:]

    def task(word: str) -> Any:
      """Notes that it ran."""
      return QSyncTask(lambda: self.ran.append(word) or word.islower())

    end = QTaskTree.runBlocking(Group([
        task(each) if isinstance(each, str) else each for each in items]))
    return ''.join(self.ran), end

  def test_policies(self) -> None:
    """When a group is through, and with what: by the constant, and by the
    member of the same name."""
    for item, tasks, wanted in (
        (stopOnError, 'aBc', ('aB', BAD)),
        (continueOnError, 'aBc', ('aBc', BAD)),
        (continueOnError, 'abc', ('abc', FINE)),
        (stopOnSuccess, 'Abc', ('Ab', FINE)),
        (stopOnSuccess, 'AB', ('AB', BAD)),
        (continueOnSuccess, 'Abc', ('Abc', FINE)),
        (stopOnSuccessOrError, 'ab', ('a', FINE)),
        (stopOnSuccessOrError, 'Ab', ('A', BAD)),
        (finishAllAndSuccess, 'aBC', ('aBC', FINE)),
        (finishAllAndError, 'abc', ('abc', BAD))):
      with self.subTest(tasks=tasks, wanted=wanted):
        self.assertIsInstance(item, GroupItem)
        self.assertEqual(self.run_(item, *tasks), wanted)
    for name in WorkflowPolicy:
      with self.subTest(name=name.name):
        short = getattr(QtTaskTree, name.name[0].lower() + name.name[1:])
        for tasks in ('abc', 'aBc', 'Abc', 'ABC'):
          self.assertEqual(self.run_(short, *tasks),
                           self.run_(workflowPolicy(name), *tasks))
    with self.assertRaises(TypeError):
      workflowPolicy(3)

  def test_how_many_at_once(self) -> None:
    """One, all, or as many as the machine likes."""
    for item in (sequential, parallel, parallelIdealThreadCountLimit):
      self.assertIsInstance(item, ExecutionMode)
      self.assertEqual(self.run_(item, 'a', 'b'), ('ab', FINE))

  def test_items_that_do_nothing(self) -> None:
    """Nothing, nothing well, and nothing that fails."""
    self.assertEqual(self.run_(nullItem, 'a', nullItem), ('a', FINE))
    for item, wanted in ((successItem, ('ab', FINE)),
                         (errorItem, ('a', BAD))):
      self.assertIsInstance(item, ExecutableItem)
      self.assertEqual(self.run_('a', item, 'b'), wanted)

  def test_copies(self) -> None:
    """Each is a value: a copy does the same."""
    self.assertEqual(
        self.run_(GroupItem(finishAllAndError), 'a'), ('a', BAD))
    self.assertEqual(self.run_(ExecutableItem(errorItem)), ('', BAD))
