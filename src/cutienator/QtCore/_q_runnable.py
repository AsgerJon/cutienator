"""
QRunnable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qrunnable.h, Qt 6.12.0. Changes made here are lost, save 'create',
#  written by hand on 2026-12-06, and 'create', written by hand on
#  2026-12-23, and 'create', written by hand on 2026-12-24, and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from collections.abc import Callable
from typing import TYPE_CHECKING
from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, CuteNum, MetaCute
from ..occult import Rituals, Ugly
from . import QList
#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QRunnable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRunnable: a plain Python object standing in front of
  one C++ QRunnable.

  What exists
  -----------

  Every function of Qt's QRunnable that has a ritual and that Python can call
  so far, 4 names in all: 'run', 'create', 'autoDelete', 'setAutoDelete'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRunnable::~QRunnable()': the destructor: Python never removes a
    C++ QRunnable.

  What has no ritual
  ------------------

  3 of the 10 functions Qt declares: 3 forbidden. Its 1 template, 'create',
  has a ritual written by hand.

  What to expect
  --------------

  - The C++ QRunnable is created at the first use, not by 'QRunnable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRunnable.
  - Qt's template taking a functor, 'create', is written by hand, on a
    ritual written by hand: any callable of Python that can be called with
    nothing is taken, as 'QRunnable.create(function)'. Python holds the
    function as long as Qt keeps the runnable, and what it raises in the
    thread running it is raised by 'waitForDone' of the pool, or else out of
    'app.exec()'; see 'RaisedElsewhere'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRunnable'

  #  A C++ QRunnable Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRunnable'

  #  The functions Qt calls itself that QRunnable is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'run': (
          ('_ZN9QRunnable3runEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def autoDelete(self) -> bool:
    """
    Calls Qt's 'bool QRunnable::autoDelete() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#autoDelete
    """
    #  bool QRunnable::autoDelete() const
    return self.uglySide.call('ritual_ZNK9QRunnable10autoDeleteEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setAutoDelete(self, autoDelete: bool) -> None:
    """
    Calls Qt's 'void QRunnable::setAutoDelete(bool autoDelete)'.

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#setAutoDelete

    Parameters
    ----------

    autoDelete : bool
      Passed on as it is.
    """
    #  void QRunnable::setAutoDelete(bool autoDelete)
    self.uglySide.call('ritual_ZN9QRunnable13setAutoDeleteEb', autoDelete)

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
    Notes what was given, for Qt's 'QRunnable::QRunnable()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#QRunnable
    """
    #  QRunnable::QRunnable()
    self._noteCreation(QRunnable, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QRunnableC1Ev',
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

  @AbstractCute
  def run(self) -> None:
    """
    Qt's 'void QRunnable::run()', an abstract method: a class built on
    QRunnable writes it, and Qt calls what it wrote. No object is made of a
    class that leaves it unwritten; see 'AbstractCute'. Called on an eldritch
    object, one Qt made of a class of its own that writes the method in C++,
    it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#run

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QRunnable, as
      'super().run()': Qt has no 'run' of its own to run.
    """
    #  void QRunnable::run()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QRunnable has no 'run' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN9QRunnable3runEv')

  @staticmethod
  @overload(Callable)
  def create(functionToRun: Callable) -> QRunnable:
    """
    Gives a new QRunnable whose 'run' calls a function, as Qt's template
    'QRunnable *QRunnable::create(Callable &&functionToRun)' does:
    'QThreadPool.globalInstance().start(QRunnable.create(function))'.
    Written by hand: a ritual written by hand runs Qt's template with a
    functor of C++ that calls the function of Python.

    Qt keeps the functor inside the runnable, and Python holds the
    function exactly as long: it is let go when Qt removes the runnable,
    as a QThreadPool does after running it ('autoDelete' is True, as Qt
    makes it). The function is called in the thread that runs the
    runnable. What it raises is raised by whoever waits for the pool, as by
    'waitForDone', and else in the thread of the application, out of
    'app.exec()'; see 'RaisedElsewhere' (2026-12-24, the ledger's P278).

    Qt's own words: https://doc.qt.io/qt-6/qrunnable.html#create

    Parameters
    ----------

    functionToRun : Callable
      The function, called with nothing. None is refused, as C++ refuses
      'nullptr'.

    Returns
    -------

    QRunnable
      The cute object standing for the runnable, of a class of C++ that runs
      the function; 'run' of the cute object stays the abstract method of
      QRunnable. Once Qt has removed it every use raises 'RuntimeError'.

    Raises
    ------

    TypeError
      The function cannot be called with nothing, which the C++ compiler
      refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import inspect
    import itertools
    try:
      signature = inspect.signature(functionToRun)
    except (TypeError, ValueError):
      #  A callable Python cannot read the parameters of is taken as it is.
      signature = None
    if signature is not None:
      try:
        signature.bind()
      except TypeError as typeError:
        infoSpec = """Qt's 'QRunnable::create' takes a function it can
        call with nothing, and %r cannot be called so: %s."""
        info = infoSpec % (functionToRun, typeError)
        raise TypeError(' '.join(info.split())) from typeError
    state = globals().get('__runnable_functions__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only addresses:
      #  the function of each runnable by its key, the two functions of C
      #  every runnable calls, and the next key.
      waiting = dict()

      def call(key: int) -> None:
        """Runs the function of a runnable, for Qt."""
        try:
          waiting[key]()
        except BaseException as exception:
          Rituals.keepException(exception)

      def drop(key: int) -> None:
        """Lets go of the function of a runnable Qt removes."""
        waiting.pop(key, None)

      shape = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      state = (waiting, shape(call), shape(drop), itertools.count(1))
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__runnable_functions__', state)
    waiting, call, drop, keys = state
    if 'QtCore' not in Ugly.__end_calls__:
      #  A QThreadPool removes it once it has run, and it tells of that.
      Ugly.startTelling('QtCore')
    key = next(keys)
    waiting[key] = functionToRun
    try:
      address = Rituals.callFrom(
          'QtCore', 'ritual_cute_runnable_create',
          ctypes.cast(call, ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, key)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      waiting.pop(key, None)
      raise
    return QRunnable._cuteAnew(address)
