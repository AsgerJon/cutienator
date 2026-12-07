"""
QtTaskTree::QSingleTaskTreeRunner binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktreerunner.h, Qt 6.12.0. Changes made here are lost, save
#  '_wrapTreeSetupHandler', '_wrapTreeDoneHandler', '_startForQt', 'start',
#  '_implHandlers', 'startImpl', written by hand on 2026-12-06 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Never, Optional


class QSingleTaskTreeRunner(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::QSingleTaskTreeRunner: a plain Python
  object standing in front of one C++ QtTaskTree::QSingleTaskTreeRunner.

  What exists
  -----------

  Every function of Qt's QtTaskTree::QSingleTaskTreeRunner that has a ritual
  and that Python can call so far, 5 names in all: 'isRunning', 'cancel',
  'reset', 'start', 'startImpl'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::QSingleTaskTreeRunner::~QSingleTaskTreeRunner()': the
    destructor: Python never removes a C++ QtTaskTree::QSingleTaskTreeRunner.

  What has no ritual
  ------------------

  6 of the 13 functions Qt declares: 4 forbidden; 2 the compiler refuses its
  ritual as it would be written here. Its 1 template, 'start', is written by
  hand, on the ritual of its inner step 'startImpl' and rituals written by
  hand.

  What to expect
  --------------

  - The C++ QtTaskTree::QSingleTaskTreeRunner is created at the first use,
    not by 'QtTaskTree::QSingleTaskTreeRunner(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtTaskTree::QSingleTaskTreeRunner.
  - Each name of Qt's QtTaskTree::QSingleTaskTreeRunner that has no cute
    function yet, 'd_func', holds a function that raises
    'NotImplementedError', and its docstring says why. 'd_func' gives the
    private data of the runner, the inside of the class: it stays so.
  - Qt's template taking handlers, 'start', is written by hand: any
    callable of Python is taken, as 'runner.start(recipe, setupHandler,
    doneHandler, callDone)', and None, or leaving it out, is no handler, as
    C++ writes '{}'. A setup handler takes the task tree or nothing. A done
    handler takes the task tree and the 'QtTaskTree.DoneWith', the task
    tree alone, or nothing; one whose single parameter is hinted as
    'QtTaskTree.DoneWith' takes that alone. Both give nothing. A function
    that can be called in no such way is refused with 'TypeError' and never
    reaches C++; one giving anything raises 'TypeError' when Qt calls it.
  - Python holds a handler as long as Qt may call it: the setup handler
    until the task tree has started, the done handler until Qt removes the
    task tree. What a handler raises is raised where Python next comes back
    from Qt.
  - Qt's private inner step of 'start', 'startImpl', is written by hand, as
    'runner.startImpl(recipe, setupHandler, doneHandler, callDone)', all
    four given, as C++ gives its arguments no defaults. Its handlers are
    Qt's std::function types as they are: the setup handler is called with
    the task tree, the done handler with the task tree and the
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
  __qt_class__ = 'QtTaskTree::QSingleTaskTreeRunner'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isRunning(self) -> bool:
    """
    Calls Qt's 'bool QtTaskTree::QSingleTaskTreeRunner::isRunning() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsingletasktreerunner.html#isRunning
    """
    #  bool QtTaskTree::QSingleTaskTreeRunner::isRunning() const
    return self.uglySide.call(
        'ritual_ZNK10QtTaskTree21QSingleTaskTreeRunner9isRunningEv',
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

  @staticmethod
  def _wrapTreeSetupHandler(handler: Any) -> Optional[Callable]:
    """
    Gives the tree setup handler Qt keeps for a function, as Qt's template
    'TreeSetupHandler QtTaskTree::wrapTreeSetupHandler(Handler &&handler)'
    does, which stands in the namespace and which 'start' of this class
    and of QtTaskTree::QParallelTaskTreeRunner and 'enqueue' of
    QtTaskTree::QSequentialTaskTreeRunner hand their setup handler to: a
    function taking the address of the task tree, as Qt hands it over.
    None for None, the empty handler C++ writes '{}'. Written by hand, in
    Python.

    It calls the handler with the cute QtTaskTree::QTaskTree standing for
    the task tree, or with nothing where the handler takes nothing. C++
    refuses any other handler as it compiles, one giving anything but
    'void' among them. Python refuses one it can call neither way here, and
    one giving anything but None when it is called, with 'TypeError' each.

    Raises
    ------

    TypeException
      'handler' is neither None nor something that can be called.

    TypeError
      The handler can be called neither with the task tree nor with
      nothing.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from . import QtTaskTree
    if handler is None:
      return None
    count = QtTaskTree.ExecutableItem._countTaken(
        handler, 1, 'a tree setup handler it can call with the task tree '
        'or with nothing')

    def treeSetupHandler(address: int) -> None:
      """Calls the handler with the task tree, for Qt."""
      tree = QtTaskTree.QTaskTree._cuteAt(address)
      given = handler(tree) if count else handler()
      if given is not None:
        infoSpec = """A tree setup handler gives nothing, and %r gave
        %r."""
        raise TypeError(' '.join((infoSpec % (handler, given)).split()))

    return treeSetupHandler

  @staticmethod
  def _wrapTreeDoneHandler(handler: Any) -> Optional[Callable]:
    """
    Gives the tree done handler Qt keeps for a function, as Qt's template
    'TreeDoneHandler QtTaskTree::wrapTreeDoneHandler(Handler &&handler)'
    does, beside 'wrapTreeSetupHandler': a function taking the address of
    the task tree and the number of the 'QtTaskTree.DoneWith', as Qt hands
    them over. None for None, the empty handler C++ writes '{}'. Written by
    hand, in Python.

    It calls the handler with the cute QtTaskTree::QTaskTree standing for
    the task tree and the DoneWith, with the task tree alone, or with
    nothing, by how many arguments the handler takes. C++ also takes a
    handler of the DoneWith alone, which it tells from one of the task
    tree by the type of the parameter: Python reads the hint of the single
    parameter, as a slot's is read, in the module of the function, of the
    function of a partial or of the '__call__' of an object, and hands
    over the DoneWith where it is 'QtTaskTree.DoneWith', and the task tree
    else, which is the form C++ tries first. A cute function of overloads
    is handed the DoneWith where a form of one argument takes it and none
    takes the task tree. C++ refuses any other handler as it compiles, one
    giving anything but 'void' among them. Python refuses one it can call
    in none of the ways here, and one giving anything but None when it is
    called, with 'TypeError' each.

    Raises
    ------

    TypeException
      'handler' is neither None nor something that can be called.

    TypeError
      The handler can be called in none of the ways, or the hint of its
      single parameter cannot be read.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import inspect
    from ..cute import Signal, Slot
    from . import QtTaskTree
    if handler is None:
      return None
    count = QtTaskTree.ExecutableItem._countTaken(
        handler, 2, 'a tree done handler it can call with the task tree '
        'and the DoneWith, with one of them or with nothing')
    alone = False
    if count == 1 and Signal._findDispatcher(handler) is not None:
      #  Its forms of one argument: the task tree, which C++ tries
      #  first, where one takes it, else the DoneWith where one takes
      #  that.
      ones = [form[0] for form in Signal._readFormsOf(handler)
              if len(form) == 1]
      takesTree = any(
          isinstance(each, type) and issubclass(QtTaskTree.QTaskTree, each)
          for each in ones)
      alone = not takesTree and any(
          each is QtTaskTree.DoneWith for each in ones)
    elif count == 1:
      first = [*inspect.signature(handler).parameters.values()][0]
      if first.annotation is not first.empty:
        where = "the parameter '%s' of the tree done handler %r" % (
            first.name, handler)
        source = handler
        if not hasattr(source, '__globals__'):
          #  A partial or an object with '__call__': the hint is read in
          #  the module of the function written.
          source = getattr(handler, 'func', None) or getattr(
              type(handler), '__call__', None)
        space = dict(getattr(source, '__globals__', {}))
        hint = Slot._evalHint(first.annotation, space, where)
        if isinstance(hint, str):
          #  A hint written in quotes, in a file whose hints are text
          #  already.
          hint = Slot._evalHint(hint, space, where)
        alone = hint is QtTaskTree.DoneWith

    def treeDoneHandler(address: int, number: int) -> None:
      """Calls the handler with the task tree and the DoneWith, for
      Qt."""
      tree = QtTaskTree.QTaskTree._cuteAt(address)
      result = QtTaskTree.DoneWith(number)
      if count == 2:
        given = handler(tree, result)
      elif count == 0:
        given = handler()
      else:
        given = handler(result if alone else tree)
      if given is not None:
        infoSpec = """A tree done handler gives nothing, and %r gave
        %r."""
        raise TypeError(' '.join((infoSpec % (handler, given)).split()))

    return treeDoneHandler

  @staticmethod
  def _startForQt(
      runner: Any,
      ritual: str,
      recipe: Any,
      setupHandler: Any,
      doneHandler: Any,
      callDone: Any,
  ) -> None:
    """
    Starts a recipe for one of the three task tree runners, as the one
    line of Qt's templates 'start' and 'enqueue' does: the inner step of
    the runner, 'startImpl' or 'enqueueImpl', by its ritual, with what
    Qt's 'wrapTreeSetupHandler' and 'wrapTreeDoneHandler' give for the two
    handlers. Written by hand, for 'start' of this class and of
    QtTaskTree::QParallelTaskTreeRunner and 'enqueue' of
    QtTaskTree::QSequentialTaskTreeRunner.

    A ritual written by hand makes each of the two handlers of C++, Qt's
    template around a functor that calls what '_wrapTreeSetupHandler' and
    '_wrapTreeDoneHandler' give, or the empty handler for None. The inner
    step takes its copies of them, and the two made here are removed.
    Python holds each function as long as a copy of its handler lives;
    see 'QtTaskTree.ExecutableItem._keepForQt'.

    Parameters
    ----------

    runner : Any
      The runner.

    ritual : str
      The ritual of its inner step.

    recipe : Any
      The QtTaskTree::Group to run. Qt reads it, and it stays Python's own.

    setupHandler : Any
      The setup handler, or None.

    doneHandler : Any
      The done handler, or None.

    callDone : Any
      A 'QtTaskTree.CallDone'.

    Raises
    ------

    TypeException
      'callDone' is no 'QtTaskTree.CallDone', or a handler is neither None
      nor something that can be called. Nothing reaches C++ then.

    TypeError
      A handler can be called in none of the ways Qt calls it. Nothing
      reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from worktoy.waitaminute import TypeException
    from . import QtTaskTree
    if not isinstance(callDone, QtTaskTree.CallDone):
      raise TypeException('callDone', callDone, QtTaskTree.CallDone)
    address, number = ctypes.c_void_p, ctypes.c_int
    plans = (
        ('ritual_cute_tree_setup_handler', (None, address),
         QSingleTaskTreeRunner._wrapTreeSetupHandler(setupHandler)),
        ('ritual_cute_tree_done_handler', (None, address, number),
         QSingleTaskTreeRunner._wrapTreeDoneHandler(doneHandler)),
    )
    made = []
    try:
      for name, shape, function in plans:
        if function is None:
          #  No handler: the empty one, which keeps no function.
          handler = Rituals.callFrom('QtTaskTree', name, None, None, None)
        else:
          handler = QtTaskTree.ExecutableItem._keepForQt(
              name, function, None, shape)
        made.append((name, handler))
      runner.uglySide.call(
          ritual, CuteMixin._valueOf(recipe), made[0][1], made[1][1],
          callDone.value)
    finally:
      #  Qt has its copies. The two made for the call go, and each
      #  function of Python with the last copy of its handler.
      for name, handler in made:
        Rituals.callFrom('QtTaskTree', '%s_drop' % name, handler)

  @staticmethod
  def _implHandlers(setupHandler: Any, doneHandler: Any) -> tuple:
    """
    Gives the two handlers 'startImpl' of this class and of
    QtTaskTree::QParallelTaskTreeRunner and 'enqueueImpl' of
    QtTaskTree::QSequentialTaskTreeRunner hand to '_startForQt', as a
    tuple: each a function taking exactly what Qt's std::function type
    hands over, the task tree for 'TreeSetupHandler', the task tree and
    the 'QtTaskTree.DoneWith' for 'TreeDoneHandler', calling the handler
    so and giving nothing, or None for None, the empty handler. Written by
    hand.

    Qt's inner steps take the std::function types themselves, which take
    any function that can be called with what they hand over and let go
    of what it gives; Qt's templates 'start' and 'enqueue' take the
    shorter forms too, which '_wrapTreeSetupHandler' and
    '_wrapTreeDoneHandler' then call. The two given here take only the
    whole form, and so does what they give: '_startForQt' hands them on as
    they are.

    Raises
    ------

    TypeException
      A handler is neither None nor something that can be called. Nothing
      reaches C++ then.

    TypeError
      A handler cannot be called with what its std::function type hands
      over, which the C++ compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from . import QtTaskTree
    count = QtTaskTree.ExecutableItem._countTaken
    setup = done = None
    if setupHandler is not None:
      takes = ("a TreeSetupHandler, a function it calls with the task "
               "tree")
      if count(setupHandler, 1, takes) != 1:
        infoSpec = """Qt takes %s, and %r takes nothing."""
        raise TypeError(infoSpec % (takes, setupHandler))

      def setup(tree: Any) -> None:
        """Calls the setup handler with the task tree, letting go of what
        it gives, as Qt's 'std::function<void(QTaskTree &)>' does."""
        setupHandler(tree)

    if doneHandler is not None:
      takes = ("a TreeDoneHandler, a function it calls with the task "
               "tree and the DoneWith")
      if count(doneHandler, 2, takes) != 2:
        infoSpec = """Qt takes %s, and %r takes fewer arguments."""
        raise TypeError(infoSpec % (takes, doneHandler))

      def done(tree: Any, result: Any) -> None:
        """Calls the done handler with the task tree and the DoneWith,
        letting go of what it gives, as Qt's 'std::function<void(const
        QTaskTree &, DoneWith)>' does."""
        doneHandler(tree, result)

    return setup, done

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtTaskTree::QSingleTaskTreeRunner::QSingleTaskTreeRunner()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsingletasktreerunner.html
    """
    #  QtTaskTree::QSingleTaskTreeRunner::QSingleTaskTreeRunner()
    self._noteCreation(QSingleTaskTreeRunner, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree21QSingleTaskTreeRunnerC1Ev',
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
    Calls Qt's 'void QtTaskTree::QSingleTaskTreeRunner::cancel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsingletasktreerunner.html#cancel
    """
    #  void QtTaskTree::QSingleTaskTreeRunner::cancel()
    self.uglySide.call(
        'ritual_ZN10QtTaskTree21QSingleTaskTreeRunner6cancelEv',
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QtTaskTree::QSingleTaskTreeRunner::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsingletasktreerunner.html#reset
    """
    #  void QtTaskTree::QSingleTaskTreeRunner::reset()
    self.uglySide.call(
        'ritual_ZN10QtTaskTree21QSingleTaskTreeRunner5resetEv',
    )

  @staticmethod
  def d_func(*__, **_) -> Never:
    """
    - Qt's 'QSingleTaskTreeRunnerPrivate
      *QtTaskTree::QSingleTaskTreeRunner::d_func()': the compiler refuses its
      ritual as it would be written here: unknown type name
      'QSingleTaskTreeRunnerPrivate'; did you mean
      'QtTaskTree::QSingleTaskTreeRunnerPrivate'?.
    - Qt's 'const QSingleTaskTreeRunnerPrivate
      *QtTaskTree::QSingleTaskTreeRunner::d_func() const': the compiler
      refuses its ritual as it would be written here: unknown type name
      'QSingleTaskTreeRunnerPrivate'; did you mean
      'QtTaskTree::QSingleTaskTreeRunnerPrivate'?.
    """
    raise NotImplementedError(
        "'QtTaskTree.QSingleTaskTreeRunner.d_func' has no cute function "
        "yet. Qt's 'QSingleTaskTreeRunnerPrivate "
        "*QtTaskTree::QSingleTaskTreeRunner::d_func()': the compiler "
        "refuses its ritual as it would be written here: unknown type name "
        "'QSingleTaskTreeRunnerPrivate'; did you mean "
        "'QtTaskTree::QSingleTaskTreeRunnerPrivate'?. Qt's 'const "
        "QSingleTaskTreeRunnerPrivate "
        "*QtTaskTree::QSingleTaskTreeRunner::d_func() const': the compiler "
        "refuses its ritual as it would be written here: unknown type name "
        "'QSingleTaskTreeRunnerPrivate'; did you mean "
        "'QtTaskTree::QSingleTaskTreeRunnerPrivate'?.")

  @overload(WAIT['QtTaskTree.Group'])
  @overload(WAIT['QtTaskTree.Group'], object)
  @overload(WAIT['QtTaskTree.Group'], object, object)
  def start(
      self,
      recipe: Any,
      setupHandler: Optional[Callable] = None,
      doneHandler: Optional[Callable] = None,
  ) -> None:
    """
    Starts a recipe with the handlers given, as Qt's template 'void
    QtTaskTree::QSingleTaskTreeRunner::start(const Group &recipe,
    SetupHandler &&setupHandler, DoneHandler &&doneHandler, CallDone
    callDone)' does with its last arguments left out: no handler for one
    left out, and the done handler called whatever the task tree is done
    with. Written by hand: it is 'start(recipe, setupHandler, doneHandler,
    QtTaskTree.CallDoneFlag.Always)'; see the form taking all four.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsingletasktreerunner.html#start
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from . import QtTaskTree
    self.start(
        recipe, setupHandler, doneHandler, QtTaskTree.CallDoneFlag.Always)

  @overload(WAIT['QtTaskTree.Group'], object, object, object)
  def start(
      self,
      recipe: Any,
      setupHandler: Optional[Callable],
      doneHandler: Optional[Callable],
      callDone: Any,
  ) -> None:
    """
    Starts a recipe, as Qt's template 'void
    QtTaskTree::QSingleTaskTreeRunner::start(const Group &recipe,
    SetupHandler &&setupHandler, DoneHandler &&doneHandler, CallDone
    callDone)' does: a task tree running before is reset, a new one is
    made of the recipe, the setup handler is called with it, and it is
    started; when it is done, the done handler is called where 'callDone'
    says so. Written by hand: Qt's template is one line, its inner step
    'startImpl' with what Qt's 'wrapTreeSetupHandler' and
    'wrapTreeDoneHandler' give for the handlers, and so is this, by the
    ritual of 'startImpl' and rituals written by hand; see '_startForQt'.

    Python holds the setup handler until the task tree has started, and
    the done handler until Qt removes the task tree, done or reset. What a
    handler raises, and 'TypeError' where it gives anything but None, is
    raised where Python was, by 'Rituals.keepException'; Qt goes on as
    after a handler that gave nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsingletasktreerunner.html#start

    Parameters
    ----------

    recipe : QtTaskTree.Group
      Passed on as a value: Qt reads the C++ QtTaskTree::Group, which stays
      Python's own.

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
    #  void QtTaskTree::QSingleTaskTreeRunner::startImpl(const Group &recipe,
    #      const TreeSetupHandler &setupHandler, const TreeDoneHandler
    #      &doneHandler, CallDone callDone)
    QSingleTaskTreeRunner._startForQt(
        self,
        'ritual_ZN10QtTaskTree21QSingleTaskTreeRunner9startImplERKNS_5GroupE'
        'RKSt8functionIFvRNS_9QTaskTreeEEERKS4_IFvRKS5_NS_8DoneWithEEE6QFlag'
        'sINS_12CallDoneFlagEE',
        recipe, setupHandler, doneHandler, callDone)

  @overload(WAIT['QtTaskTree.Group'], object, object, object)
  def startImpl(
      self,
      recipe: Any,
      setupHandler: Optional[Callable],
      doneHandler: Optional[Callable],
      callDone: Any,
  ) -> None:
    """
    Calls Qt's private 'void QtTaskTree::QSingleTaskTreeRunner::startImpl(
    const Group &recipe, const TreeSetupHandler &setupHandler, const
    TreeDoneHandler &doneHandler, CallDone callDone)', the inner step of
    'start': a task tree running before is reset, a new one is made of the
    recipe, the setup handler is called with it, and it is started; when it
    is done, the done handler is called where 'callDone' says so. Written by
    hand, on the ritual of 'startImpl' and the rituals written by hand for
    'start'; see '_implHandlers' and '_startForQt'.

    Python holds the setup handler until the task tree has started, and
    the done handler until Qt removes the task tree, done or reset. What a
    handler raises is raised where Python was, by 'Rituals.keepException';
    Qt goes on as after a handler that gave nothing.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qsingletasktreerunner.html

    Parameters
    ----------

    recipe : QtTaskTree.Group
      Passed on as a value: Qt reads the C++ QtTaskTree::Group, which stays
      Python's own.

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
    setup, done = QSingleTaskTreeRunner._implHandlers(
        setupHandler, doneHandler)
    #  void QtTaskTree::QSingleTaskTreeRunner::startImpl(const Group &recipe,
    #      const TreeSetupHandler &setupHandler, const TreeDoneHandler
    #      &doneHandler, CallDone callDone)
    QSingleTaskTreeRunner._startForQt(
        self,
        'ritual_ZN10QtTaskTree21QSingleTaskTreeRunner9startImplERKNS_5GroupE'
        'RKSt8functionIFvRNS_9QTaskTreeEEERKS4_IFvRKS5_NS_8DoneWithEEE6QFlag'
        'sINS_12CallDoneFlagEE',
        recipe, setup, done, callDone)
