"""
QtTaskTree::QSequentialTaskTreeRunner binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktreerunner.h, Qt 6.12.0. Changes made here are lost, save
#  'enqueue', written by hand on 2026-12-06 and changed by hand on
#  2026-12-08, and kept by hand; see bin/dev_tooling/by_hand.txt.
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
  ritual and that Python can call so far, 6 names in all: 'isRunning',
  'cancel', 'reset', 'cancelCurrent', 'resetCurrent', 'enqueue'. It can be
  made from Python, in 1 way; see '__init__'.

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
  by hand, on Qt's public template, by a ritual written by hand, and the
  rituals written by hand that make its handlers (since 2026-12-08; its inner
  step 'enqueueImpl' is private).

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

  #  Qt's '~QtTaskTree::QSequentialTaskTreeRunner()'. C++ cannot copy the
  #  class, and nothing of Qt takes one over, so Python owns the C++
  #  QtTaskTree::QSequentialTaskTreeRunner behind a cute one a program made,
  #  and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN10QtTaskTree25QSequentialTaskTreeRunnerD1Ev'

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
    from .. import QtTaskTree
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
    callDone)' does: where no task tree runs, a new one is made of the recipe
    and started at once, else the recipe waits in the queue until those
    before it are done. The setup handler is called with the task tree as it
    is about to start, and the done handler when it is done, where 'callDone'
    says so. Written by hand: a ritual written by hand runs Qt's template,
    with the handlers rituals written by hand make around the functions
    given; see 'QtTaskTree.QSingleTaskTreeRunner._startForQt'.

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
    from .. import QtTaskTree
    #  void QtTaskTree::QSequentialTaskTreeRunner::enqueue<SetupHandler, DoneHandler>(const Group
    #      &recipe, SetupHandler &&setupHandler, DoneHandler &&doneHandler,
    #      CallDone callDone), by a ritual written by hand
    QtTaskTree.QSingleTaskTreeRunner._startForQt(
        self, 'ritual_cute_sequential_runner_enqueue',
        recipe, setupHandler, doneHandler, callDone)
