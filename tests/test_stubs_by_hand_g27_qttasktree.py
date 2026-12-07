"""
TestStubsByHandG27QtTaskTree tests the stubs of QtTaskTree written by hand
on 2026-12-06: 'GroupItem.groupHandler', 'ElseIfItem.conditions' and
'ElseIfItem.nextCondition', and the inner steps of the three task tree
runners, 'startImpl' and 'enqueueImpl', which take Qt's std::function
types as they are. What is written in Python alone runs everywhere. What
stands on a ritual runs against the real target files, and is skipped,
saying so, where the target files here do not have the ritual yet: the
four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import sys
import time
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class _Opaque:
  """A callable object whose parameters Python cannot read: notes what it
  is called with."""

  __signature__ = 5

  def __init__(self) -> None:
    self.calls = []

  def __call__(self, *args: Any) -> int:
    self.calls.append(args)
    return 7


def _dOf(item: Any) -> int:
  """Gives the address of the shared data of a QtTaskTree::GroupItem, its
  one member 'd', which every copy of it shares."""
  from cutienator.cute import CuteMixin
  return ctypes.c_void_p.from_address(CuteMixin._addressOf(item)).value


class TestStubsByHandG27QtTaskTree(BaseTest):
  """The stubs of QtTaskTree written by hand on 2026-12-06."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants, and a class of objects
    that emit for the tests."""
    from cutienator.QtCore import QObject
    from cutienator.cute import Signal
    cls.app = _app()

    class Emitter(QObject):
      """Emits for the tests."""

      fired = Signal()

    cls.Emitter = Emitter
    cls.never = Emitter()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _spin(self, done: Callable, seconds: float = 3.0) -> bool:
    """Runs Qt's events until 'done' says so or the time is up, and
    gives what 'done' says then."""
    end = time.time() + seconds
    while not done() and time.time() < end:
      self.app.processEvents()
    return done()

  def _settle(self) -> None:
    """Has Qt remove what it was told to remove later, as a task tree
    that is done, and Python what nothing holds any more."""
    from cutienator.QtCore import QCoreApplication, QEvent
    for _ in range(2):
      gc.collect()
      QCoreApplication.sendPostedEvents(
          None, QEvent.Type.DeferredDelete.value)
      self.app.processEvents()
    gc.collect()

  def _recipe(self, ok: bool) -> Any:
    """Gives a recipe that is done at once, with success or with an
    error: a task giving 'ok', in a group with a cancel by a signal
    nothing emits."""
    from cutienator.QtTaskTree import QtTaskTree
    task = QtTaskTree.QSyncTask(lambda: ok)
    return self._orSkip(lambda: task.withCancel(lambda: self.never.fired))

  def _slow(self, go: Any) -> Any:
    """Gives a recipe that is done when 'go' emits 'fired'."""
    from cutienator.QtTaskTree import QtTaskTree
    task = QtTaskTree.QSyncTask(lambda: True)
    return self._orSkip(lambda: task.withAccept(lambda: go.fired))

  def _runners(self) -> List[Tuple[Any, Callable]]:
    """Gives a new runner of each of the three classes, with its inner
    step."""
    from cutienator.QtTaskTree import QtTaskTree
    single = QtTaskTree.QSingleTaskTreeRunner()
    parallel = QtTaskTree.QParallelTaskTreeRunner()
    sequential = QtTaskTree.QSequentialTaskTreeRunner()
    return [(single, single.startImpl), (parallel, parallel.startImpl),
            (sequential, sequential.enqueueImpl)]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  In Python alone   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_impl_handlers_in_python(self) -> None:
    """The handlers of the inner steps take the whole form of Qt's
    std::function types: the task tree, the task tree and the DoneWith;
    what they give is let go; None is the empty handler; anything else
    is refused before Qt."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtTaskTree import QtTaskTree
    implHandlers = QtTaskTree.QSingleTaskTreeRunner._implHandlers
    self.assertEqual(implHandlers(None, None), (None, None))
    seen = []
    setup, done = implHandlers(
        lambda tree: seen.append(tree) or 'given',
        lambda tree, result: seen.append((tree, result)) or 5)
    self.assertIsNone(setup('tree'))
    self.assertIsNone(done('tree', QtTaskTree.DoneWith.Error))
    self.assertEqual(
        seen, ['tree', ('tree', QtTaskTree.DoneWith.Error)])
    self.assertIsNone(implHandlers(None, print)[0])
    self.assertIsNone(implHandlers(print, None)[1])
    opaque = _Opaque()
    setup, done = implHandlers(opaque, opaque)
    setup('tree')
    done('tree', 'result')
    self.assertEqual(opaque.calls, [('tree',), ('tree', 'result')])
    setup, done = implHandlers(
        lambda *args: seen.append(args), lambda tree, result=None: None)
    setup('again')
    self.assertEqual(seen[-1], ('again',))
    for wrong in ((lambda: None, None), (None, lambda: None),
                  (None, lambda tree: None),
                  (lambda tree, more: None, None),
                  (None, lambda tree, result, more: None)):
      with self.assertRaises(TypeError):
        implHandlers(*wrong)
    for wrong in ((5, None), (None, 'done')):
      with self.assertRaises(TypeException):
        implHandlers(*wrong)

  def test_impl_refusals_before_qt(self) -> None:
    """A wrong argument to an inner step never reaches C++: all four are
    given, the recipe is a Group, the handlers fit, callDone is a
    CallDone."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtTaskTree import QtTaskTree
    Group, Flag = QtTaskTree.Group, QtTaskTree.CallDoneFlag
    recipe = Group.__new__(Group)
    for runner, run in self._runners():
      for wrong in ((), (recipe,), (recipe, None), (recipe, None, None),
                    (5, None, None, Flag.Always),
                    (QtTaskTree.ExecutableItem(), None, None, Flag.Always),
                    (recipe, None, None, Flag.Always, 5)):
        with self.assertRaises(DispatchException):
          run(*wrong)
      for wrong in ((recipe, None, None, 7), (recipe, None, None, None),
                    (recipe, 5, None, Flag.Always),
                    (recipe, None, 'done', Flag.Always)):
        with self.assertRaises(TypeException):
          run(*wrong)
      for wrong in ((recipe, lambda: None, None, Flag.Always),
                    (recipe, None, lambda tree: None, Flag.Always),
                    (recipe, None, lambda: None, Flag.Always)):
        with self.assertRaises(TypeError):
          run(*wrong)
      self.assertFalse(self._orSkip(runner.isRunning))

  def test_group_handler_refusals(self) -> None:
    """'groupHandler' takes a GroupHandler alone, refused before Qt
    otherwise."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtTaskTree import QtTaskTree
    GroupItem = QtTaskTree.GroupItem
    for wrong in ((), (None,), (5,), (GroupItem.TaskHandler(),),
                  (GroupItem.GroupHandler(), 5)):
      with self.assertRaises(DispatchException):
        GroupItem.groupHandler(*wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Against the target files   # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_group_handler(self) -> None:
    """'groupHandler' gives a new GroupItem Python owns and removes, as
    many times as asked."""
    from cutienator.QtTaskTree import QtTaskTree
    GroupItem = QtTaskTree.GroupItem
    handler = GroupItem.GroupHandler()
    self._orSkip(lambda: setattr(
        handler, 'm_callDoneFlags', QtTaskTree.CallDoneFlag.OnError))
    item = self._orSkip(lambda: GroupItem.groupHandler(handler))
    self.assertIsInstance(item, GroupItem)
    self.assertTrue(item.uglySide.isOwned())
    self.assertIsNot(item, GroupItem.groupHandler(handler))
    self.assertNotEqual(_dOf(item), 0)
    self.assertEqual(
        handler.m_callDoneFlags, QtTaskTree.CallDoneFlag.OnError)
    copy = GroupItem(item)
    self.assertEqual(_dOf(copy), _dOf(item))
    for _ in range(50):
      GroupItem.groupHandler(GroupItem.GroupHandler())
    del item
    gc.collect()
    self.assertNotEqual(_dOf(copy), 0)

  def _elseIfItem(self) -> Tuple[Any, Any, Any]:
    """Gives an ElseIfItem of 'If (first) >> Then {} >> ElseIf (second)',
    made by Qt's two operators by their rituals, with the two conditions.
    The 'Then' is made of an empty list of items: Qt's empty QList, all
    of whose three members are zero."""
    from cutienator.cute import CuteMixin
    from cutienator.occult import Rituals
    from cutienator.QtTaskTree import QtTaskTree
    first, second = QtTaskTree.ExecutableItem(), QtTaskTree.ExecutableItem()
    nothing = ctypes.create_string_buffer(3 * ctypes.sizeof(ctypes.c_void_p))
    then = self._orSkip(lambda: Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZN10QtTaskTree4ThenC1ERK5QListINS_9GroupItemEE',
        ctypes.addressof(nothing)))
    thenItem = Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTreersERKNS_2IfERKNS_4ThenE',
        CuteMixin._valueOf(QtTaskTree.If(first)), then)
    address = Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTreersERKNS_8ThenItemERKNS_6ElseIfE',
        thenItem, CuteMixin._valueOf(QtTaskTree.ElseIf(second)))
    return QtTaskTree.ElseIfItem._cuteAt(address), first, second

  def test_else_if_item(self) -> None:
    """'conditions' gives the branch of the 'If', its condition and its
    body; 'nextCondition' the condition of the 'ElseIf'; each a copy
    Python owns, sharing the data of what was given, as C++ copies
    do."""
    from cutienator.QtTaskTree import QtTaskTree
    item, first, second = self._elseIfItem()
    branches = self._orSkip(item.conditions)
    self.assertIsInstance(branches, list)
    self.assertEqual(len(branches), 1)
    condition, body = branches[0]
    self.assertIsInstance(condition, QtTaskTree.ExecutableItem)
    self.assertIsInstance(body, QtTaskTree.Group)
    self.assertTrue(condition.uglySide.isOwned())
    self.assertTrue(body.uglySide.isOwned())
    self.assertNotEqual(_dOf(first), _dOf(second))
    self.assertEqual(_dOf(condition), _dOf(first))
    following = item.nextCondition()
    self.assertIsInstance(following, QtTaskTree.ExecutableItem)
    self.assertTrue(following.uglySide.isOwned())
    self.assertEqual(_dOf(following), _dOf(second))
    copy = QtTaskTree.ElseIfItem(item)
    self.assertEqual(_dOf(copy.nextCondition()), _dOf(second))
    self.assertEqual(_dOf(copy.conditions()[0][0]), _dOf(first))
    for _ in range(50):
      item.conditions()
      item.nextCondition()
    del condition, body, following, branches
    gc.collect()
    self.assertEqual(_dOf(item.nextCondition()), _dOf(second))

  def test_impl_runs(self) -> None:
    """Each inner step calls the setup handler with the task tree about
    to start and the done handler with the task tree and the DoneWith;
    what they give is let go; None is no handler; the done handler is
    called for what callDone names."""
    from cutienator.QtTaskTree import QtTaskTree
    Flag, DoneWith = QtTaskTree.CallDoneFlag, QtTaskTree.DoneWith
    QTaskTree = QtTaskTree.QTaskTree
    good, bad = self._recipe(True), self._recipe(False)
    for runner, run in self._runners():
      seen = []
      self._orSkip(lambda: run(
          good, lambda tree: seen.append(('setup', tree)) or 1,
          lambda tree, result: seen.append(('done', tree, result)) or 2,
          Flag.Always))
      self.assertEqual([each[0] for each in seen], ['setup', 'done'])
      self.assertIsInstance(seen[0][1], QTaskTree)
      self.assertIsInstance(seen[1][1], QTaskTree)
      self.assertIs(seen[1][2], DoneWith.Success)
      self.assertIsNone(run(good, None, None, Flag.Always))
      seen.clear()
      run(bad, None, lambda tree, result: seen.append(result), Flag.Always)
      self.assertEqual(seen, [DoneWith.Error])
      seen.clear()
      run(bad, None, lambda tree, result: seen.append(result),
          Flag.OnSuccess)
      run(good, None, lambda tree, result: seen.append(result), Flag.Never)
      self.assertEqual(seen, [])
      opaque = _Opaque()
      run(good, opaque, opaque, Flag.OnSuccess)
      self.assertEqual([len(args) for args in opaque.calls], [1, 2])
      self.assertIs(opaque.calls[1][1], DoneWith.Success)
      go = self.Emitter()
      canceled = []
      run(self._slow(go), None, lambda tree, result: canceled.append(
          result), Flag.OnCancel)
      self.assertTrue(runner.isRunning())
      runner.cancel()
      self.assertEqual(canceled, [DoneWith.Cancel])
      self.assertFalse(runner.isRunning())
      self._settle()

  def test_impl_handler_raises(self) -> None:
    """What a handler of an inner step raises is raised where Python
    was."""
    def fail(*args: Any) -> None:
      raise ValueError('raised by a handler of an inner step')

    from cutienator.QtTaskTree import QtTaskTree
    Flag = QtTaskTree.CallDoneFlag
    good = self._recipe(True)
    for runner, run in self._runners():
      with self.assertRaises(ValueError):
        self._orSkip(lambda: run(good, fail, None, Flag.Always))
      with self.assertRaises(ValueError):
        run(good, None, fail, Flag.Always)
      self.assertFalse(runner.isRunning())
      self._settle()
