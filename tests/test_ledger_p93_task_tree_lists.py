"""
TestLedgerP93TaskTreeLists tests the forms of '__init__' taking a list
of items that the cute Forever, Do, Then, Else and GroupItem of
QtTaskTree have by hand since 2026-12-14 (the ledger's P93), each on the
ritual RitualGenerator wrote for Qt's constructor taking 'const
GroupItems &', and Group's form, which is made at once as theirs. The
first tests check the Python side alone, and run anywhere. The others
run trees against the real target file of QtTaskTree, and are skipped,
saying so, where QtTaskTree is not installed.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import re
import sys
import time
from typing import TYPE_CHECKING

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

#  The words of 'Rituals._runIn' saying a ritual is not built here: its
#  part is not installed, its target file was not built, was built before
#  its ritual file last changed, or holds it between Qt's own '#if' lines
#  that do not hold here.
_NOT_BUILT = (
  "which is not installed here", "was not built here",
  "is not offered by", "between Qt's own '#if' lines",
)

#  The class, the stem of its ritual file, and the ritual of its
#  constructor taking a list of items.
_FORMS = (
  ('Forever', 'qt_task_tree__forever',
   'ritual_ZN10QtTaskTree7ForeverC1ERK5QListINS_9GroupItemEE'),
  ('Do', 'qt_task_tree__do',
   'ritual_ZN10QtTaskTree2DoC1ERK5QListINS_9GroupItemEE'),
  ('Then', 'qt_task_tree__then',
   'ritual_ZN10QtTaskTree4ThenC1ERK5QListINS_9GroupItemEE'),
  ('Else', 'qt_task_tree__else',
   'ritual_ZN10QtTaskTree4ElseC1ERK5QListINS_9GroupItemEE'),
  ('GroupItem', 'qt_task_tree__group_item',
   'ritual_ZN10QtTaskTree9GroupItemC1ERK5QListIS0_E'),
  ('Group', 'qt_task_tree__group',
   'ritual_ZN10QtTaskTree5GroupC1ERK5QListINS_9GroupItemEE'),
)


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestLedgerP93TaskTreeLists(BaseTest):
  """Forever, Do, Then, Else and GroupItem of a list of items."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have, naming the ritual. Any
    other NotImplementedError fails the test."""
    try:
      return call()
    except NotImplementedError as missing:
      said = ' '.join(str(missing).split())
      found = re.search(r"'(ritual_\w+)'", said)
      if found is None or not any(words in said for words in _NOT_BUILT):
        raise
      self.skipTest('needs the ritual %s: %s' % (
        found.group(1), said[:160]))

  def _run(self, recipe: Any) -> Any:
    """Runs a tree of the recipe, with Qt's events, until it is done,
    and gives what it is done with."""
    from cutienator.QtTaskTree import QTaskTree
    tree = QTaskTree(recipe)
    results = []
    tree.done.connect(lambda result: results.append(result))
    tree.start()
    end = time.time() + 3.0
    while not results and time.time() < end:
      self.app.processEvents()
    self.assertTrue(results)
    return results[0]

  def _note(self, seen: List[str], word: str) -> Any:
    """Gives a task that notes a word as it runs."""
    from cutienator.QtTaskTree import QSyncTask

    def note() -> None:
      """Notes the word."""
      seen.append(word)

    return self._orSkip(lambda: QSyncTask(note))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The Python side alone  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_each_class_has_the_form(self) -> None:
    """Each of the six takes a list of items, by its own '__init__'."""
    import cutienator.QtTaskTree as QtTaskTree
    for name, _, __ in _FORMS:
      cls = getattr(QtTaskTree, name)
      said = str(cls.__dict__['__init__'])
      self.assertIn('QList[QtTaskTree.GroupItem]', said, name)

  def test_each_form_names_a_ritual_with_a_sigil(self) -> None:
    """The ritual each form calls is in the ritual file of its class and
    in the sigil file beside it."""
    import cutienator.occult as occult
    import cutienator.QtTaskTree as QtTaskTree
    folder = os.path.join(
        os.path.dirname(occult.__file__), 'rituals', 'QtTaskTreeRituals')
    for name, stem, ritual in _FORMS:
      with open(os.path.join(folder, '%s.json' % stem)) as file:
        self.assertIn(ritual, json.load(file)['sigils'], name)
      with open(os.path.join(folder, '%s.cpp' % stem)) as file:
        self.assertIn(' *%s(' % ritual, file.read(), name)
      module = sys.modules[getattr(QtTaskTree, name).__module__]
      with open(module.__file__) as file:
        self.assertIn("'%s'" % ritual, file.read(), name)

  def test_what_is_no_item_is_refused(self) -> None:
    """A list or tuple with an element that is no item is refused in
    Python, and so is anything that is no list."""
    import cutienator.QtTaskTree as QtTaskTree
    for name, _, __ in _FORMS:
      cls = getattr(QtTaskTree, name)
      for wrong in ([1, 2], ('a',), [None], 7, 'items', {1: 2}):
        with self.assertRaises(DispatchException, msg=(name, wrong)):
          cls(wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Against the target file of QtTaskTree   # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_forever_of_a_list(self) -> None:
    """The loop runs its items again and again, until one fails."""
    from cutienator.QtTaskTree import DoneWith, Forever, Group, QSyncTask
    calls = []

    def count() -> bool:
      """Fails at the third call."""
      calls.append(len(calls))
      return len(calls) < 3

    seen = []
    first = self._note(seen, 'first')
    loop = self._orSkip(lambda: Forever([first, QSyncTask(count)]))
    self.assertIsInstance(loop, Forever)
    self.assertIs(self._run(Group(loop)), DoneWith.Error)
    self.assertEqual(calls, [0, 1, 2])
    self.assertEqual(seen, ['first'] * 3)

  def test_do_of_a_list(self) -> None:
    """'For(3) >> Do([...])' runs the items of the list three times, in
    their order; a tuple is taken as a list is."""
    from cutienator.QtTaskTree import Do, DoneWith, For, Group
    seen = []
    tasks = [self._note(seen, 'a'), self._note(seen, 'b')]
    body = self._orSkip(lambda: Do(tasks))
    self.assertIsInstance(body, Do)
    recipe = For(3) >> body
    self.assertIsInstance(recipe, Group)
    self.assertIs(self._run(recipe), DoneWith.Success)
    self.assertEqual(seen, ['a', 'b'] * 3)
    del seen[:]
    self.assertIs(self._run(For(2) >> Do((*tasks,))), DoneWith.Success)
    self.assertEqual(seen, ['a', 'b'] * 2)

  def test_then_and_else_of_a_list(self) -> None:
    """The body of a Then and of an Else is the group of their list."""
    from cutienator.QtTaskTree import DoneWith, Else, Group, Then
    for cls in (Then, Else):
      seen = []
      tasks = [self._note(seen, 'a'), self._note(seen, 'b')]
      branch = self._orSkip(lambda: cls(tasks))
      self.assertIsInstance(branch, cls)
      body = branch.body()
      self.assertIsInstance(body, Group)
      self.assertIs(self._run(body), DoneWith.Success)
      self.assertEqual(seen, ['a', 'b'], cls.__name__)

  def test_group_item_of_a_list(self) -> None:
    """A group takes the items of an item made of a list one by one."""
    from cutienator.QtTaskTree import DoneWith, Group, GroupItem
    seen = []
    listed = self._orSkip(lambda: GroupItem([
        self._note(seen, 'a'), self._note(seen, 'b')]))
    self.assertIs(type(listed), GroupItem)
    recipe = Group([listed, self._note(seen, 'c')])
    self.assertIs(self._run(recipe), DoneWith.Success)
    self.assertEqual(seen, ['a', 'b', 'c'])

  def test_a_list_of_qt_is_read_at_once(self) -> None:
    """Qt reads the list as it is when the object is made, as C++ does:
    an item added to the list afterwards is not in the group."""
    from cutienator.QtCore import QList
    from cutienator.QtTaskTree import Do, DoneWith, For, Group, GroupItem
    seen = []
    items = self._orSkip(
        lambda: QList[GroupItem]([self._note(seen, 'a')]))
    group = Group(items)
    body = Do(items)
    items.append(self._note(seen, 'late'))
    self.assertEqual(len(items), 2)
    self.assertIs(self._run(group), DoneWith.Success)
    self.assertEqual(seen, ['a'])
    self.assertIs(self._run(For(2) >> body), DoneWith.Success)
    self.assertEqual(seen, ['a'] * 3)

  def test_a_task_is_not_made_of_a_list(self) -> None:
    """A class built on GroupItem that Qt gives no such constructor is
    refused with TypeError, and no C++ object is made."""
    from cutienator.QtTaskTree import ExecutableItem, QSyncTask
    seen = []
    tasks = [self._note(seen, 'a')]
    for cls in (QSyncTask, ExecutableItem):
      with self.assertRaises(TypeError, msg=cls.__name__):
        self._orSkip(lambda: cls(tasks))
    self.assertEqual(seen, [])
