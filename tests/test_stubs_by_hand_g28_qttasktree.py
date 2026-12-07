"""
TestStubsByHandG28QtTaskTree tests the stub of QtTaskTree written by hand
on 2026-12-06: 'QtTaskTree.ThenItem.conditions', on three rituals written
by hand. They run against the real target files. Where a check stands on a
ritual the target files here do not have yet, it is skipped, saying so:
the four horsemen build them.

Python has no way yet to make a ThenItem, a Then or a list of GroupItem,
so the tests make them by the rituals of Qt's 'If >> Then', 'ThenItem >>
ElseIf', 'ElseIfItem >> Then' and 'Then(const GroupItems &)', the last
handed an empty QList, which in Qt 6 is three words of zero.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestStubsByHandG28QtTaskTree(BaseTest):
  """ThenItem.conditions, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and the empty QList the Then is made of."""
    cls.app = _app()
    cls.emptyList = ctypes.create_string_buffer(
        3 * ctypes.sizeof(ctypes.c_void_p))

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _call(self, name: str, *args: Any) -> Any:
    """Runs one ritual of QtTaskTree."""
    from cutienator.occult import Rituals
    return self._orSkip(lambda: Rituals.callFrom('QtTaskTree', name, *args))

  def _then(self) -> int:
    """Gives the address of a new C++ Then with an empty body."""
    return self._call(
        'ritual_ZN10QtTaskTree4ThenC1ERK5QListINS_9GroupItemEE',
        ctypes.addressof(self.emptyList))

  def _sync(self, seen: list, word: str) -> Any:
    """Gives a QSyncTask noting 'word' in 'seen' when it runs."""
    from cutienator.QtTaskTree import QtTaskTree
    return QtTaskTree.QSyncTask(lambda: seen.append(word))

  def _thenItem(self, seen: list) -> Any:
    """Gives the cute ThenItem of 'If(sync) >> Then{}'."""
    from cutienator.cute import CuteMixin
    from cutienator.QtTaskTree import QtTaskTree
    ifItem = QtTaskTree.If(self._sync(seen, 'if'))
    ifAddress = self._orSkip(lambda: CuteMixin._valueOf(ifItem))
    address = self._call(
        'ritual_ZN10QtTaskTreersERKNS_2IfERKNS_4ThenE',
        ifAddress, self._then())
    self.assertIsNotNone(address)
    return QtTaskTree.ThenItem._cuteAt(address)

  def test_one_branch(self) -> None:
    """'If >> Then' holds one branch: a condition and a body."""
    from cutienator.QtTaskTree import QtTaskTree
    seen = []
    thenItem = self._thenItem(seen)
    found = self._orSkip(thenItem.conditions)
    self.assertIsInstance(found, list)
    self.assertEqual(len(found), 1)
    condition, body = found[0]
    self.assertIsInstance(condition, QtTaskTree.ExecutableItem)
    self.assertIsInstance(body, QtTaskTree.Group)
    self.assertIsInstance(condition.withLog('cond'), QtTaskTree.Group)
    self.assertIsInstance(body.withLog('body'), QtTaskTree.Group)
    run = QtTaskTree.QTaskTree.runBlocking
    self.assertEqual(seen, [])
    done = run(condition.withLog('cond'))
    self.assertEqual(done, QtTaskTree.DoneWith.Success)
    self.assertEqual(seen, ['if'])
    self.assertEqual(run(body), QtTaskTree.DoneWith.Success)
    self.assertEqual(seen, ['if'])
    again = thenItem.conditions()
    self.assertEqual(len(again), 1)
    self.assertIsNot(again[0][0], condition)
    self.assertIsNot(again[0][1], body)
    with self.assertRaises(TypeError):
      thenItem.conditions(0)

  def test_two_branches(self) -> None:
    """'If >> Then >> ElseIf >> Then' holds two branches, in order."""
    from cutienator.cute import CuteMixin
    from cutienator.QtTaskTree import QtTaskTree
    seen = []
    first = self._thenItem(seen)
    self._orSkip(first.conditions)
    elseIf = QtTaskTree.ElseIf(self._sync(seen, 'elif'))
    elseIfItem = self._call(
        'ritual_ZN10QtTaskTreersERKNS_8ThenItemERKNS_6ElseIfE',
        CuteMixin._valueOf(first), CuteMixin._valueOf(elseIf))
    address = self._call(
        'ritual_ZN10QtTaskTreersERKNS_10ElseIfItemERKNS_4ThenE',
        elseIfItem, self._then())
    second = QtTaskTree.ThenItem._cuteAt(address)
    found = second.conditions()
    self.assertEqual(len(found), 2)
    run = QtTaskTree.QTaskTree.runBlocking
    for condition, body in found:
      self.assertIsInstance(condition, QtTaskTree.ExecutableItem)
      self.assertIsInstance(body, QtTaskTree.Group)
      run(condition.withLog('cond'))
    self.assertEqual(seen, ['if', 'elif'])
    self.assertEqual(len(first.conditions()), 1)
    copied = QtTaskTree.ThenItem(second)
    self.assertEqual(len(copied.conditions()), 2)
