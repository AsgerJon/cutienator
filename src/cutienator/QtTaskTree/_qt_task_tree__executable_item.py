"""
QtTaskTree::ExecutableItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost, save
#  '_keepForQt', '_countTaken', 'connectWrapper', 'withAccept',
#  'withCancel', 'withTimeout', written by hand on 2026-12-06, and
#  '__init__', '__invert__', '__and__', '__or__', written by hand on
#  2026-12-07, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from collections.abc import Callable, Iterable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QtTaskTree

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional, Tuple


class ExecutableItem(QtTaskTree.GroupItem):
  """
  The cute side of Qt's QtTaskTree::ExecutableItem: a plain Python object
  standing in front of one C++ QtTaskTree::ExecutableItem.

  It is built on the cute 'QtTaskTree::GroupItem', as Qt's
  QtTaskTree::ExecutableItem is built on Qt's QtTaskTree::GroupItem, and has
  everything that class has.

  C++ hands a QtTaskTree::ExecutableItem around as a copy, so every C++
  QtTaskTree::ExecutableItem behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtTaskTree::ExecutableItem that has a ritual and
  that Python can call so far, 8 names in all: 'withLog', 'withCancel',
  'withAccept', 'connectWrapper', 'withTimeout', '__invert__', '__and__',
  '__or__'. It can be made from Python, in 5 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Group QtTaskTree::ExecutableItem::withCancelImpl(const
    ConnectWrapper &connectWrapper, const GroupItems &postCancelRecipe)
    const': names 'QtTaskTree::ExecutableItem::ConnectWrapper', which has no
    cute class yet.
  - Qt's 'Group QtTaskTree::ExecutableItem::withAcceptImpl(const
    ConnectWrapper &connectWrapper) const': names
    'QtTaskTree::ExecutableItem::ConnectWrapper', which has no cute class
    yet.
  - Qt's 'QtTaskTree::ExecutableItem::~ExecutableItem()': the destructor:
    Python removes its C++ QtTaskTree::ExecutableItem by it, and has no other
    use for it.

  What has no ritual
  ------------------

  None of the 16 functions Qt declares: its 3 templates, 'withCancel',
  'withAccept' and 'connectWrapper', have a ritual written by hand each.

  What to expect
  --------------

  - The C++ QtTaskTree::ExecutableItem is created at the first use, not by
    'QtTaskTree::ExecutableItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtTaskTree::ExecutableItem back gives a copy the
    ritual made for Python, in a new cute QtTaskTree::ExecutableItem.
  - Each name of Qt's QtTaskTree::ExecutableItem that has no cute function
    yet, 'withAcceptImpl', 'withCancelImpl', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's templates taking a getter, 'withCancel' and 'withAccept', are
    written by hand. The getter is any callable of Python that can be
    called with nothing and gives a signal read through its object, which
    is Python's form of Qt's 'ObjectSignal': 'item.withCancel(lambda:
    button.clicked)', and with the items to run after a cancel, the list in
    braces of C++ as one iterable, 'item.withCancel(getter, [first,
    second])'. Python holds the getter as long as a copy of the group Qt
    gives may call it, and lets go of it with the last one. What the getter
    raises as a task starts is raised where Python next comes back from Qt.
    'connectWrapper', their inner step, gives the function that calls the
    getter and connects for them.
  - 'withTimeout', taking a handler Qt keeps, is written by hand on a
    ritual written by hand: the time limit is a timedelta of whole
    milliseconds and the handler any callable taking nothing, or None:
    'item.withTimeout(timedelta(seconds=2), onTimeout)'. Python holds the
    handler as long as a copy of the group may call it.
  - Qt's operators making a Group, '!', '&&' and '||', which Python lets
    no class take, are '~item', 'first & second' and 'first | second', as
    Python's own libraries write such operators; '&' and '|' take a
    'QtTaskTree.DoneResult' on the right as well, as Qt's do: 'item &
    QtTaskTree.DoneResult.Error'. Written by hand. Anything else on the
    right gives 'NotImplemented', and Python raises 'TypeError'.
  - A QtTaskTree::ElseItem or QtTaskTree::ThenItem is made a
    QtTaskTree::ExecutableItem by 'QtTaskTree.ExecutableItem(item)', at
    once, through Qt's 'operator ExecutableItem()' of its class, and every
    function taking a QtTaskTree::ExecutableItem takes one as well, as in
    C++. Written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::ExecutableItem'

  #  What C++ makes a QtTaskTree::ExecutableItem of, unasked, where one is
  #  taken: written by hand on 2026-12-07, a QtTaskTree::ElseItem and a
  #  QtTaskTree::ThenItem, whose 'operator ExecutableItem()' C++ calls
  #  unasked. A call given one where a QtTaskTree::ExecutableItem is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QtTaskTree::ElseItem', 'QtTaskTree::ThenItem')

  #  Qt's '~QtTaskTree::ExecutableItem()'. Naming it makes this a value
  #  class: Python owns every C++ QtTaskTree::ExecutableItem behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QtTaskTree14ExecutableItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def withLog(self, logName: str) -> QtTaskTree.Group:
    """
    Calls Qt's 'Group QtTaskTree::ExecutableItem::withLog(const QString
    &logName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executableitem.html#withLog

    Parameters
    ----------

    logName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QtTaskTree.Group
      A new cute QtTaskTree::Group around the copy Qt gave back. Python owns
      it.
    """
    #  Group QtTaskTree::ExecutableItem::withLog(const QString &logName)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10QtTaskTree14ExecutableItem7withLogERK7QString', logName,
    )
    return QtTaskTree.Group._cuteOwning(address)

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
  def _keepForQt(
      ritual: str,
      function: Callable,
      failing: Any,
      shape: Tuple[Any, ...],
      *args: Any,
  ) -> Any:
    """
    Runs a ritual written by hand that hands Qt a function of Python to
    keep, and gives what the ritual gives. Written by hand, for the
    functions of QtTaskTree that take a handler: 'withCancel' and
    'withAccept' here, 'Group.onGroupSetup' and 'Group.onGroupDone',
    'QSyncTask(handler)', and 'start' and 'enqueue' of the three task tree
    runners.

    The ritual is handed three things before 'args': the address of a
    function of C that calls the function of Python, the address of one
    that lets go of it, and a key. It puts them into a functor of C++,
    which Qt keeps and copies as it sees fit. Qt calling a copy calls the
    function of Python with what Qt hands over. When the last copy goes,
    the function is let go: Python holds it exactly as long as Qt may call
    it. What the function raises is kept by 'Rituals.keepException', which
    raises it where Python was, and Qt is told 'failing'. While an
    exception is kept that is still to be raised, the function is not
    called, and Qt is told 'failing' at once.

    Parameters
    ----------

    ritual : str
      The ritual, of QtTaskTree. It calls no function of Python itself.

    function : Callable
      The function Qt is to call, with what the functor hands over.

    failing : Any
      What Qt is told where the function raised: a number, or None for a
      functor giving nothing.

    shape : Tuple[Any, ...]
      The types of C of the function, as ctypes names them: what it gives,
      None for nothing, then what the functor hands it after the key.

    *args : Any
      What the ritual takes after the three.

    Raises
    ------

    NotImplementedError
      This machine has no such ritual. Nothing is kept then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    import itertools
    state = globals().get('__kept_for_qt__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only addresses:
      #  each function by its key, with what Qt is told where it raises;
      #  the function of Python every functor calls; the function of C
      #  every functor lets go by; a function of C around the first for
      #  each shape; and the next key.
      waiting = dict()

      def call(key: int, *handed: Any) -> Any:
        """Calls the function kept under a key, for Qt."""
        kept, told = waiting[key]
        if Rituals.hasKeptException():
          return told
        try:
          return kept(*handed)
        except BaseException as exception:
          Rituals.keepException(exception)
          return told

      def drop(key: int) -> None:
        """Lets go of the function kept under a key, for Qt."""
        waiting.pop(key, None)

      state = (
          waiting, call, ctypes.CFUNCTYPE(None, ctypes.c_void_p)(drop),
          dict(), itertools.count(1),
      )
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__kept_for_qt__', state)
    waiting, call, drop, shapes, keys = state
    if shape not in shapes:
      shapes.setdefault(shape, ctypes.CFUNCTYPE(
          shape[0], ctypes.c_void_p, *shape[1:])(call))
    key = next(keys)
    waiting[key] = (function, failing)
    try:
      return Rituals.callFrom(
          'QtTaskTree', ritual,
          ctypes.cast(shapes[shape], ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, key, *args)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it. Such a
      #  ritual calls no function of Python, so nothing else raises this.
      waiting.pop(key, None)
      raise

  @staticmethod
  def _countTaken(handler: Any, most: int, takes: str) -> int:
    """
    Gives how many of the arguments Qt hands a handler a function of
    Python takes: the most it can be called with, from 'most' down to
    none. It is then handed the first ones, as a function connected to a
    signal is. Written by hand, for the functions of QtTaskTree that take
    a handler: C++ picks the form of a handler by the types of its
    parameters as it compiles, and Python has their count.

    A parameter with a default counts as one the function takes, as for a
    signal: 'lambda result=None: ...' is handed the first argument. A cute
    function of overloads takes the most that one of its forms takes, of
    those taking 'most' or fewer, and is refused where none does. A
    callable Python cannot read the parameters of is handed everything.

    Parameters
    ----------

    handler : Any
      The function.

    most : int
      How many arguments Qt hands over.

    takes : str
      What Qt takes, in words, for the refusal.

    Raises
    ------

    TypeException
      'handler' cannot be called.

    TypeError
      The function can be called with none of the counts, which the C++
      compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import inspect
    from worktoy.waitaminute import TypeException
    from ..cute import Signal
    if not callable(handler):
      raise TypeException('handler', handler, Callable)
    if Signal._findDispatcher(handler) is not None:
      #  The forms of a cute function of overloads, each taking as many
      #  arguments as it has types: the one taking the most Qt hands
      #  over, and a refusal where none can be called so, as C++
      #  refuses such a handler.
      forms = Signal._readFormsOf(handler)
      fitting = [len(form) for form in forms if len(form) <= most]
      if fitting:
        return max(fitting)
      signature = ' or '.join(
          '(%s)' % ', '.join(getattr(each, '__name__', str(each))
                             for each in form) for form in forms)
    else:
      try:
        signature = inspect.signature(handler)
      except (TypeError, ValueError):
        return most
      for count in range(most, -1, -1):
        try:
          signature.bind(*(None,) * count)
        except TypeError:
          continue
        return count
    infoSpec = """Qt takes %s, and %r cannot be called so: it is called
    as %s."""
    info = infoSpec % (takes, handler, signature)
    raise TypeError(' '.join(info.split()))

  def __copy__(self) -> ExecutableItem:
    """
    Gives a new QtTaskTree::ExecutableItem made by Qt's copy constructor: a
    C++ QtTaskTree::ExecutableItem of its own, which Python owns, holding
    what this one holds.
    """
    return ExecutableItem(self)

  def __deepcopy__(self, memo: dict) -> ExecutableItem:
    """As '__copy__': C++ copies a QtTaskTree::ExecutableItem whole."""
    return ExecutableItem(self)

  def __invert__(self) -> QtTaskTree.Group:
    """
    Calls Qt's 'Group operator!(const ExecutableItem &item)' for '~item':
    a group running this item and done with the opposite of what it is
    done with, success for an error and an error for success, as Qt
    says. Written by hand on 2026-12-07: Python lets no class take 'not',
    which gives a bool, so the C++ operator '!' making a group is '~', as
    Python's own libraries write such an operator.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executableitem.html#operator!

    Returns
    -------

    QtTaskTree.Group
      A new cute QtTaskTree::Group around the copy Qt gave back. Python owns
      it.
    """
    #  Group operator!(const ExecutableItem &item)
    address = Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTreentERKNS_14ExecutableItemE',
        self._valueOf(self),
    )
    return QtTaskTree.Group._cuteOwning(address)

  @overload(THIS)
  def __and__(self, second: ExecutableItem) -> QtTaskTree.Group:
    """
    Calls Qt's 'Group operator&&(const ExecutableItem &first, const
    ExecutableItem &second)' for 'first & second': a group running the
    two in turn, which stops at the first error and is done with success
    only where both are, as Qt says. Written by hand on 2026-12-07:
    Python lets no class take 'and', which gives one of the two, so the
    C++ operator '&&' making a group is '&', as Python's own libraries
    write such an operator.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executableitem.html#operator&&

    Parameters
    ----------

    second : ExecutableItem
      Passed on as a value: Qt reads the C++ QtTaskTree::ExecutableItem,
      which stays Python's own.

    Returns
    -------

    QtTaskTree.Group
      A new cute QtTaskTree::Group around the copy Qt gave back. Python owns
      it.
    """
    #  Group operator&&(const ExecutableItem &first, const ExecutableItem
    #      &second)
    address = Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTreeaaERKNS_14ExecutableItemES2_',
        self._valueOf(self), self._valueOf(second),
    )
    return QtTaskTree.Group._cuteOwning(address)

  @overload(QtTaskTree.DoneResult)
  def __and__(self, result: QtTaskTree.DoneResult) -> QtTaskTree.Group:
    """
    Calls Qt's 'Group operator&&(const ExecutableItem &item, DoneResult
    result)' for 'item & result': a group running this item, done as the
    item is for 'DoneResult.Success', and with an error whatever the item
    is done with for 'DoneResult.Error', as Qt says. Written by hand on
    2026-12-07: the C++ operator '&&' making a group is '&', as for two
    items.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executableitem.html#operator&&

    Parameters
    ----------

    result : QtTaskTree.DoneResult
      Passed on as its number.

    Returns
    -------

    QtTaskTree.Group
      A new cute QtTaskTree::Group around the copy Qt gave back. Python owns
      it.
    """
    #  Group operator&&(const ExecutableItem &item, DoneResult result)
    address = Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZN10QtTaskTreeaaERKNS_14ExecutableItemENS_10DoneResultE',
        self._valueOf(self), result.value,
    )
    return QtTaskTree.Group._cuteOwning(address)

  @overload.fallback
  def __and__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __or__(self, second: ExecutableItem) -> QtTaskTree.Group:
    """
    Calls Qt's 'Group operator||(const ExecutableItem &first, const
    ExecutableItem &second)' for 'first | second': a group running the
    two in turn, which stops at the first success and is done with an
    error only where both are, as Qt says. Written by hand on 2026-12-07:
    Python lets no class take 'or', which gives one of the two, so the
    C++ operator '||' making a group is '|', as Python's own libraries
    write such an operator.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executableitem.html#operator||

    Parameters
    ----------

    second : ExecutableItem
      Passed on as a value: Qt reads the C++ QtTaskTree::ExecutableItem,
      which stays Python's own.

    Returns
    -------

    QtTaskTree.Group
      A new cute QtTaskTree::Group around the copy Qt gave back. Python owns
      it.
    """
    #  Group operator||(const ExecutableItem &first, const ExecutableItem
    #      &second)
    address = Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTreeooERKNS_14ExecutableItemES2_',
        self._valueOf(self), self._valueOf(second),
    )
    return QtTaskTree.Group._cuteOwning(address)

  @overload(QtTaskTree.DoneResult)
  def __or__(self, result: QtTaskTree.DoneResult) -> QtTaskTree.Group:
    """
    Calls Qt's 'Group operator||(const ExecutableItem &item, DoneResult
    result)' for 'item | result': a group running this item, done as the
    item is for 'DoneResult.Error', and with success whatever the item is
    done with for 'DoneResult.Success', as Qt says. Written by hand on
    2026-12-07: the C++ operator '||' making a group is '|', as for two
    items.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executableitem.html#operator||

    Parameters
    ----------

    result : QtTaskTree.DoneResult
      Passed on as its number.

    Returns
    -------

    QtTaskTree.Group
      A new cute QtTaskTree::Group around the copy Qt gave back. Python owns
      it.
    """
    #  Group operator||(const ExecutableItem &item, DoneResult result)
    address = Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZN10QtTaskTreeooERKNS_14ExecutableItemENS_10DoneResultE',
        self._valueOf(self), result.value,
    )
    return QtTaskTree.Group._cuteOwning(address)

  @overload.fallback
  def __or__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtTaskTree::ExecutableItem::ExecutableItem()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executableitem.html#ExecutableItem
    """
    #  QtTaskTree::ExecutableItem::ExecutableItem()
    self._noteCreation(ExecutableItem, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree14ExecutableItemC1Ev',
    ))

  @overload(QtTaskTree.GroupItem.TaskHandler)
  def __init__(self, handler: QtTaskTree.GroupItem.TaskHandler) -> None:
    """
    Notes what was given, for Qt's
    'QtTaskTree::ExecutableItem::ExecutableItem(const TaskHandler &handler)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executableitem.html#ExecutableItem

    Parameters
    ----------

    handler : QtTaskTree.GroupItem.TaskHandler
      Passed on as a value: Qt reads the C++
      QtTaskTree::GroupItem::TaskHandler, which stays Python's own.
    """
    #  QtTaskTree::ExecutableItem::ExecutableItem(const TaskHandler &handler)
    self._noteCreation(ExecutableItem, lambda: Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZN10QtTaskTree14ExecutableItemC1ERKNS_9GroupItem11TaskHandl'
        'erE',
        self._valueOf(handler),
    ))

  @overload(THIS)
  def __init__(self, other: ExecutableItem) -> None:
    """
    Notes what was given, for Qt's
    'QtTaskTree::ExecutableItem::ExecutableItem(const
    QtTaskTree::ExecutableItem &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executableitem.html#ExecutableItem

    Parameters
    ----------

    other : ExecutableItem
      Passed on as a value: Qt reads the C++ QtTaskTree::ExecutableItem,
      which stays Python's own.
    """
    #  QtTaskTree::ExecutableItem::ExecutableItem(const
    #      QtTaskTree::ExecutableItem &other)
    self._noteCreation(ExecutableItem, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree14ExecutableItemC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(WAIT['QtTaskTree.ElseItem'])
  def __init__(self, item: QtTaskTree.ElseItem) -> None:
    """
    Makes the item an else item stands for, as C++ makes it with Qt's
    'QtTaskTree::ElseItem::operator ExecutableItem() const':
    'QtTaskTree.ExecutableItem(elseItem)'. Written by hand on 2026-12-07,
    on the ritual of the operator in the ritual file of
    QtTaskTree::ElseItem.

    The item is made at once, not at the first use, as C++ makes it where
    it is asked for.

    Qt's own words: Qt documents neither QtTaskTree::ElseItem nor its
    operator; what Qt says of 'If' and 'Else' tells what the item runs.

    Parameters
    ----------

    item : QtTaskTree.ElseItem
      Qt reads the C++ QtTaskTree::ElseItem, which stays Python's own.
    """
    #  ExecutableItem QtTaskTree::ElseItem::operator ExecutableItem() const
    self._noteCreation(ExecutableItem, lambda: Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZNK10QtTaskTree8ElseItemcvNS_14ExecutableItemEEv',
        self._valueOf(item),
    ))
    self._getUglySide()

  @overload(WAIT['QtTaskTree.ThenItem'])
  def __init__(self, item: QtTaskTree.ThenItem) -> None:
    """
    Makes the item a then item stands for, as C++ makes it with Qt's
    'QtTaskTree::ThenItem::operator ExecutableItem() const':
    'QtTaskTree.ExecutableItem(thenItem)'. Written by hand on 2026-12-07,
    on the ritual of the operator in the ritual file of
    QtTaskTree::ThenItem.

    The item is made at once, not at the first use, as C++ makes it where
    it is asked for.

    Qt's own words: Qt documents neither QtTaskTree::ThenItem nor its
    operator; what Qt says of 'If' and 'Then' tells what the item runs.

    Parameters
    ----------

    item : QtTaskTree.ThenItem
      Qt reads the C++ QtTaskTree::ThenItem, which stays Python's own.
    """
    #  ExecutableItem QtTaskTree::ThenItem::operator ExecutableItem() const
    self._noteCreation(ExecutableItem, lambda: Rituals.callFrom(
        'QtTaskTree',
        'ritual_ZNK10QtTaskTree8ThenItemcvNS_14ExecutableItemEEv',
        self._valueOf(item),
    ))
    self._getUglySide()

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
  @overload(Callable)
  def connectWrapper(getter: Callable) -> Callable:
    """
    Gives the function that connects for 'withCancel' and 'withAccept', as
    Qt's template 'ConnectWrapper
    QtTaskTree::ExecutableItem::connectWrapper(ObjectSignalGetter &&getter)'
    does, their inner step. Written by hand, in Python, on a ritual written
    by hand that connects.

    Qt's 'ObjectSignal', an object with one of its signals, is in Python
    the signal read through its object, as 'timer.timeout'. So the getter
    is a function taking nothing and giving one, as 'lambda:
    timer.timeout', where C++ writes '[&] { return makeObjectSignal(&timer,
    &QTimer::timeout); }'.

    Qt calls what this gives as the task starts, with a guard and a
    trigger of its own, each by its address. It calls the getter and
    connects the signal that gives to the trigger as Qt's own wrapper
    does: queued, for one emission, and with the guard as the context, so
    the connection ends with the guard. Of a signal Qt declares in several
    forms, the first is connected, as 'connect' of a signal does.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executableitem.html#connectWrapper

    Parameters
    ----------

    getter : Callable
      The function, called with nothing each time the task starts.

    Returns
    -------

    Callable
      A function taking the address of the guard, a QObject, and the
      address of the trigger, a 'std::function<void ()>' of C++, and
      giving nothing. It raises 'TypeError' where the getter gave anything
      but a signal read through its object, and 'RuntimeError' where Qt
      refused to connect.

    Raises
    ------

    TypeError
      The getter cannot be called with nothing, which the C++ compiler
      refuses. Nothing reaches C++ then.
    """
    ExecutableItem._countTaken(
        getter, 0, 'a getter it can call with nothing')

    def connectForQt(guard: int, trigger: int) -> None:
      """Connects the signal the getter gives to Qt's trigger."""
      from ..cute import Signal
      signal = getter()
      if not isinstance(signal, Signal):
        infoSpec = """The getter of 'withCancel' and 'withAccept' gives a
        signal read through its object, as 'timer.timeout', and %r gave
        %r."""
        raise TypeError(' '.join((infoSpec % (getter, signal)).split()))
      sender = signal._getTiedObject()
      method = signal._findMethods(sender)[0]
      made = Rituals.callFrom(
          'QtTaskTree', 'ritual_cute_connect_trigger',
          sender._addressAs('QObject'), method.methodIndex(), guard,
          trigger)
      if not made:
        infoSpec = """Qt refused to connect %r to its trigger."""
        raise RuntimeError(' '.join((infoSpec % (signal,)).split()))

    return connectForQt

  @overload(Callable)
  def withAccept(self, getter: Callable) -> QtTaskTree.Group:
    """
    Gives a copy of this item that also waits for a signal, as Qt's
    template 'Group
    QtTaskTree::ExecutableItem::withAccept(ObjectSignalGetter &&getter)
    const' does: 'item.withAccept(lambda: button.clicked)'. Written by
    hand: a ritual written by hand runs the one line of Qt's template, its
    inner step 'withAcceptImpl' with what 'connectWrapper' gives for the
    getter.

    The group is done with success once the item is and the signal was
    emitted, and with an error as soon as the item is, as Qt says. Qt
    calls the getter each time the group starts, and connects then: an
    emission before that is not seen. Python holds the getter as long as a
    copy of the group may call it, a recipe and a running task tree among
    them, and lets go of it with the last one. What the getter raises, and
    'TypeError' where it gives anything but a signal read through its
    object, is raised where Python was, by 'Rituals.keepException'; the
    group then waits for a signal nothing connects.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executableitem.html#withAccept

    Parameters
    ----------

    getter : Callable
      A function taking nothing and giving a signal read through its
      object, as 'lambda: timer.timeout'; see 'connectWrapper'.

    Returns
    -------

    QtTaskTree.Group
      A new cute QtTaskTree::Group around the copy Qt gave back. Python owns
      it.

    Raises
    ------

    TypeError
      The getter cannot be called with nothing, which the C++ compiler
      refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    address = ExecutableItem._keepForQt(
        'ritual_cute_with_accept', ExecutableItem.connectWrapper(getter),
        None, (None, ctypes.c_void_p, ctypes.c_void_p),
        self._valueOf(self))
    return QtTaskTree.Group._cuteOwning(address)

  @staticmethod
  def withAcceptImpl(*__, **_) -> Never:
    """
    Qt's 'Group QtTaskTree::ExecutableItem::withAcceptImpl(const
    ConnectWrapper &connectWrapper) const': names
    'QtTaskTree::ExecutableItem::ConnectWrapper', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QtTaskTree.ExecutableItem.withAcceptImpl' has no cute function "
        "yet. Qt's 'Group QtTaskTree::ExecutableItem::withAcceptImpl(const "
        "ConnectWrapper &connectWrapper) const': names "
        "'QtTaskTree::ExecutableItem::ConnectWrapper', which has no cute "
        "class yet.")

  @overload(Callable)
  @overload(Callable, Iterable)
  def withCancel(
      self,
      getter: Callable,
      postCancelRecipe: Iterable = (),
  ) -> QtTaskTree.Group:
    """
    Gives a copy of this item that a signal cancels, as Qt's template
    'Group QtTaskTree::ExecutableItem::withCancel(ObjectSignalGetter
    &&getter, std::initializer_list<GroupItem> postCancelRecipe) const'
    does: 'item.withCancel(lambda: button.clicked)', or the same with the
    items to run after a cancel, the list in braces of C++ as one iterable
    of Python: 'item.withCancel(getter, [first, second])'. Written by hand:
    a ritual written by hand runs the one line of Qt's template, its inner
    step 'withCancelImpl' with what 'connectWrapper' gives for the getter.

    When the signal is emitted while the item runs, the item is canceled,
    the items of 'postCancelRecipe' run, and the group is done with an
    error; when the item is done first, the group is done as the item is,
    as Qt says. Qt calls the getter each time the group starts, and
    connects then: an emission before that is not seen. Python holds the
    getter as long as a copy of the group may call it, a recipe and a
    running task tree among them, and lets go of it with the last one.
    What the getter raises, and 'TypeError' where it gives anything but a
    signal read through its object, is raised where Python was, by
    'Rituals.keepException'; the item then runs with nothing to cancel it.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executableitem.html#withCancel

    Parameters
    ----------

    getter : Callable
      A function taking nothing and giving a signal read through its
      object, as 'lambda: timer.timeout'; see 'connectWrapper'.

    postCancelRecipe : Iterable
      A list, a tuple or any other iterable of Python, holding
      QtTaskTree::GroupItem objects and nothing else. Qt keeps a copy of
      each. May be left out, as in Qt: nothing runs after a cancel then.

    Returns
    -------

    QtTaskTree.Group
      A new cute QtTaskTree::Group around the copy Qt gave back. Python owns
      it.

    Raises
    ------

    TypeError
      The getter cannot be called with nothing, which the C++ compiler
      refuses. Nothing reaches C++ then.

    TypeException
      'postCancelRecipe' holds something that is no QtTaskTree::GroupItem.
      Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from worktoy.waitaminute import TypeException
    connect = ExecutableItem.connectWrapper(getter)
    items = [*postCancelRecipe]
    for index, item in enumerate(items):
      if not isinstance(item, QtTaskTree.GroupItem):
        raise TypeException(
            'postCancelRecipe[%d]' % index, item, QtTaskTree.GroupItem)
    #  The ritual takes the addresses of the items, as an array, and their
    #  count. 'items' holds the items until it has run.
    addresses = [self._valueOf(item) for item in items]
    array = (ctypes.c_void_p * len(items))(*addresses)
    address = ExecutableItem._keepForQt(
        'ritual_cute_with_cancel', connect, None,
        (None, ctypes.c_void_p, ctypes.c_void_p), self._valueOf(self),
        ctypes.addressof(array), len(items))
    return QtTaskTree.Group._cuteOwning(address)

  @staticmethod
  def withCancelImpl(*__, **_) -> Never:
    """
    Qt's 'Group QtTaskTree::ExecutableItem::withCancelImpl(const
    ConnectWrapper &connectWrapper, const GroupItems &postCancelRecipe)
    const': names 'QtTaskTree::ExecutableItem::ConnectWrapper', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QtTaskTree.ExecutableItem.withCancelImpl' has no cute function "
        "yet. Qt's 'Group QtTaskTree::ExecutableItem::withCancelImpl(const "
        "ConnectWrapper &connectWrapper, const GroupItems "
        "&postCancelRecipe) const': names "
        "'QtTaskTree::ExecutableItem::ConnectWrapper', which has no cute "
        "class yet.")

  def withTimeout(
      self,
      timeout: timedelta,
      handler: Optional[Callable] = None,
  ) -> QtTaskTree.Group:
    """
    Gives a copy of this item that a time limit cancels, as Qt's 'Group
    QtTaskTree::ExecutableItem::withTimeout(std::chrono::milliseconds
    timeout, const std::function<void ()> &handler) const' does:
    'item.withTimeout(timedelta(seconds=2))', or the same with a function
    Qt calls when the time runs out, 'item.withTimeout(timedelta(seconds=2),
    onTimeout)'. Written by hand, on the ritual 'ritual_cute_with_timeout',
    written by hand, as Qt takes a function of C++ for the handler.

    When the time runs out before the item is done, the item is canceled,
    the handler is called and the group is done with an error; when the
    item is done first, the group is done as the item is, as Qt says.
    Python holds the handler as long as a copy of the group may call it,
    a recipe and a running task tree among them, and lets go of it with
    the last one. What the handler raises is raised where Python was, by
    'Rituals.keepException'; the group is then done as without one.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-executableitem.html#withTimeout

    Parameters
    ----------

    timeout : timedelta
      The time limit: Python's form of C++'s 'std::chrono::milliseconds',
      a whole number of milliseconds, as C++ makes 'milliseconds' of no
      finer duration without being told.

    handler : Optional[Callable]
      Any callable of Python that can be called with nothing; what it
      gives is not used. None, or left out, as in Qt, for no handler.

    Returns
    -------

    QtTaskTree.Group
      A new cute QtTaskTree::Group around the copy Qt gave back. Python owns
      it.

    Raises
    ------

    TypeException
      'timeout' is no timedelta, or 'handler' cannot be called. Nothing
      reaches C++ then.

    ValueError
      'timeout' is no whole number of milliseconds. Nothing reaches C++
      then.

    TypeError
      The handler cannot be called with nothing, which the C++ compiler
      refuses. Nothing reaches C++ then.
    """
    #  Group QtTaskTree::ExecutableItem::withTimeout(
    #      std::chrono::milliseconds timeout, const std::function<void ()>
    #      &handler) const
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from datetime import timedelta
    from worktoy.waitaminute import TypeException
    if not isinstance(timeout, timedelta):
      raise TypeException('timeout', timeout, timedelta)
    #  A timedelta holds at most 999999999 days, whose milliseconds fit in
    #  the 64 bits of C++'s 'milliseconds' with room to spare.
    count, rest = divmod(timeout, timedelta(milliseconds=1))
    if rest:
      infoSpec = """Qt counts the time limit of 'withTimeout' in whole
      milliseconds, and %r is none."""
      raise ValueError(' '.join((infoSpec % (timeout,)).split()))
    if handler is None:
      address = Rituals.callFrom(
          'QtTaskTree', 'ritual_cute_with_timeout', None, None, None,
          self._valueOf(self), count)
      return QtTaskTree.Group._cuteOwning(address)
    ExecutableItem._countTaken(
        handler, 0, 'a handler it can call with nothing')
    address = ExecutableItem._keepForQt(
        'ritual_cute_with_timeout', handler, None, (None,),
        self._valueOf(self), count)
    return QtTaskTree.Group._cuteOwning(address)
