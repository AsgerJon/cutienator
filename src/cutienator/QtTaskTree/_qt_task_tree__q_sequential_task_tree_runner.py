"""
QtTaskTree::QSequentialTaskTreeRunner binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktreerunner.h, Qt 6.12.0. Changes made here are lost, save
#  'enqueue', 'enqueueImpl', written by hand on 2026-12-06 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Never, Optional


class QSequentialTaskTreeRunner(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::QSequentialTaskTreeRunner: a plain Python
  object standing in front of one C++ QtTaskTree::QSequentialTaskTreeRunner.

  What exists
  -----------

  Every function of Qt's QtTaskTree::QSequentialTaskTreeRunner that has a
  ritual and that Python can call so far, 7 names in all: 'isRunning',
  'cancel', 'reset', 'cancelCurrent', 'resetCurrent', 'enqueue',
  'enqueueImpl'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QtTaskTree::QSequentialTaskTreeRunner::~QSequentialTaskTreeRunner()':
    the destructor: Python never removes a C++
    QtTaskTree::QSequentialTaskTreeRunner.

  What has no ritual
  ------------------

  6 of the 15 functions Qt declares: 4 forbidden; 2 the compiler refuses its
  ritual as it would be written here. Its 1 template, 'enqueue', is written
  by hand, on the ritual of its inner step 'enqueueImpl' and the rituals
  written by hand for 'start' of QtTaskTree::QSingleTaskTreeRunner.

  What to expect
  --------------

  - The C++ QtTaskTree::QSequentialTaskTreeRunner is created at the first
    use, not by 'QtTaskTree::QSequentialTaskTreeRunner(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtTaskTree::QSequentialTaskTreeRunner.
  - Each name of Qt's QtTaskTree::QSequentialTaskTreeRunner that has no cute
    function yet, 'd_func', holds a function that raises
    'NotImplementedError', and its docstring says why. 'd_func' gives the
    private data of the runner, the inside of the class: it stays so.
  - Qt's template taking handlers, 'enqueue', is written by hand: any
    callable of Python is taken, as 'runner.enqueue(recipe, setupHandler,
    doneHandler, callDone)', and None, or leaving it out, is no handler, as
    C++ writes '{}'. A setup handler takes the task tree or nothing. A done
    handler takes the task tree and the 'QtTaskTree.DoneWith', the task
    tree alone, or nothing; one whose single parameter is hinted as
    'QtTaskTree.DoneWith' takes that alone. Both give nothing. A function
    that can be called in no such way is refused with 'TypeError' and never
    reaches C++; one giving anything raises 'TypeError' when Qt calls it.
  - Python holds a handler as long as Qt may call it: while the recipe
    waits in the queue, then the setup handler until the task tree has
    started and the done handler until Qt removes the task tree. What a
    handler raises is raised where Python next comes back from Qt.
  - Qt's private inner step of 'enqueue', 'enqueueImpl', is written by
    hand, as 'runner.enqueueImpl(recipe, setupHandler, doneHandler,
    callDone)', all four given, as C++ gives its arguments no defaults. Its
    handlers are Qt's std::function types as they are: the setup handler is
    called with the task tree, the done handler with the task tree and the
    'QtTaskTree.DoneWith', and what either gives is let go. None is the
    empty handler. A function that cannot be called so is refused with
    'TypeError' and never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::QSequentialTaskTreeRunner'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isRunning(self) -> bool:
    """
    Calls Qt's 'bool QtTaskTree::QSequentialTaskTreeRunner::isRunning()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsequentialtasktreerunner.html
    """
    #  bool QtTaskTree::QSequentialTaskTreeRunner::isRunning() const
    return self.uglySide.call(
        'ritual_ZNK10QtTaskTree25QSequentialTaskTreeRunner9isRunningEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtTaskTree::QSequentialTaskTreeRunner::QSequentialTaskTreeRunner()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsequentialtasktreerunner.html
    """
    #  QtTaskTree::QSequentialTaskTreeRunner::QSequentialTaskTreeRunner()
    self._noteCreation(QSequentialTaskTreeRunner, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree25QSequentialTaskTreeRunnerC1Ev',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def cancel(self) -> None:
    """
    Calls Qt's 'void QtTaskTree::QSequentialTaskTreeRunner::cancel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsequentialtasktreerunner.html#cancel
    """
    #  void QtTaskTree::QSequentialTaskTreeRunner::cancel()
    self.uglySide.call(
        'ritual_ZN10QtTaskTree25QSequentialTaskTreeRunner6cancelEv',
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QtTaskTree::QSequentialTaskTreeRunner::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsequentialtasktreerunner.html#reset
    """
    #  void QtTaskTree::QSequentialTaskTreeRunner::reset()
    self.uglySide.call(
        'ritual_ZN10QtTaskTree25QSequentialTaskTreeRunner5resetEv',
    )

  def cancelCurrent(self) -> None:
    """
    Calls Qt's 'void QtTaskTree::QSequentialTaskTreeRunner::cancelCurrent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsequentialtasktreerunner.html
    """
    #  void QtTaskTree::QSequentialTaskTreeRunner::cancelCurrent()
    self.uglySide.call(
        'ritual_ZN10QtTaskTree25QSequentialTaskTreeRunner13cancelCurrentEv',
    )

  def resetCurrent(self) -> None:
    """
    Calls Qt's 'void QtTaskTree::QSequentialTaskTreeRunner::resetCurrent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsequentialtasktreerunner.html
    """
    #  void QtTaskTree::QSequentialTaskTreeRunner::resetCurrent()
    self.uglySide.call(
        'ritual_ZN10QtTaskTree25QSequentialTaskTreeRunner12resetCurrentEv',
    )

  @staticmethod
  def d_func(*__, **_) -> Never:
    """
    - Qt's 'QSequentialTaskTreeRunnerPrivate
      *QtTaskTree::QSequentialTaskTreeRunner::d_func()': the compiler refuses
      its ritual as it would be written here: unknown type name
      'QSequentialTaskTreeRunnerPrivate'; did you mean
      'QtTaskTree::QSequentialTaskTreeRunnerPrivate'?.
    - Qt's 'const QSequentialTaskTreeRunnerPrivate
      *QtTaskTree::QSequentialTaskTreeRunner::d_func() const': the compiler
      refuses its ritual as it would be written here: unknown type name
      'QSequentialTaskTreeRunnerPrivate'; did you mean
      'QtTaskTree::QSequentialTaskTreeRunnerPrivate'?.
    """
    raise NotImplementedError(
        "'QtTaskTree.QSequentialTaskTreeRunner.d_func' has no cute function "
        "yet. Qt's 'QSequentialTaskTreeRunnerPrivate "
        "*QtTaskTree::QSequentialTaskTreeRunner::d_func()': the compiler "
        "refuses its ritual as it would be written here: unknown type name "
        "'QSequentialTaskTreeRunnerPrivate'; did you mean "
        "'QtTaskTree::QSequentialTaskTreeRunnerPrivate'?. Qt's 'const "
        "QSequentialTaskTreeRunnerPrivate "
        "*QtTaskTree::QSequentialTaskTreeRunner::d_func() const': the "
        "compiler refuses its ritual as it would be written here: unknown "
        "type name 'QSequentialTaskTreeRunnerPrivate'; did you mean "
        "'QtTaskTree::QSequentialTaskTreeRunnerPrivate'?.")

  @overload(WAIT['QtTaskTree.Group'])
  @overload(WAIT['QtTaskTree.Group'], object)
  @overload(WAIT['QtTaskTree.Group'], object, object)
  def enqueue(
      self,
      recipe: Any,
      setupHandler: Optional[Callable] = None,
      doneHandler: Optional[Callable] = None,
  ) -> None:
    """
    Schedules a recipe with the handlers given, as Qt's template 'void
    QtTaskTree::QSequentialTaskTreeRunner::enqueue(const Group &recipe,
    SetupHandler &&setupHandler, DoneHandler &&doneHandler, CallDone
    callDone)' does with its last arguments left out: no handler for one
    left out, and the done handler called whatever the task tree is done
    with. Written by hand: it is 'enqueue(recipe, setupHandler,
    doneHandler, QtTaskTree.CallDoneFlag.Always)'; see the form taking all
    four.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsequentialtasktreerunner.html#enqueue
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from . import QtTaskTree
    self.enqueue(
        recipe, setupHandler, doneHandler, QtTaskTree.CallDoneFlag.Always)

  @overload(WAIT['QtTaskTree.Group'], object, object, object)
  def enqueue(
      self,
      recipe: Any,
      setupHandler: Optional[Callable],
      doneHandler: Optional[Callable],
      callDone: Any,
  ) -> None:
    """
    Schedules a recipe, as Qt's template 'void
    QtTaskTree::QSequentialTaskTreeRunner::enqueue(const Group &recipe,
    SetupHandler &&setupHandler, DoneHandler &&doneHandler, CallDone
    callDone)' does: where no task tree runs, a new one is made of the
    recipe and started at once, else the recipe waits in the queue until
    those before it are done. The setup handler is called with the task
    tree as it is about to start, and the done handler when it is done,
    where 'callDone' says so. Written by hand: Qt's template is one line,
    its inner step 'enqueueImpl' with what Qt's 'wrapTreeSetupHandler' and
    'wrapTreeDoneHandler' give for the handlers, and so is this, by the
    ritual of 'enqueueImpl' and rituals written by hand; see
    'QtTaskTree.QSingleTaskTreeRunner._startForQt'.

    Python holds both handlers while the recipe waits in the queue, then
    the setup handler until the task tree has started, and the done
    handler until Qt removes the task tree, done or reset. What a handler
    raises, and 'TypeError' where it gives anything but None, is raised
    where Python was, by 'Rituals.keepException'; Qt goes on as after a
    handler that gave nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsequentialtasktreerunner.html#enqueue

    Parameters
    ----------

    recipe : QtTaskTree.Group
      Passed on as a value: Qt reads the C++ QtTaskTree::Group, and keeps a
      copy while the recipe waits. It stays Python's own.

    setupHandler : Optional[Callable]
      A function taking the QtTaskTree::QTaskTree about to start, or
      nothing, and giving nothing. None is no handler, as C++ writes '{}'.

    doneHandler : Optional[Callable]
      A function taking the QtTaskTree::QTaskTree that is done and the
      'QtTaskTree.DoneWith', the task tree alone, or nothing, and giving
      nothing; one whose single parameter is hinted as
      'QtTaskTree.DoneWith' takes that alone. None is no handler.

    callDone : QtTaskTree.CallDone
      Passed on as its number.

    Raises
    ------

    TypeException
      'callDone' is no 'QtTaskTree.CallDone', or a handler is neither None
      nor something that can be called. Nothing reaches C++ then.

    TypeError
      A handler can be called in none of the ways Qt calls it, which the
      C++ compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from . import QtTaskTree
    #  void QtTaskTree::QSequentialTaskTreeRunner::enqueueImpl(const Group
    #      &recipe, const TreeSetupHandler &setupHandler, const
    #      TreeDoneHandler &doneHandler, CallDone callDone)
    QtTaskTree.QSingleTaskTreeRunner._startForQt(
        self,
        'ritual_ZN10QtTaskTree25QSequentialTaskTreeRunner11enqueueImplERKNS_'
        '5GroupERKSt8functionIFvRNS_9QTaskTreeEEERKS4_IFvRKS5_NS_8DoneWithEE'
        'E6QFlagsINS_12CallDoneFlagEE',
        recipe, setupHandler, doneHandler, callDone)

  @overload(WAIT['QtTaskTree.Group'], object, object, object)
  def enqueueImpl(
      self,
      recipe: Any,
      setupHandler: Optional[Callable],
      doneHandler: Optional[Callable],
      callDone: Any,
  ) -> None:
    """
    Calls Qt's private 'void
    QtTaskTree::QSequentialTaskTreeRunner::enqueueImpl(const Group &recipe,
    const TreeSetupHandler &setupHandler, const TreeDoneHandler
    &doneHandler, CallDone callDone)', the inner step of 'enqueue': the
    recipe is put at the end of the queue, and where no task tree runs, a
    new one is made of the first recipe there and started at once. The
    setup handler is called with the task tree as it is about to start, and
    the done handler when it is done, where 'callDone' says so. Written by
    hand, on the ritual of 'enqueueImpl' and the rituals written by hand
    for 'start' of QtTaskTree::QSingleTaskTreeRunner; see
    'QtTaskTree.QSingleTaskTreeRunner._implHandlers' and
    'QtTaskTree.QSingleTaskTreeRunner._startForQt'.

    Python holds both handlers while the recipe waits in the queue, then
    the setup handler until the task tree has started, and the done
    handler until Qt removes the task tree, done or reset. What a handler
    raises is raised where Python was, by 'Rituals.keepException'; Qt goes
    on as after a handler that gave nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsequentialtasktreerunner.html

    Parameters
    ----------

    recipe : QtTaskTree.Group
      Passed on as a value: Qt reads the C++ QtTaskTree::Group, and keeps a
      copy while the recipe waits. It stays Python's own.

    setupHandler : Optional[Callable]
      A function Qt calls with the QtTaskTree::QTaskTree about to start;
      what it gives is let go. None is the empty handler.

    doneHandler : Optional[Callable]
      A function Qt calls with the QtTaskTree::QTaskTree that is done and
      the 'QtTaskTree.DoneWith'; what it gives is let go. None is the
      empty handler.

    callDone : QtTaskTree.CallDone
      Passed on as its number.

    Raises
    ------

    TypeException
      'callDone' is no 'QtTaskTree.CallDone', or a handler is neither None
      nor something that can be called. Nothing reaches C++ then.

    TypeError
      A handler cannot be called with what Qt hands it, which the C++
      compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from . import QtTaskTree
    Runner = QtTaskTree.QSingleTaskTreeRunner
    setup, done = Runner._implHandlers(setupHandler, doneHandler)
    #  void QtTaskTree::QSequentialTaskTreeRunner::enqueueImpl(const Group
    #      &recipe, const TreeSetupHandler &setupHandler, const
    #      TreeDoneHandler &doneHandler, CallDone callDone)
    Runner._startForQt(
        self,
        'ritual_ZN10QtTaskTree25QSequentialTaskTreeRunner11enqueueImplERKNS_'
        '5GroupERKSt8functionIFvRNS_9QTaskTreeEEERKS4_IFvRKS5_NS_8DoneWithEE'
        'E6QFlagsINS_12CallDoneFlagEE',
        recipe, setup, done, callDone)
