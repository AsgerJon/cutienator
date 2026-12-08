"""
TestFunctionTemplatesRestTaskTree tests the templates of QtTaskTree that
take a function of the caller, written by hand on 2026-12-06: any callable
of Python is taken as a handler, as 'Group::onGroupSetup(handler)' is
'Group.onGroupSetup(handler)', and the object with a signal that a getter
of 'withCancel' and 'withAccept' gives is the signal read through its
object. What is written in Python alone runs everywhere. What stands on a
ritual runs against the real target files, and is skipped, saying so,
where the target files do not have the ritual yet: the four horsemen build
them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import time
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Iterable, List, Tuple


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

  def __call__(self, *args: Any) -> None:
    self.calls.append(args)


class TestFunctionTemplatesRestTaskTree(BaseTest):
  """A handler of the caller handed to QtTaskTree."""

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
      told = Signal(int, str)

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

  def _keptCount(self) -> int:
    """Gives how many functions of Python are kept for QtTaskTree."""
    from cutienator.QtTaskTree import _qt_task_tree__executable_item
    state = vars(_qt_task_tree__executable_item).get('__kept_for_qt__')
    return 0 if state is None else len(state[0])

  def _group(self, item: Any) -> Any:
    """Gives a group that runs an item and is done as the item is: the
    item with a cancel by a signal nothing emits."""
    return self._orSkip(lambda: item.withCancel(lambda: self.never.fired))

  def _quick(self, seen: List[Any]) -> Any:
    """Gives a recipe that notes 'ran' in 'seen' and is done at once."""
    from cutienator.QtTaskTree import QtTaskTree
    return self._group(QtTaskTree.QSyncTask(lambda: seen.append('ran')))

  def _slow(self, go: Any) -> Any:
    """Gives a recipe that is done when 'go' emits 'fired'."""
    from cutienator.QtTaskTree import QtTaskTree
    task = QtTaskTree.QSyncTask(lambda: True)
    return self._orSkip(lambda: task.withAccept(lambda: go.fired))

  def _start(self, recipe: Any) -> Tuple[Any, List[Any]]:
    """Starts a recipe in a task tree, and gives the tree with the list
    that gets what the tree is done with."""
    from cutienator.QtTaskTree import QtTaskTree
    tree = QtTaskTree.QTaskTree(recipe)
    results = []
    tree.done.connect(lambda result: results.append(result))
    tree.start()
    return tree, results

  def _run(self, recipe: Any, emitting: Iterable[Any] = ()) -> Any:
    """Runs a recipe in a task tree, emits the signals given once it
    runs, and gives what the tree is done with."""
    tree, results = self._start(recipe)
    for signal in emitting:
      signal.emit()
    self.assertTrue(self._spin(lambda: bool(results)))
    return results[0]

  def _runCanceled(self, items: Iterable[Any]) -> Any:
    """Runs the items as the recipe after a cancel: an item waiting for a
    signal is canceled by another. Gives what the tree is done with."""
    go, stop = self.Emitter(), self.Emitter()
    recipe = self._slow(go).withCancel(lambda: stop.fired, items)
    return self._run(recipe, (stop.fired,))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  In Python alone: the inner steps and the refusals   # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_wrap_group_setup(self) -> None:
    """The handler Qt keeps for a group setup handler: called with
    nothing, a SetupResult given as it is and nothing as Continue; what
    C++ refuses refused."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtTaskTree import QtTaskTree
    Group, SetupResult = QtTaskTree.Group, QtTaskTree.SetupResult
    calls = []
    wrapped = Group.wrapGroupSetup(lambda: calls.append('called'))
    self.assertIs(wrapped(), SetupResult.Continue)
    self.assertEqual(calls, ['called'])
    for member in (SetupResult.Continue, SetupResult.StopWithSuccess,
                   SetupResult.StopWithError):
      self.assertIs(Group.wrapGroupSetup(lambda: member)(), member)
    self.assertIs(
        Group.wrapGroupSetup(lambda *args: calls.append(args))(),
        SetupResult.Continue)
    self.assertEqual(calls[-1], ())
    for giving in (True, 0, 'Continue', QtTaskTree.DoneResult.Success):
      with self.assertRaises(TypeError):
        Group.wrapGroupSetup(lambda: giving)()
    with self.assertRaises(TypeError):
      Group.wrapGroupSetup(lambda result: None)
    for wrong in ((5,), (None,), (SetupResult.Continue,), ()):
      with self.assertRaises(DispatchException):
        Group.wrapGroupSetup(*wrong)

  def test_wrap_group_done(self) -> None:
    """The handler Qt keeps for a group done handler: called with the
    DoneWith or with nothing; a DoneResult, a bool and nothing turned as
    Qt turns them; a DoneResult in the place of a function; what C++
    refuses refused."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtTaskTree import QtTaskTree
    Group = QtTaskTree.Group
    DoneResult, DoneWith = QtTaskTree.DoneResult, QtTaskTree.DoneWith
    ok, bad = DoneResult.Success, DoneResult.Error
    every = (DoneWith.Success, DoneWith.Error, DoneWith.Cancel)
    plans = (
        (bad, (bad, bad, bad)),
        (ok, (ok, ok, ok)),
        (lambda: None, (ok, bad, bad)),
        (lambda result: None, (ok, bad, bad)),
        (lambda: True, (ok, ok, ok)),
        (lambda result: False, (bad, bad, bad)),
        (lambda: bad, (bad, bad, bad)),
        (lambda result: ok, (ok, ok, ok)),
        (lambda result: result is DoneWith.Cancel, (bad, bad, ok)),
    )
    for handler, expected in plans:
      wrapped = Group.wrapGroupDone(handler)
      for result, giving in zip(every, expected):
        self.assertIs(wrapped(result), giving)
    seen = []
    Group.wrapGroupDone(seen.append)(DoneWith.Cancel)
    Group.wrapGroupDone(lambda *args: seen.append(args))(DoneWith.Error)
    self.assertEqual(seen, [DoneWith.Cancel, (DoneWith.Error,)])
    for giving in (1, 0, 'Success', QtTaskTree.SetupResult.Continue):
      with self.assertRaises(TypeError):
        Group.wrapGroupDone(lambda: giving)(DoneWith.Success)
    with self.assertRaises(TypeError):
      Group.wrapGroupDone(lambda result, more: None)
    for wrong in ((None,), ('neither',), (True,), (5,), ()):
      with self.assertRaises(DispatchException):
        Group.wrapGroupDone(*wrong)

  def test_wrap_handler_of_a_sync_task(self) -> None:
    """The handler a QSyncTask keeps is the handler itself, once it can
    be called with nothing."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtTaskTree import QtTaskTree
    QSyncTask = QtTaskTree.QSyncTask

    def handler() -> bool:
      return True

    self.assertIs(QSyncTask._wrapHandler(handler), handler)
    self.assertIs(QSyncTask._wrapHandler(print), print)
    with self.assertRaises(TypeError):
      QSyncTask._wrapHandler(lambda result: True)
    for wrong in ((5,), (None,), ()):
      with self.assertRaises(DispatchException):
        QSyncTask._wrapHandler(*wrong)
    for wrong in ((5,), (None,), (lambda result: True,)):
      with self.assertRaises((DispatchException, TypeError)):
        QSyncTask(*wrong)

  def test_how_many_arguments_a_handler_takes(self) -> None:
    """The most a function can be called with, down to none: a plain
    function, one taking any number, a cute function of overloads as a
    signal counts it, a callable Python cannot read; what can be called
    in no way, and what cannot be called, refused."""
    from worktoy.dispatch import overload
    from worktoy.mcls import BaseObject
    from worktoy.waitaminute import TypeException
    from cutienator.QtTaskTree import QtTaskTree
    count = QtTaskTree.ExecutableItem._countTaken

    class Taker(BaseObject):
      """Takes one or two numbers."""

      @overload(int)
      @overload(int, int)
      def take(self, *args: int) -> None:
        """Takes them."""

    self.assertEqual(count(lambda: None, 2, 'x'), 0)
    self.assertEqual(count(lambda a: None, 2, 'x'), 1)
    self.assertEqual(count(lambda a, b: None, 2, 'x'), 2)
    self.assertEqual(count(lambda a, b=None: None, 2, 'x'), 2)
    self.assertEqual(count(lambda a=None: None, 2, 'x'), 1)
    self.assertEqual(count(lambda *args: None, 2, 'x'), 2)
    self.assertEqual(count(lambda *args: None, 0, 'x'), 0)
    self.assertEqual(count(print, 1, 'x'), 1)
    taker = Taker()
    self.assertEqual(count(taker.take, 2, 'x'), 2)
    self.assertEqual(count(taker.take, 1, 'x'), 1)
    with self.assertRaises(TypeError):
      count(taker.take, 0, 'a cute function none of whose forms fits')
    self.assertEqual(count(_Opaque(), 2, 'x'), 2)
    self.assertEqual(count(_Opaque(), 0, 'x'), 0)
    with self.assertRaises(TypeError) as refusal:
      count(lambda a, b, c: None, 2, 'a handler of the test')
    self.assertIn('a handler of the test', str(refusal.exception))
    with self.assertRaises(TypeError):
      count(lambda a, *, key: None, 1, 'x')
    for wrong in (5, None, 'print'):
      with self.assertRaises(TypeException):
        count(wrong, 1, 'x')

  def test_connect_wrapper_in_python(self) -> None:
    """What 'connectWrapper' gives is a function; a getter that cannot be
    called with nothing is refused at once, and one giving anything but
    a signal read through its object when Qt calls."""
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtTaskTree import QtTaskTree
    Item = QtTaskTree.ExecutableItem
    emitter = self.Emitter()
    self.assertTrue(callable(Item.connectWrapper(lambda: emitter.fired)))
    with self.assertRaises(TypeError):
      Item.connectWrapper(lambda sender: emitter.fired)
    for wrong in ((5,), (None,), (emitter.fired,), ()):
      with self.assertRaises(DispatchException):
        Item.connectWrapper(*wrong)
    for giving in (5, None, emitter, (emitter, 'fired')):
      with self.assertRaises(TypeError):
        Item.connectWrapper(lambda: giving)(None, None)
    with self.assertRaises(TypeError):
      Item.connectWrapper(lambda: self.Emitter.fired)(None, None)

  def test_tree_handlers_in_python(self) -> None:
    """What the task tree runners make of their handlers: nothing of
    None; what can be called in none of Qt's ways, what cannot be called
    and a hint that cannot be read refused."""
    from worktoy.waitaminute import TypeException
    from cutienator.QtTaskTree import QtTaskTree
    Runner = QtTaskTree.QSingleTaskTreeRunner
    wrapSetup = Runner._wrapTreeSetupHandler
    wrapDone = Runner._wrapTreeDoneHandler
    self.assertIsNone(wrapSetup(None))
    self.assertIsNone(wrapDone(None))
    for handler in (lambda: None, lambda tree: None, print, _Opaque()):
      self.assertTrue(callable(wrapSetup(handler)))
    for handler in (lambda: None, lambda tree: None, print, _Opaque(),
                    lambda tree, result: None):
      self.assertTrue(callable(wrapDone(handler)))
    with self.assertRaises(TypeError):
      wrapSetup(lambda tree, result: None)
    with self.assertRaises(TypeError):
      wrapDone(lambda tree, result, more: None)
    for wrong in (5, 'print', QtTaskTree.DoneWith.Success):
      with self.assertRaises(TypeException):
        wrapSetup(wrong)
      with self.assertRaises(TypeException):
        wrapDone(wrong)

    def unreadable(result: Any) -> None:
      """Its hint names nothing."""

    unreadable.__annotations__ = dict(result='Nowhere.DoneWith')
    with self.assertRaises(TypeError) as refusal:
      wrapDone(unreadable)
    self.assertIn('Nowhere.DoneWith', str(refusal.exception))

  def test_tree_done_handler_of_the_done_with_alone(self) -> None:
    """A tree done handler is handed the DoneWith alone where C++ would
    pick that form: a cute function of overloads whose form of one
    argument takes it, and an object whose '__call__' is hinted so in
    its own module; a cute function none of whose forms fits refused."""
    from worktoy.dispatch import overload
    from worktoy.mcls import BaseObject
    from cutienator.QtTaskTree import QtTaskTree
    Runner, DoneWith = QtTaskTree.QSingleTaskTreeRunner, QtTaskTree.DoneWith
    seen = []

    class Taker(BaseObject):
      """Takes what a handler of a task tree runner is handed."""

      @overload(DoneWith)
      def done(self, result: Any) -> None:
        """Notes the DoneWith."""
        seen.append(result)

      @overload(object)
      def anything(self, given: Any) -> None:
        """Notes what it is handed, the task tree as C++ picks it."""
        seen.append(given)

      @overload(int, int, int)
      def three(self, *args: int) -> None:
        """Takes three numbers, which no handler is handed."""

    #  A module of its own, where the hint names what it reads.
    space = dict(QtTaskTree=QtTaskTree, seen=seen)
    exec(compile(
        "class Called:\n"
        "  def __call__(self, result: 'QtTaskTree.DoneWith') -> None:\n"
        "    seen.append(result)\n", 'called', 'exec'), space)
    taker = Taker()
    #  No task tree is at the address None, which Qt never hands over.
    for handler in (taker.done, space['Called']()):
      Runner._wrapTreeDoneHandler(handler)(None, DoneWith.Cancel.value)
    Runner._wrapTreeDoneHandler(taker.anything)(None, DoneWith.Error.value)
    self.assertEqual(seen, [DoneWith.Cancel, DoneWith.Cancel, None])
    with self.assertRaises(TypeError):
      Runner._wrapTreeSetupHandler(taker.three)
    with self.assertRaises(TypeError):
      Runner._wrapTreeDoneHandler(taker.three)

  def test_refusals_before_qt(self) -> None:
    """A wrong argument never reaches C++: what is no recipe, no handler
    and no CallDone for a runner, and what is no item in the recipe
    after a cancel."""
    from worktoy.waitaminute import TypeException
    from worktoy.waitaminute.dispatch import DispatchException
    from cutienator.QtTaskTree import QtTaskTree
    Group, Flag = QtTaskTree.Group, QtTaskTree.CallDoneFlag
    recipe = Group.__new__(Group)
    plans = (
        (QtTaskTree.QSingleTaskTreeRunner(), 'start'),
        (QtTaskTree.QParallelTaskTreeRunner(), 'start'),
        (QtTaskTree.QSequentialTaskTreeRunner(), 'enqueue'),
    )
    for runner, name in plans:
      run = getattr(runner, name)
      for wrong in ((), (5,), (None,), (QtTaskTree.ExecutableItem(),),
                    (recipe, None, None, Flag.Always, 5)):
        with self.assertRaises(DispatchException):
          run(*wrong)
      for wrong in ((recipe, None, None, 7), (recipe, None, None, None),
                    (recipe, 5), (recipe, None, 'done'),
                    (recipe, 5, None, Flag.Always)):
        with self.assertRaises(TypeException):
          run(*wrong)
      for wrong in ((recipe, lambda tree, result: None),
                    (recipe, None, lambda tree, result, more: None)):
        with self.assertRaises(TypeError):
          run(*wrong)
    item = QtTaskTree.ExecutableItem()
    for wrong in ([5], [None], 'ab', [Group.__new__(Group), self.never]):
      with self.assertRaises(TypeException):
        item.withCancel(lambda: self.never.fired, wrong)
    for wrong in ((), (5,), (lambda: self.never.fired, 5),
                  (lambda: self.never.fired, None)):
      with self.assertRaises(DispatchException):
        item.withCancel(*wrong)
    for wrong in ((), (5,), (None,)):
      with self.assertRaises(DispatchException):
        item.withAccept(*wrong)
    for wrong in ((), (5,), (None,), (print, 'never'), (print, None)):
      with self.assertRaises(DispatchException):
        Group.onGroupDone(*wrong)
    for wrong in ((), (5,), (None,), (print, Flag.Always)):
      with self.assertRaises(DispatchException):
        Group.onGroupSetup(*wrong)

  def test_nothing_kept_without_a_ritual(self) -> None:
    """Where a machine has no such ritual, the call says so and no
    function is kept for a Qt that took none."""
    from cutienator.QtTaskTree import QtTaskTree
    before = self._keptCount()
    with self.assertRaises(NotImplementedError):
      QtTaskTree.ExecutableItem._keepForQt(
          'ritual_cute_no_such_ritual', print, None, (None,))
    self.assertEqual(self._keptCount(), before)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QSyncTask(handler)   # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_sync_task(self) -> None:
    """Qt calls the handler as the task runs, once for each run, and the
    task is done with what it gives: a DoneResult, a bool, nothing."""
    from cutienator.QtTaskTree import QtTaskTree
    QSyncTask = QtTaskTree.QSyncTask
    DoneResult, DoneWith = QtTaskTree.DoneResult, QtTaskTree.DoneWith
    calls = []
    task = QSyncTask(lambda: calls.append('ran'))
    recipe = self._group(task)
    self.assertEqual(calls, [])
    self.assertIs(self._run(recipe), DoneWith.Success)
    self.assertIs(self._run(recipe), DoneWith.Success)
    self.assertEqual(calls, ['ran', 'ran'])
    self.assertIs(self._run(self._group(QSyncTask(task))), DoneWith.Success)
    self.assertEqual(len(calls), 3)
    plans = (
        (lambda: True, DoneWith.Success),
        (lambda: False, DoneWith.Error),
        (lambda: DoneResult.Success, DoneWith.Success),
        (lambda: DoneResult.Error, DoneWith.Error),
        (lambda: None, DoneWith.Success),
        (lambda *args: calls.append(args), DoneWith.Success),
        (lambda name='kept': calls.append(name), DoneWith.Success),
    )
    for handler, expected in plans:
      self.assertIs(self._run(self._group(QSyncTask(handler))), expected)
    self.assertEqual(calls[-2:], [(), 'kept'])

  def test_sync_task_raises_and_lets_go(self) -> None:
    """What the handler raises, and TypeError where it gives what Qt
    does not take, is raised where Python was, and the task is done with
    an error; the handler is held as long as a copy of the task lives."""
    from cutienator.QtTaskTree import QtTaskTree
    QSyncTask, DoneWith = QtTaskTree.QSyncTask, QtTaskTree.DoneWith

    def fail() -> None:
      raise ValueError('raised in the task')

    recipe = self._group(QSyncTask(fail))
    tree = QtTaskTree.QTaskTree(recipe)
    results = []
    tree.done.connect(lambda result: results.append(result))
    with self.assertRaises(ValueError):
      tree.start()
    self.assertEqual(results, [DoneWith.Error])
    for giving in (5, 'Success', QtTaskTree.SetupResult.Continue):
      wrong = QtTaskTree.QTaskTree(self._group(QSyncTask(lambda: giving)))
      with self.assertRaises(TypeError):
        wrong.start()

    def handler() -> bool:
      return True

    held = weakref.ref(handler)
    task = QSyncTask(handler)
    del handler
    del wrong
    self._settle()
    self.assertIsNotNone(held())
    before = self._keptCount()
    copy = QSyncTask(task)
    copy.uglySide
    self.assertEqual(self._keptCount(), before + 1)
    del task
    gc.collect()
    self.assertIsNotNone(held())
    self.assertIs(self._run(self._group(copy)), DoneWith.Success)
    del copy
    self._settle()
    self.assertIsNone(held())
    self.assertEqual(self._keptCount(), before)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  ExecutableItem.withAccept, withCancel, connectWrapper   # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_with_accept(self) -> None:
    """The group waits for the signal its getter gives: a signal of a
    program and one Qt declares, connected as the task starts and
    queued, so an emission before the start is not seen and one after it
    is taken with the next events."""
    from cutienator.QtCore import QTimer
    from cutienator.QtTaskTree import QtTaskTree
    DoneWith = QtTaskTree.DoneWith
    go, calls = self.Emitter(), []

    def getter() -> Any:
      calls.append('asked')
      return go.fired

    task = QtTaskTree.QSyncTask(lambda: calls.append('ran'))
    recipe = self._orSkip(lambda: task.withAccept(getter))
    self.assertIsInstance(recipe, QtTaskTree.Group)
    self.assertEqual(calls, [])
    go.fired.emit()
    tree, results = self._start(recipe)
    self.assertEqual(calls, ['asked', 'ran'])
    self.assertFalse(self._spin(lambda: bool(results), 0.05))
    self.assertTrue(tree.isRunning())
    go.fired.emit()
    self.assertEqual(results, [])
    self.assertTrue(self._spin(lambda: bool(results)))
    self.assertEqual(results, [DoneWith.Success])
    self.assertIs(self._run(recipe, (go.fired,)), DoneWith.Success)
    self.assertEqual(calls, ['asked', 'ran'] * 2)
    failing = QtTaskTree.QSyncTask(lambda: False)
    self.assertIs(
        self._run(failing.withAccept(lambda: go.fired)), DoneWith.Error)
    told = QtTaskTree.QSyncTask(lambda: True).withAccept(lambda: go.told)
    tree, results = self._start(told)
    go.told.emit(7, 'seven')
    self.assertTrue(self._spin(lambda: bool(results)))
    self.assertEqual(results, [DoneWith.Success])
    timer = QTimer()
    timer.setSingleShot(True)
    timer.setInterval(5)
    timed = QtTaskTree.QSyncTask(lambda: True).withAccept(
        lambda: timer.timeout)
    tree, results = self._start(timed)
    self.assertEqual(results, [])
    timer.start()
    self.assertTrue(self._spin(lambda: bool(results)))
    self.assertEqual(results, [DoneWith.Success])

  def test_with_cancel(self) -> None:
    """The signal cancels the item, the recipe after a cancel runs, and
    the group is done with an error; with the item done first, the group
    is done as the item is and that recipe is skipped. The recipe is any
    iterable of items, and may be left out."""
    from cutienator.QtTaskTree import QtTaskTree
    DoneWith, QSyncTask = QtTaskTree.DoneWith, QtTaskTree.QSyncTask
    go, stop, seen = self.Emitter(), self.Emitter(), []
    after = QSyncTask(lambda: seen.append('after'))
    recipe = self._slow(go).withCancel(lambda: stop.fired, [after])
    self.assertIsInstance(recipe, QtTaskTree.Group)
    tree, results = self._start(recipe)
    stop.fired.emit()
    self.assertEqual((results, seen), ([], []))
    self.assertTrue(self._spin(lambda: bool(results)))
    self.assertEqual((results, seen), ([DoneWith.Error], ['after']))
    self.assertIs(self._run(recipe, (go.fired,)), DoneWith.Success)
    self.assertEqual(seen, ['after'])
    for items in ((after, after), (item for item in (after,)), []):
      seen.clear()
      count = len([*items]) if isinstance(items, (list, tuple)) else 1
      canceled = self._slow(go).withCancel(lambda: stop.fired, items)
      self.assertIs(self._run(canceled, (stop.fired,)), DoneWith.Error)
      self.assertEqual(seen, ['after'] * count)
    bare = self._slow(go).withCancel(lambda: stop.fired)
    self.assertIs(self._run(bare, (stop.fired,)), DoneWith.Error)
    self.assertIs(self._run(bare, (go.fired,)), DoneWith.Success)

  def test_getter_raises_and_lets_go(self) -> None:
    """What a getter raises as the task starts, and TypeError where it
    gives no signal read through its object, is raised where Python was;
    Qt refusing to connect raises too; the getter is held as long as a
    copy of the group lives."""
    from cutienator.QtTaskTree import QtTaskTree
    QSyncTask = QtTaskTree.QSyncTask
    go = self.Emitter()

    def fail() -> Any:
      raise KeyError('raised by the getter')

    task = QSyncTask(lambda: True)
    for getter, raised in ((fail, KeyError), (lambda: 5, TypeError),
                           (lambda: self.Emitter.fired, TypeError)):
      for make in (task.withAccept, task.withCancel):
        tree = QtTaskTree.QTaskTree(self._orSkip(lambda: make(getter)))
        with self.assertRaises(raised):
          tree.start()
    connect = QtTaskTree.ExecutableItem.connectWrapper(lambda: go.fired)
    with self.assertRaises(RuntimeError):
      self._orSkip(lambda: connect(None, None))

    def getter() -> Any:
      return go.fired

    held = weakref.ref(getter)
    del tree
    self._settle()
    before = self._keptCount()
    accepting, canceling = task.withAccept(getter), task.withCancel(getter)
    del getter
    gc.collect()
    self.assertIsNotNone(held())
    self.assertEqual(self._keptCount(), before + 2)
    del accepting
    gc.collect()
    self.assertIsNotNone(held())
    copy = QtTaskTree.Group(canceling)
    copy.uglySide
    del canceling
    gc.collect()
    self.assertIsNotNone(held())
    del copy
    gc.collect()
    self.assertIsNone(held())
    self.assertEqual(self._keptCount(), before)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Group.onGroupSetup, onGroupDone   # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_group_handlers(self) -> None:
    """Qt calls the setup handler as the group starts and the done
    handler as it is done, with what the group is done with: what the
    setup handler gives decides whether the group runs."""
    from cutienator.QtTaskTree import QtTaskTree
    Group, QSyncTask = QtTaskTree.Group, QtTaskTree.QSyncTask
    DoneWith, SetupResult = QtTaskTree.DoneWith, QtTaskTree.SetupResult
    seen = []
    setup = self._orSkip(
        lambda: Group.onGroupSetup(lambda: seen.append('setup')))
    self.assertIs(type(setup), QtTaskTree.GroupItem)
    done = Group.onGroupDone(lambda result: seen.append(result))
    self.assertIs(type(done), QtTaskTree.GroupItem)
    task = QSyncTask(lambda: seen.append('task'))
    self.assertEqual(seen, [])
    self.assertIs(self._runCanceled([setup, task, done]), DoneWith.Error)
    self.assertEqual(seen, ['setup', 'task', DoneWith.Success])
    plans = (
        (SetupResult.Continue, ['task', DoneWith.Success]),
        (SetupResult.StopWithSuccess, [DoneWith.Success]),
        (SetupResult.StopWithError, [DoneWith.Error]),
    )
    for giving, expected in plans:
      seen.clear()
      stopping = Group.onGroupSetup(lambda: giving)
      self._runCanceled([stopping, task, done])
      self.assertEqual(seen, expected)
    seen.clear()
    failing = QSyncTask(lambda: False)
    self._runCanceled([failing, done])
    self.assertEqual(seen, [DoneWith.Error])
    seen.clear()
    bare = Group.onGroupDone(lambda: seen.append('bare'))
    self._runCanceled([task, bare])
    self.assertEqual(seen, ['task', 'bare'])

  def test_group_done_handler_and_call_done(self) -> None:
    """The done handler is called for the results 'callDone' names, and
    for every one where it is left out; a DoneResult is taken in the
    place of a function."""
    from cutienator.QtTaskTree import QtTaskTree
    Group, QSyncTask = QtTaskTree.Group, QtTaskTree.QSyncTask
    Flag, DoneWith = QtTaskTree.CallDoneFlag, QtTaskTree.DoneWith
    plans = (
        (Flag.Always, [DoneWith.Success], [DoneWith.Error]),
        (Flag.Never, [], []),
        (Flag.OnSuccess, [DoneWith.Success], []),
        (Flag.OnError, [], [DoneWith.Error]),
        (Flag.OnSuccess | Flag.OnError, [DoneWith.Success],
         [DoneWith.Error]),
        (Flag.OnCancel, [], []),
    )
    for flag, whenGood, whenBad in plans:
      seen = []
      done = self._orSkip(lambda: Group.onGroupDone(seen.append, flag))
      self._runCanceled([QSyncTask(lambda: True), done])
      self.assertEqual(seen, whenGood)
      seen.clear()
      self._runCanceled([QSyncTask(lambda: False), done])
      self.assertEqual(seen, whenBad)
    for result in (QtTaskTree.DoneResult.Success,
                   QtTaskTree.DoneResult.Error):
      for more in ((), (Flag.OnError,)):
        item = Group.onGroupDone(result, *more)
        self.assertIs(type(item), QtTaskTree.GroupItem)
        self.assertIs(self._runCanceled([item]), DoneWith.Error)

  def test_group_handler_raises(self) -> None:
    """What a group handler raises, and TypeError where it gives what Qt
    does not take, is raised where Python was; Qt is told the group
    failed, and no further handler is called until it is raised."""
    from cutienator.QtTaskTree import QtTaskTree
    Group, QSyncTask = QtTaskTree.Group, QtTaskTree.QSyncTask
    seen = []

    def fail(*args: Any) -> None:
      raise ValueError('raised by a group handler')

    done = self._orSkip(lambda: Group.onGroupDone(seen.append))
    task = QSyncTask(lambda: seen.append('task'))
    with self.assertRaises(ValueError):
      self._runCanceled([Group.onGroupSetup(fail), task, done])
    self.assertEqual(seen, [])
    with self.assertRaises(ValueError):
      self._runCanceled([task, Group.onGroupDone(fail)])
    self.assertEqual(seen, ['task'])
    for wrong in (Group.onGroupSetup(lambda: True),
                  Group.onGroupSetup(lambda: 0),
                  Group.onGroupDone(lambda: 1),
                  Group.onGroupDone(lambda result: 'Success')):
      with self.assertRaises(TypeError):
        self._runCanceled([wrong])
    self._settle()

  def test_group_item_is_owned_and_lets_go(self) -> None:
    """The item the two give is Python's own, and the handler is held as
    long as a copy of the item lives: the item, a recipe holding it."""
    from cutienator.QtTaskTree import QtTaskTree
    Group = QtTaskTree.Group

    def handler() -> None:
      return None

    held = weakref.ref(handler)
    self._settle()
    before = self._keptCount()
    setup = self._orSkip(lambda: Group.onGroupSetup(handler))
    done = Group.onGroupDone(handler)
    del handler
    gc.collect()
    self.assertTrue(setup.uglySide.isOwned())
    self.assertTrue(done.uglySide.isOwned())
    self.assertIsNotNone(held())
    self.assertEqual(self._keptCount(), before + 2)
    del done
    gc.collect()
    self.assertIsNotNone(held())
    self.assertEqual(self._keptCount(), before + 1)
    recipe = QtTaskTree.QSyncTask(lambda: True).withCancel(
        lambda: self.never.fired, [setup])
    del setup
    gc.collect()
    self.assertIsNotNone(held())
    del recipe
    gc.collect()
    self.assertIsNone(held())
    self.assertEqual(self._keptCount(), before)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The three task tree runners: start, start, enqueue   # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _runners(self) -> List[Tuple[Any, Callable]]:
    """Gives a new runner of each of the three classes, with its
    function that starts a recipe."""
    from cutienator.QtTaskTree import QtTaskTree
    single = QtTaskTree.QSingleTaskTreeRunner()
    parallel = QtTaskTree.QParallelTaskTreeRunner()
    sequential = QtTaskTree.QSequentialTaskTreeRunner()
    return [(single, single.start), (parallel, parallel.start),
            (sequential, sequential.enqueue)]

  def test_runners_call_their_handlers(self) -> None:
    """Each runner calls the setup handler with the task tree about to
    start, or with nothing, and the done handler with the task tree and
    the DoneWith, with the task tree, with a DoneWith its hint asks for,
    or with nothing; None and an argument left out are no handler. A
    callable Python cannot read is handed everything, and a cute
    function of overloads what its widest form takes."""
    from cutienator.QtCore import QObject
    from cutienator.QtTaskTree import QtTaskTree
    DoneWith, QTaskTree = QtTaskTree.DoneWith, QtTaskTree.QTaskTree
    ran = []
    quick = self._quick(ran)
    for runner, run in self._runners():
      ran.clear()
      self.assertIsNone(self._orSkip(lambda: run(quick)))
      self.assertIsNone(run(quick, None))
      self.assertIsNone(run(quick, None, None))
      self.assertEqual(ran, ['ran'] * 3)
      self.assertFalse(runner.isRunning())
      seen = []
      run(quick, lambda tree: seen.append((tree, tree.isRunning())))
      self.assertIsInstance(seen[0][0], QTaskTree)
      self.assertEqual(seen[0][1], False)
      run(quick, lambda: seen.append('setup'))
      opaque = _Opaque()
      run(quick, opaque, opaque)
      self.assertEqual([len(args) for args in opaque.calls], [1, 2])
      self.assertIsInstance(opaque.calls[1][0], QTaskTree)
      self.assertIs(opaque.calls[1][1], DoneWith.Success)
      child = QObject()
      run(quick, child.setParent)
      self.assertIsInstance(child.parent(), QTaskTree)
      child.setParent(None)
      run(quick, None, child.setParent)
      self.assertIsInstance(child.parent(), QTaskTree)
      child.setParent(None)
      done = []
      run(quick, None, lambda tree, result: done.append((tree, result)))
      self.assertIsInstance(done[0][0], QTaskTree)
      self.assertIs(done[0][1], DoneWith.Success)
      run(quick, None, lambda tree: done.append(tree))
      self.assertIsInstance(done[1], QTaskTree)
      run(quick, None, lambda: done.append('done'))
      self.assertEqual(done[2], 'done')

      def hinted(result: Any) -> None:
        """Takes the DoneWith alone, by its hint."""
        done.append(result)

      hinted.__annotations__ = dict(result=DoneWith)
      run(quick, None, hinted)
      self.assertIs(done[3], DoneWith.Success)
      space = dict(QtTaskTree=QtTaskTree, done=done)
      exec("def texted(result: 'QtTaskTree.DoneWith') -> None:\n"
           "  done.append(result)\n", space)
      run(quick, None, space['texted'])
      self.assertIs(done[4], DoneWith.Success)
      space['texted'].__annotations__ = dict(result='QtTaskTree.DoneWith')
      run(quick, None, space['texted'])
      self.assertIs(done[5], DoneWith.Success)
      hinted.__annotations__ = dict(result=QTaskTree)
      run(quick, None, hinted)
      self.assertIsInstance(done[6], QTaskTree)
      self._settle()

  def test_runners_and_call_done(self) -> None:
    """The done handler is called for the results 'callDone' names, and
    for every one where it is left out."""
    from cutienator.QtTaskTree import QtTaskTree
    Flag, DoneWith = QtTaskTree.CallDoneFlag, QtTaskTree.DoneWith
    good = self._group(QtTaskTree.QSyncTask(lambda: True))
    bad = self._group(QtTaskTree.QSyncTask(lambda: False))
    plans = (
        (Flag.Always, [DoneWith.Success], [DoneWith.Error]),
        (Flag.Never, [], []),
        (Flag.OnSuccess, [DoneWith.Success], []),
        (Flag.OnError, [], [DoneWith.Error]),
        (Flag.OnError | Flag.OnCancel, [], [DoneWith.Error]),
    )
    for runner, run in self._runners():
      for flag, whenGood, whenBad in plans:
        seen = []

        def done(tree: Any, result: Any) -> None:
          seen.append(result)

        self._orSkip(lambda: run(good, None, done, flag))
        self.assertEqual(seen, whenGood)
        seen.clear()
        run(bad, None, done, flag)
        self.assertEqual(seen, whenBad)
      canceled = []
      go = self.Emitter()
      run(self._slow(go), None, lambda tree, result: canceled.append(result),
          Flag.OnCancel)
      self.assertTrue(runner.isRunning())
      runner.cancel()
      self.assertEqual(canceled, [DoneWith.Cancel])
      self.assertFalse(runner.isRunning())
      self._settle()

  def test_runners_run_as_their_class_says(self) -> None:
    """A single runner resets what ran before, a parallel one runs both
    at once, a sequential one runs the second when the first is done."""
    from cutienator.QtTaskTree import QtTaskTree
    DoneWith = QtTaskTree.DoneWith
    (single, start), (parallel, both), (sequential, enqueue) = (
        self._orSkip(self._runners))
    go, more, order = self.Emitter(), self.Emitter(), []

    def note(name: str) -> Tuple[Callable, Callable]:
      """Gives handlers noting the start and the end under a name."""
      return (lambda: order.append('start %s' % name),
              lambda tree, result: order.append((name, result)))

    self._orSkip(lambda: start(self._slow(go), *note('first')))
    start(self._slow(go), *note('second'))
    self.assertEqual(order, ['start first', 'start second'])
    go.fired.emit()
    self.assertTrue(self._spin(lambda: len(order) > 2))
    self.assertEqual(order[2:], [('second', DoneWith.Success)])
    self.assertFalse(single.isRunning())
    order.clear()
    both(self._slow(go), *note('first'))
    both(self._slow(more), *note('second'))
    self.assertEqual(order, ['start first', 'start second'])
    more.fired.emit()
    self.assertTrue(self._spin(lambda: len(order) > 2))
    self.assertEqual(order[2:], [('second', DoneWith.Success)])
    self.assertTrue(parallel.isRunning())
    go.fired.emit()
    self.assertTrue(self._spin(lambda: len(order) > 3))
    self.assertEqual(order[3:], [('first', DoneWith.Success)])
    self.assertFalse(parallel.isRunning())
    order.clear()
    enqueue(self._slow(go), *note('first'))
    enqueue(self._quick([]), *note('second'))
    self.assertEqual(order, ['start first'])
    self.assertTrue(sequential.isRunning())
    go.fired.emit()
    self.assertTrue(self._spin(lambda: len(order) > 3))
    self.assertEqual(order[1:], [
        ('first', DoneWith.Success), 'start second',
        ('second', DoneWith.Success)])
    self.assertFalse(sequential.isRunning())
    self._settle()

  def test_runner_handler_raises(self) -> None:
    """What a handler raises, and TypeError where it gives anything, is
    raised where Python was, and no further handler is called until it
    is raised."""
    from cutienator.QtTaskTree import QtTaskTree

    def fail(*args: Any) -> None:
      raise ValueError('raised by a handler of a runner')

    ran = []
    quick = self._quick(ran)
    for runner, run in self._runners():
      ran.clear()
      with self.assertRaises(ValueError):
        self._orSkip(lambda: run(quick, fail, lambda: ran.append('done')))
      self.assertEqual(ran, [])
      with self.assertRaises(ValueError):
        run(quick, lambda: ran.append('setup'), fail)
      self.assertEqual(ran, ['setup', 'ran'])
      with self.assertRaises(TypeError):
        run(quick, lambda tree: tree)
      with self.assertRaises(TypeError):
        run(quick, None, lambda tree, result: result)
      go = self.Emitter()
      run(self._slow(go), None, fail)
      go.fired.emit()
      with self.assertRaises(ValueError):
        self._spin(lambda: False, 1.0)
      self.assertFalse(runner.isRunning())
      self._settle()

  def test_runner_lets_go_of_its_handlers(self) -> None:
    """The setup handler is held until the task tree has started, the
    done handler until Qt removes the task tree, done or reset; in the
    queue of a sequential runner both are held."""
    from cutienator.QtTaskTree import QtTaskTree
    for runner, run in self._orSkip(self._runners):
      go = self.Emitter()
      slow = self._slow(go)

      def setup(tree: Any) -> None:
        """Takes the task tree."""

      def done(tree: Any, result: Any) -> None:
        """Takes the task tree and the DoneWith."""

      held = weakref.ref(setup), weakref.ref(done)
      self._settle()
      before = self._keptCount()
      self._orSkip(lambda: run(slow, setup, done))
      del setup, done
      gc.collect()
      self.assertIsNone(held[0]())
      self.assertIsNotNone(held[1]())
      self.assertEqual(self._keptCount(), before + 1)
      go.fired.emit()
      self.assertTrue(self._spin(lambda: not runner.isRunning()))
      self._settle()
      self.assertIsNone(held[1]())
      self.assertEqual(self._keptCount(), before)

      def last(tree: Any, result: Any) -> None:
        """Takes the task tree and the DoneWith."""

      held = weakref.ref(last)
      run(slow, None, last)
      del last
      gc.collect()
      self.assertIsNotNone(held())
      runner.reset()
      gc.collect()
      self.assertIsNone(held())
      self.assertEqual(self._keptCount(), before)
    self.assertIsInstance(runner, QtTaskTree.QSequentialTaskTreeRunner)

    def waiting() -> None:
      """Takes nothing."""

    held = weakref.ref(waiting)
    run(slow)
    run(slow, waiting, waiting)
    del waiting
    gc.collect()
    self.assertIsNotNone(held())
    self.assertEqual(self._keptCount(), before + 2)
    runner.reset()
    gc.collect()
    self.assertIsNone(held())
    self.assertEqual(self._keptCount(), before)
