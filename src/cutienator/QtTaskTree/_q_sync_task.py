"""
QtTaskTree::QSyncTask binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', '_wrapHandler' (named wrapHandler until 2026-12-08), written
#  by hand on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from .. import QtTaskTree

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QSyncTask(QtTaskTree.ExecutableItem):
  """
  The cute side of Qt's QtTaskTree::QSyncTask: a plain Python object standing
  in front of one C++ QtTaskTree::QSyncTask.

  It is built on the cute 'QtTaskTree::ExecutableItem', as Qt's
  QtTaskTree::QSyncTask is built on Qt's QtTaskTree::ExecutableItem, and has
  everything that class has.

  C++ hands a QtTaskTree::QSyncTask around as a copy, so every C++
  QtTaskTree::QSyncTask behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtTaskTree::QSyncTask that has a ritual yet. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::QSyncTask::~QSyncTask()': the destructor: Python
    removes its C++ QtTaskTree::QSyncTask by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 a template, Qt's private
  'wrapHandler', whose lines are the helper '_wrapHandler' in Python, which
  needs none. One more template, the
  constructor taking a handler, has a ritual written by hand.

  What to expect
  --------------

  - The C++ QtTaskTree::QSyncTask is created at the first use, not by
    'QtTaskTree::QSyncTask(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtTaskTree::QSyncTask back gives a copy the ritual
    made for Python, in a new cute QtTaskTree::QSyncTask.
  - Qt's template constructor taking a handler is written by hand: any
    callable of Python that can be called with nothing is taken, as
    'QtTaskTree.QSyncTask(function)'. The task is done with the
    'QtTaskTree.DoneResult' the handler gives, with success for True and
    for nothing, and with an error for False. A function that cannot be
    called with nothing is refused with 'TypeError' and never reaches C++;
    one giving anything else raises 'TypeError' when Qt calls it.
  - Python holds the handler as long as a copy of the task may call it, a
    recipe and a running task tree among them, and lets go of it with the
    last one. What the handler raises is raised where Python next comes
    back from Qt, and Qt is told the task failed.
  - '_wrapHandler', Qt's private inner step 'wrapHandler' of that
    constructor, gives the handler back once it is seen to be one Qt
    takes.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::QSyncTask'

  #  Qt's '~QtTaskTree::QSyncTask()'. Naming it makes this a value class:
  #  Python owns every C++ QtTaskTree::QSyncTask behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QtTaskTree9QSyncTaskD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSyncTask:
    """
    Gives a new QtTaskTree::QSyncTask made by Qt's copy constructor: a C++
    QtTaskTree::QSyncTask of its own, which Python owns, holding what this
    one holds.
    """
    return QSyncTask(self)

  def __deepcopy__(self, memo: dict) -> QSyncTask:
    """As '__copy__': C++ copies a QtTaskTree::QSyncTask whole."""
    return QSyncTask(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QSyncTask) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::QSyncTask::QSyncTask(const
    QtTaskTree::QSyncTask &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsynctask.html#QSyncTask

    Parameters
    ----------

    other : QSyncTask
      Passed on as a value: Qt reads the C++ QtTaskTree::QSyncTask, which
      stays Python's own.
    """
    #  QtTaskTree::QSyncTask::QSyncTask(const QtTaskTree::QSyncTask &other)
    self._noteCreation(QSyncTask, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree9QSyncTaskC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(Callable)
  def __init__(self, handler: Callable) -> None:
    """
    Notes what was given, for Qt's template
    'QtTaskTree::QSyncTask::QSyncTask(Handler &&handler)', which is called
    at the first use: 'QtTaskTree.QSyncTask(function)'. Written by hand: a
    ritual written by hand runs Qt's template with a functor of C++ that
    calls the handler.

    Qt calls the handler as the task runs, with nothing, and the task is
    done with what it gives: a 'QtTaskTree.DoneResult'; success for True
    and an error for False; and success for nothing, as Qt's own wrapping
    of a handler giving 'void' makes it for a group that holds nothing but
    its handler.

    Qt keeps the functor in the task and in every copy of it, a recipe and
    a running task tree among them, and Python holds the handler exactly as
    long: it is let go when the last copy goes. What the handler raises,
    and 'TypeError' where it gives anything but a DoneResult, a bool or
    nothing, is raised where Python was, by 'Rituals.keepException', and
    Qt is told 'DoneResult.Error'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsynctask.html#QSyncTask

    Parameters
    ----------

    handler : Callable
      A function taking nothing and giving a 'QtTaskTree.DoneResult', a
      bool or nothing.

    Raises
    ------

    TypeError
      The handler cannot be called with nothing, which the C++ compiler
      refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    handler = QSyncTask._wrapHandler(handler)
    success = QtTaskTree.DoneResult.Success.value
    failure = QtTaskTree.DoneResult.Error.value

    def taskHandler() -> int:
      """Calls the handler and gives the number of the DoneResult for
      Qt."""
      given = handler()
      if isinstance(given, QtTaskTree.DoneResult):
        return given.value
      if given is True or given is None:
        return success
      if given is False:
        return failure
      infoSpec = """A QSyncTask handler gives a DoneResult, a bool or
      nothing, and %r gave %r."""
      raise TypeError(' '.join((infoSpec % (handler, given)).split()))

    #  The handler is kept for Qt at the first use, when Qt takes it.
    self._noteCreation(QSyncTask, lambda: QSyncTask._keepForQt(
        'ritual_cute_sync_task', taskHandler, failure, (ctypes.c_int,)))

  @staticmethod
  @overload(Callable)
  def _wrapHandler(handler: Callable) -> Callable:
    """
    Gives the handler a QSyncTask keeps, as Qt's private template 'auto
    QtTaskTree::QSyncTask::wrapHandler(Handler &&handler)' does, the inner
    step of 'QSyncTask(handler)': the handler itself, once it is seen to be
    one Qt takes. Written by hand, in Python (a cute function named
    'wrapHandler' until 2026-12-08; Qt's public API alone).

    C++ refuses, as it compiles, a handler that does not take nothing and
    give a DoneResult, a bool or 'void'. Python refuses one it cannot call
    with nothing here, with 'TypeError'; what the handler gives is seen
    when Qt calls it, see '__init__'.

    Qt's own words: Qt documents no private function.

    Raises
    ------

    TypeError
      The handler cannot be called with nothing.
    """
    QSyncTask._countTaken(
        handler, 0, 'a QSyncTask handler it can call with nothing')
    return handler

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

  @staticmethod
  def wrapHandler(*__, **_) -> Never:
    """
    Qt's 'QtTaskTree::QSyncTask::wrapHandler': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QtTaskTree.QSyncTask.wrapHandler' has no cute function yet. Qt's "
        "'QtTaskTree::QSyncTask::wrapHandler': a template: a pattern and no "
        "single function.")
