"""
TestLedgerByHandTaskTree tests what of QtTaskTree's part of the ledger
was written by hand on 2026-12-07: Qt's operators '!', '&&' and '||' of
QtTaskTree::ExecutableItem as '~', '&' and '|'; the conversions
'ElseItem::operator ExecutableItem()', 'ThenItem::operator
ExecutableItem()' and 'Forever::operator Group()'; and
'GroupItem.addChildren' with the list it takes, 'QList[GroupItem]'.

What is checked in Python alone runs everywhere. What stands on a ritual
runs against the real target files, and is skipped, saying so, where the
target files here do not have it: the four horsemen build them.

Python has no way yet to make a Then, an Else, a ThenItem, an ElseItem
or a Forever of items, so the tests make them by the rituals of Qt's
constructors taking a list and of 'If >> Then' and 'ThenItem >> Else',
each handed a 'QList[GroupItem]'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestLedgerByHandTaskTree(BaseTest):
  """The items of QtTaskTree written by hand on 2026-12-07."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a task tree wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _call(self, name: str, *args: Any) -> Any:
    """Runs one ritual of QtTaskTree."""
    from cutienator.occult import Rituals
    return self._orSkip(lambda: Rituals.callFrom('QtTaskTree', name, *args))

  def _task(self, seen: List[str], word: str, ok: bool = True) -> Any:
    """Gives a QSyncTask noting 'word' in 'seen' when it runs, done with
    success or with an error as 'ok' says."""
    from cutienator.cute import CuteMixin
    from cutienator.QtTaskTree import QtTaskTree
    task = QtTaskTree.QSyncTask(lambda: seen.append(word) or ok)
    #  Made here, where a missing ritual skips the test.
    self._orSkip(lambda: CuteMixin._valueOf(task))
    return task

  def _run(self, recipe: Any) -> Any:
    """Runs a recipe to its end and gives what it is done with."""
    from cutienator.QtTaskTree import QtTaskTree
    return self._orSkip(lambda: QtTaskTree.QTaskTree.runBlocking(recipe))

  def _items(self, *items: Any) -> Any:
    """Gives the address of a new C++ 'QList<GroupItem>' of the items,
    kept by the test while the list is read."""
    from cutienator.cute import CuteMixin
    from cutienator.QtCore import QList
    from cutienator.QtTaskTree import QtTaskTree
    made = QList[QtTaskTree.GroupItem]([*items])
    self.kept.append(made)
    return self._orSkip(lambda: CuteMixin._valueOf(made))

  def setUp(self) -> None:
    """What a test keeps until it is done."""
    self.kept = []

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QList[GroupItem] and addChildren
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_list_of_group_items_in_python(self) -> None:
    """'QList[GroupItem]' is one class, made with QtTaskTree::GroupItem,
    and refuses anything else as an element before C++."""
    from cutienator.QtCore import QList
    from cutienator.QtTaskTree import QtTaskTree
    specialization = QList[QtTaskTree.GroupItem]
    self.assertIs(specialization, QList[QtTaskTree.GroupItem])
    self.assertIs(specialization.__element_class__, QtTaskTree.GroupItem)
    self.assertEqual(specialization.__element_crossing__, 'value')
    self.assertEqual(specialization._getPartName(), 'QtTaskTree')
    with self.assertRaises(TypeError):
      specialization([5, QtTaskTree.GroupItem()])
    with self.assertRaises(TypeError):
      specialization(['task'])
    with self.assertRaises(TypeError):
      specialization([True])

  def test_list_of_group_items(self) -> None:
    """The list holds copies of what it was made of, and gives copies of
    them back, which Python owns; a Group goes in as the GroupItem it is
    built on, as in C++."""
    from cutienator.QtCore import QList
    from cutienator.QtTaskTree import QtTaskTree
    seen = []
    specialization = QList[QtTaskTree.GroupItem]
    first, second = self._task(seen, 'a'), self._task(seen, 'b')
    made = specialization([first, second, first & second])
    size = self._orSkip(made.size)
    self.assertEqual(size, 3)
    self.assertEqual(len(made), 3)
    for each in made:
      self.assertIs(type(each), QtTaskTree.GroupItem)
      self.assertTrue(each.uglySide.isOwned())
    empty = specialization()
    self.assertEqual(empty.size(), 0)
    empty.append(first)
    self.assertEqual(empty.size(), 1)
    with self.assertRaises(IndexError):
      made.at(3)
    with self.assertRaises(IndexError):
      made.at(-1)
    with self.assertRaises(TypeError):
      made.at(True)
    del made, empty, each
    gc.collect()
    self.assertEqual(seen, [])

  def test_add_children_refusals(self) -> None:
    """'addChildren' refuses anything but a list of GroupItem, a list or
    a tuple, and a list or tuple holding anything else, before C++: the
    item is not even made."""
    from cutienator.QtCore import QList
    from cutienator.QtTaskTree import QtTaskTree
    item = QtTaskTree.GroupItem()
    with self.assertRaises(TypeException):
      item.addChildren(5)
    with self.assertRaises(TypeException):
      item.addChildren({'a': 1})
    with self.assertRaises(TypeException):
      item.addChildren(None)
    with self.assertRaises(TypeException):
      item.addChildren(one for one in ())
    with self.assertRaises(TypeException):
      item.addChildren(QList[int]([1]))
    with self.assertRaises(TypeError):
      item.addChildren([True])
    with self.assertRaises(TypeError):
      item.addChildren(['b', QtTaskTree.GroupItem()])
    with self.assertRaises(TypeError):
      item.addChildren((None,))
    self.assertIsNone(item.__ugly_side__)

  def test_add_children(self) -> None:
    """The items added run after what the group held, in order, from a
    list of Python, a tuple and a 'QList[GroupItem]' alike."""
    from cutienator.QtCore import QList
    from cutienator.QtTaskTree import QtTaskTree
    seen = []
    group = self._orSkip(
        lambda: self._task(seen, 'first') & QtTaskTree.DoneResult.Success)
    group.addChildren([self._task(seen, 'second')])
    group.addChildren((self._task(seen, 'third'),))
    group.addChildren(QList[QtTaskTree.GroupItem](
        [self._task(seen, 'fourth')]))
    group.addChildren([])
    self.assertEqual(self._run(group), QtTaskTree.DoneWith.Success)
    self.assertEqual(seen, ['first', 'second', 'third', 'fourth'])
    del seen[:]
    group.addChildren([self._task(seen, 'fails', False)])
    group.addChildren([self._task(seen, 'never')])
    self.assertEqual(self._run(group), QtTaskTree.DoneWith.Error)
    self.assertEqual(
        seen, ['first', 'second', 'third', 'fourth', 'fails'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The operators
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_operator_refusals(self) -> None:
    """'&' and '|' take an item or a DoneResult on the right and nothing
    else: Python refuses the rest with TypeError, before C++."""
    from cutienator.QtTaskTree import QtTaskTree
    item = QtTaskTree.ExecutableItem()
    for other in (5, 2, -1, True, 1.0, 'x', None, [],
                  QtTaskTree.DoneWith.Success,
                  QtTaskTree.SetupResult.Continue, QtTaskTree.GroupItem()):
      with self.assertRaises(TypeError):
        _ = item & other
      with self.assertRaises(TypeError):
        _ = item | other
    with self.assertRaises(TypeError):
      _ = 5 & item
    with self.assertRaises(TypeError):
      _ = QtTaskTree.DoneResult.Error & item
    with self.assertRaises(TypeError):
      _ = ~QtTaskTree.GroupItem()
    with self.assertRaises(TypeError):
      _ = QtTaskTree.GroupItem() & item
    self.assertIsNone(item.__ugly_side__)

  def test_invert(self) -> None:
    """'~item' is Qt's '!item': a group done with the opposite."""
    from cutienator.QtTaskTree import QtTaskTree
    seen = []
    group = self._orSkip(lambda: ~self._task(seen, 'ok'))
    self.assertIs(type(group), QtTaskTree.Group)
    self.assertTrue(group.uglySide.isOwned())
    self.assertEqual(self._run(group), QtTaskTree.DoneWith.Error)
    self.assertEqual(self._run(~self._task(seen, 'bad', False)),
                     QtTaskTree.DoneWith.Success)
    self.assertEqual(self._run(~~self._task(seen, 'twice')),
                     QtTaskTree.DoneWith.Success)
    self.assertEqual(seen, ['ok', 'bad', 'twice'])

  def test_and(self) -> None:
    """'first & second' is Qt's '&&': both in turn, stopping at the first
    error, done with success only where both are."""
    from cutienator.QtTaskTree import QtTaskTree
    seen = []
    group = self._orSkip(
        lambda: self._task(seen, 'a') & self._task(seen, 'b'))
    self.assertIs(type(group), QtTaskTree.Group)
    self.assertEqual(self._run(group), QtTaskTree.DoneWith.Success)
    self.assertEqual(seen, ['a', 'b'])
    del seen[:]
    group = self._task(seen, 'a', False) & self._task(seen, 'b')
    self.assertEqual(self._run(group), QtTaskTree.DoneWith.Error)
    self.assertEqual(seen, ['a'])
    del seen[:]
    group = self._task(seen, 'a') & self._task(seen, 'b', False)
    self.assertEqual(self._run(group), QtTaskTree.DoneWith.Error)
    self.assertEqual(seen, ['a', 'b'])

  def test_or(self) -> None:
    """'first | second' is Qt's '||': both in turn, stopping at the first
    success, done with an error only where both are."""
    from cutienator.QtTaskTree import QtTaskTree
    seen = []
    group = self._orSkip(
        lambda: self._task(seen, 'a') | self._task(seen, 'b'))
    self.assertIs(type(group), QtTaskTree.Group)
    self.assertEqual(self._run(group), QtTaskTree.DoneWith.Success)
    self.assertEqual(seen, ['a'])
    del seen[:]
    group = self._task(seen, 'a', False) | self._task(seen, 'b')
    self.assertEqual(self._run(group), QtTaskTree.DoneWith.Success)
    self.assertEqual(seen, ['a', 'b'])
    del seen[:]
    group = self._task(seen, 'a', False) | self._task(seen, 'b', False)
    self.assertEqual(self._run(group), QtTaskTree.DoneWith.Error)
    self.assertEqual(seen, ['a', 'b'])

  def test_with_done_result(self) -> None:
    """'item & result' and 'item | result' are Qt's '&&' and '||' with a
    DoneResult: Error after '&' and Success after '|' set what the group
    is done with, the other leaves it as the item is done."""
    from cutienator.QtTaskTree import QtTaskTree
    Success = QtTaskTree.DoneResult.Success
    Error = QtTaskTree.DoneResult.Error
    seen = []
    cases = (
        (True, '&', Success, QtTaskTree.DoneWith.Success),
        (False, '&', Success, QtTaskTree.DoneWith.Error),
        (True, '&', Error, QtTaskTree.DoneWith.Error),
        (False, '|', Success, QtTaskTree.DoneWith.Success),
        (True, '|', Error, QtTaskTree.DoneWith.Success),
        (False, '|', Error, QtTaskTree.DoneWith.Error),
    )
    for ok, how, result, expected in cases:
      task = self._task(seen, how, ok)
      group = self._orSkip(
          lambda: task & result if how == '&' else task | result)
      self.assertIs(type(group), QtTaskTree.Group)
      self.assertEqual(self._run(group), expected, (ok, how, result))
    self.assertEqual(seen, [case[1] for case in cases])

  def test_operators_on_groups(self) -> None:
    """A Group, built on ExecutableItem, takes the operators as well, on
    either side, as in C++."""
    from cutienator.QtTaskTree import QtTaskTree
    seen = []
    left = self._orSkip(lambda: ~~self._task(seen, 'a'))
    right = ~~self._task(seen, 'b')
    for group in (left & right, left | right, left & self._task(seen, 'c'),
                  self._task(seen, 'c') & left, ~left):
      self.assertIs(type(group), QtTaskTree.Group)
    self.assertEqual(self._run(left & right), QtTaskTree.DoneWith.Success)
    self.assertEqual(seen, ['a', 'b'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The conversions
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _thenItem(self, seen: List[str], ok: bool) -> Any:
    """Gives the cute ThenItem of 'If(condition) >> Then{body}', the
    condition done with 'ok'."""
    from cutienator.cute import CuteMixin
    from cutienator.QtTaskTree import QtTaskTree
    ifItem = QtTaskTree.If(self._task(seen, 'if', ok))
    ifAddress = self._orSkip(lambda: CuteMixin._valueOf(ifItem))
    then = self._call(
        'ritual_ZN10QtTaskTree4ThenC1ERK5QListINS_9GroupItemEE',
        self._items(self._task(seen, 'then')))
    address = self._call(
        'ritual_ZN10QtTaskTreersERKNS_2IfERKNS_4ThenE', ifAddress, then)
    self.assertIsNotNone(address)
    return QtTaskTree.ThenItem._cuteAt(address)

  def _elseItem(self, seen: List[str], ok: bool) -> Any:
    """Gives the cute ElseItem of 'If(condition) >> Then{body} >>
    Else{body}', the condition done with 'ok'."""
    from cutienator.cute import CuteMixin
    from cutienator.QtTaskTree import QtTaskTree
    thenItem = self._thenItem(seen, ok)
    otherwise = self._call(
        'ritual_ZN10QtTaskTree4ElseC1ERK5QListINS_9GroupItemEE',
        self._items(self._task(seen, 'else')))
    address = self._call(
        'ritual_ZN10QtTaskTreersERKNS_8ThenItemERKNS_4ElseE',
        CuteMixin._valueOf(thenItem), otherwise)
    self.assertIsNotNone(address)
    return QtTaskTree.ElseItem._cuteAt(address)

  def test_then_item_to_executable_item(self) -> None:
    """'ExecutableItem(thenItem)' is Qt's 'operator ExecutableItem()': the
    item runs the branch its condition chooses."""
    from cutienator.QtTaskTree import QtTaskTree
    seen = []
    thenItem = self._thenItem(seen, True)
    item = self._orSkip(lambda: QtTaskTree.ExecutableItem(thenItem))
    self.assertIs(type(item), QtTaskTree.ExecutableItem)
    self.assertIsNotNone(item.__ugly_side__)
    self.assertTrue(item.uglySide.isOwned())
    self.assertEqual(seen, [])
    done = self._run(item & QtTaskTree.DoneResult.Success)
    self.assertEqual(done, QtTaskTree.DoneWith.Success)
    self.assertEqual(seen, ['if', 'then'])
    del seen[:]
    skipped = QtTaskTree.ExecutableItem(self._thenItem(seen, False))
    self._run(skipped & QtTaskTree.DoneResult.Success)
    self.assertEqual(seen, ['if'])

  def test_else_item_to_executable_item(self) -> None:
    """'ExecutableItem(elseItem)' is Qt's 'operator ExecutableItem()': the
    item runs the 'Then' or the 'Else' its condition chooses."""
    from cutienator.QtTaskTree import QtTaskTree
    seen = []
    elseItem = self._elseItem(seen, False)
    item = self._orSkip(lambda: QtTaskTree.ExecutableItem(elseItem))
    self.assertIs(type(item), QtTaskTree.ExecutableItem)
    self.assertTrue(item.uglySide.isOwned())
    done = self._run(item & QtTaskTree.DoneResult.Success)
    self.assertEqual(done, QtTaskTree.DoneWith.Success)
    self.assertEqual(seen, ['if', 'else'])
    del seen[:]
    taken = QtTaskTree.ExecutableItem(self._elseItem(seen, True))
    self._run(taken & QtTaskTree.DoneResult.Success)
    self.assertEqual(seen, ['if', 'then'])

  def test_items_taken_as_executable_items(self) -> None:
    """A function taking an ExecutableItem takes a ThenItem or an
    ElseItem as C++ does, made one first: 'If(thenItem)'."""
    from cutienator.cute import CuteMixin
    from cutienator.QtTaskTree import QtTaskTree
    seen = []
    thenItem = self._thenItem(seen, True)
    elseItem = self._elseItem(seen, True)
    for item in (thenItem, elseItem):
      made = QtTaskTree.If(item)
      self.assertIsInstance(made, QtTaskTree.If)
      self.assertIsInstance(
          self._orSkip(lambda: CuteMixin._valueOf(made)), int)
    with self.assertRaises(TypeError):
      QtTaskTree.If(5)

  def _forever(self, seen: List[str]) -> Any:
    """Gives a cute Forever of a task noting 'loop' each turn, done with
    an error the third time, which ends the loop."""
    from cutienator.QtTaskTree import QtTaskTree
    from cutienator.cute import CuteMixin
    task = QtTaskTree.QSyncTask(
        lambda: seen.append('loop') or len(seen) < 3)
    self._orSkip(lambda: CuteMixin._valueOf(task))
    address = self._call(
        'ritual_ZN10QtTaskTree7ForeverC1ERK5QListINS_9GroupItemEE',
        self._items(task))
    return QtTaskTree.Forever._cuteOwning(address)

  def test_forever_to_group(self) -> None:
    """'Group(forever)' is Qt's 'operator Group()': the group runs the
    loop until a turn fails."""
    from cutienator.QtTaskTree import QtTaskTree
    seen = []
    forever = self._forever(seen)
    group = self._orSkip(lambda: QtTaskTree.Group(forever))
    self.assertIs(type(group), QtTaskTree.Group)
    self.assertIsNotNone(group.__ugly_side__)
    self.assertTrue(group.uglySide.isOwned())
    self.assertEqual(self._run(group), QtTaskTree.DoneWith.Error)
    self.assertEqual(seen, ['loop'] * 3)
    del seen[:]
    self.assertEqual(self._run(group), QtTaskTree.DoneWith.Error)
    self.assertEqual(seen, ['loop'] * 3)

  def test_forever_taken_as_group(self) -> None:
    """A function taking a Group takes a Forever as C++ does, made one
    first: 'tree.setRecipe(forever)'."""
    from cutienator.QtTaskTree import QtTaskTree
    seen = []
    forever = self._forever(seen)
    self.assertNotIsInstance(forever, QtTaskTree.Group)
    tree = QtTaskTree.QTaskTree()
    self._orSkip(lambda: tree.setRecipe(forever))
    self.assertEqual(seen, [])
    self.assertEqual(tree.runBlocking(), QtTaskTree.DoneWith.Error)
    self.assertEqual(seen, ['loop'] * 3)
    with self.assertRaises(TypeError):
      tree.setRecipe(QtTaskTree.ExecutableItem())
