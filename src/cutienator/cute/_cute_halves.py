"""
CuteHalves settles a class of a program built on several classes of Qt.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23 (the ledger's P222); see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import functools
import weakref
from types import FunctionType
from typing import TYPE_CHECKING

from worktoy.dispatch import Dispatcher
from worktoy.mcls import BaseSpace
from worktoy.waitaminute.dispatch import DispatchException

from ..occult import HalfAddress
from . import CuteSpace, YieldingDispatcher

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple


class CuteHalves:
  """
  A class of a program may be built on several classes of Qt of which none is
  built on another:

    class Worker(QObject, QRunnable):
      done = Signal(int)

      def run(self) -> None:
        self.done.emit(5)

    worker = Worker()
    worker.done.connect(print)
    QThreadPool.globalInstance().start(worker)

  C++ gives an object of such a class a part for each, and so does
  cutienator: a 'Worker' stands for two C++ objects, a QObject and a
  QRunnable, its halves. PySide6 does the same.

  How it works
  ------------

  - The first half is that of the class built on QObject, wherever the class
    statement names it, or else of the class named first. The object itself
    is its cute side, as for any class: signals, parents and events are its.
  - For each other class the object holds a cute object of that very class,
    a plain 'QRunnable', which has the C++ object: it is made, handed over
    and removed as any other. To Qt the one standing behind its C++ object is
    the 'Worker', so what Qt calls, as 'run', is called on it, and what Qt
    hands back, as an item of a scene, is it; see 'CuteMixin._halfOn'.
  - A function of a class of Qt runs on the half of that class. So those of
    the other classes are turned, once a program builds such a class: called
    on a 'Worker', by 'worker.autoDelete()', 'super().autoDelete()' or
    'QRunnable.autoDelete(self)', each runs on the 'QRunnable'; see 'turn'.
  - Handed to a function of Qt, the 'Worker' is the half the function takes,
    by the name of its ritual; see 'HalfAddress'.

  What to expect
  --------------

  - Each half is made by the '__init__' of its class, as in C++:
    'QGraphicsRectItem.__init__(self, 0, 0, 9, 9)'. One whose '__init__' was
    not called is made of nothing, as C++ has it, or 'TypeError' says that
    it needs more.
  - Where two classes of Qt have a function of one name, the class statement
    says which is meant by 'worker.name()': the first; both can be called by
    their class. 'Box(0, 0, 9, 9)' of a 'class Box(QGraphicsRectItem,
    QRect)' makes the item 9 wide, and 'box.setRect(1, 2, 3, 4)' sets that
    of the item. The next class is asked only where no form of the first
    takes the call, converted as it may be: 'Cell('x')' of a 'class
    Cell(QObject, QTableWidgetItem)' has the text of the item; see
    '_settleForms'.
  - Two classes built on QObject are refused with 'TypeError', as in C++, and
    so are two built on one class of Qt, of which the object would have two,
    or on one of cutienator with functions of Qt, as two lists on QList.
  - Qt removes each half by itself, as it does with an object of its class:
    the parent of a 'Worker' removes the QObject, a QThreadPool the
    QRunnable.

  Written by hand on 2026-12-23 (the ledger's P222).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The classes of Qt whose functions are turned, see 'turn', each with the
  #  number of its turn, and how many there were so far; and by each class
  #  the last of those its dispatchers were put together after.
  __turned_classes__ = weakref.WeakKeyDictionary()  # type: Any
  __turn_count__ = 0  # type: int
  __built_after__ = weakref.WeakKeyDictionary()  # type: Any
  #  What a class says of the C++ objects of its class of Qt, which a class
  #  of a program with several has from the one of its first half.
  __told_by_class__ = (
      '__delete_ritual__', '__watched_by_qt__', '__removed_with__',
      '__takes_other_parent__', '__looks_first__', '__ugly_class__',
      '__virtual_turns__', '__checked_reads__', '__checked_writes__',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _isQtClass(cls: type, beside: Tuple[str, ...] = ()) -> bool:
    """Says whether a class is one of Qt, and none of those named: Python
    answers for these, which need no C++ object of their own."""
    return '__qt_class__' in vars(cls) and cls.__name__ not in beside

  @staticmethod
  def isOurs(cls: type) -> bool:
    """
    Says whether a class is one of cutienator, and no class of a program: a
    class of Qt, or one cutienator has under those, as QList under a
    QPolygonF. The body of a class of Qt says it is one. Its '__module__'
    does not always: that of a specialization, as QList[int], names worktoy,
    which made it.
    """
    package = __name__.partition('.')[0]
    return '__qt_class__' in vars(cls) or (
        cls.__module__.partition('.')[0] == package)

  @staticmethod
  def _isShared(cls: type) -> bool:
    """
    Says whether two halves may not both be built on a class of cutienator:
    a class of Qt, or one with functions of Qt, as QList. Such a function
    runs on one of the two, and nothing says on which. What every cute class
    is built on is none of these, nor is a class that only helps, as
    GlMemory, whose functions are called by those of a half on that half.
    """
    from . import CuteMixin
    if issubclass(CuteMixin, cls) or not CuteHalves.isOurs(cls):
      return False
    return '__qt_class__' in vars(cls) or any(
        isinstance(held, (FunctionType, Dispatcher))
        and not name.startswith('_') for name, held in vars(cls).items())

  @staticmethod
  def _findTurning(
      halves: Tuple[type, ...],
      order: Sequence[type],
      beside: Tuple[str, ...],
  ) -> List[type]:
    """Gives the classes whose functions run on a half after the first: the
    classes of Qt it is built on, and what cutienator has between them, as
    QList under a QPolygonF."""
    others = {each for one in halves[1:] for each in one.__mro__}
    return [
        one for one in order if one in others
        and one.__name__ not in beside
        and CuteHalves.isOurs(one)
        and not issubclass(halves[0], one)]

  @staticmethod
  def findHalves(
      name: str,
      order: Sequence[type],
      beside: Tuple[str, ...],
  ) -> Tuple[type, ...]:
    """
    Gives the classes of Qt a class of a program has a C++ object of each of,
    the first half first, or nothing for one that has one alone.

    Parameters
    ----------

    name : str
      The name of the class, for the message.

    order : Sequence[type]
      The classes it is built on, as Python orders them.

    beside : Tuple[str, ...]
      The names of the classes that need no C++ object of their own; see
      'MetaCute.__beside_classes__'.

    Raises
    ------

    TypeError
      Two of them are built on QObject, or both on another class of Qt or on
      one of cutienator, see '_isShared'. Or a class that needs no C++ object
      stands before the one that has it.
    """
    named = [one for one in order if CuteHalves._isQtClass(one)]
    if len(named) > 1 and named[0].__name__ in beside and not all(
        one.__name__ in beside for one in named):
      infoSpec = """'%s' is built on %s, and on %s before it, which has no
      C++ object of its own. Write %s first, and %s after it."""
      first, other = named[0].__name__, next(
          one.__name__ for one in named if one.__name__ not in beside)
      raise TypeError(' '.join((infoSpec % (
          name, other, first, other, first)).split()))
    named = [one for one in named if one.__name__ not in beside]
    ends = [one for one in named if not any(
        other is not one and issubclass(other, one) for other in named)]
    if len(ends) < 2:
      return ()
    watched = [one for one in ends if one.__watched_by_qt__]
    first = watched[0] if watched else ends[0]
    halves = (first, *(one for one in ends if one is not first))
    for place, one in enumerate(halves):
      for other in halves[place + 1:]:
        shared = [
            each.__name__ for each in order if issubclass(one, each)
            and issubclass(other, each) and each.__name__ not in beside
            and CuteHalves._isShared(each)]
        if not shared:
          continue
        infoSpec = """'%s' is built on %s and on %s, which are both built on
        %s: an object of it would be two of these, and nothing says which one
        is meant. Build it on one of them, and give it an object of the other
        as an attribute."""
        raise TypeError(' '.join((infoSpec % (
            name, one.__name__, other.__name__, shared[0])).split()))
    return halves

  @staticmethod
  def prepare(name: str, space: Any, beside: Tuple[str, ...]) -> None:
    """
    Gets the classes a class of a program is to be built on ready, before it
    is made: where it has several halves, the functions of the classes of all
    but the first are turned; see '_turnFor'. 'MetaCute.__new__' calls this
    for each class statement.

    Parameters
    ----------

    name : str
      The name of the class.

    space : Any
      The 'CuteSpace' its body ran in.

    beside : Tuple[str, ...]
      As for 'findHalves', which refuses what cannot be.
    """
    if dict.__contains__(space, '__qt_class__'):
      return
    order = space.getMRO() or []
    halves = CuteHalves.findHalves(name, order, beside)
    if halves:
      CuteHalves._turnFor(halves, order, beside)

  @staticmethod
  def _turnFor(
      halves: Tuple[type, ...],
      order: Sequence[type],
      beside: Tuple[str, ...],
  ) -> bool:
    """
    Turns the classes whose functions run on a half after the first, see
    '_findTurning', and says whether there was anything to do.

    Each class is turned once. The dispatchers of a class made before hold
    the functions as they were then, so those of each class in the order are
    put together anew where a class it is built on was turned since: now, or
    for another class of a program that is not built on this one.
    """
    HalfAddress.__in_use__ = True
    turning = CuteHalves._findTurning(halves, order, beside)
    turned = CuteHalves.__turned_classes__
    built, isDone = CuteHalves.__built_after__, True
    #  What a class is built on stands after it in the order.
    for one in reversed(order):
      if one in turning and one not in turned:
        CuteHalves.turn(one)
        CuteHalves.__turn_count__ += 1
        turned[one] = CuteHalves.__turn_count__
      elif all(
          turned[each] <= built.get(one, 0) for each in turning
          if issubclass(one, each)):
        continue
      else:
        CuteHalves._createDispatchers(one)
      built[one], isDone = CuteHalves.__turn_count__, False
    return not isDone

  @staticmethod
  def settleClass(cls: type, beside: Tuple[str, ...]) -> None:
    """
    Tells a class of a program just made of its halves; see
    'CuteMixin.__half_classes__'. What is asked of the class about its C++
    objects is answered for the first; see '__told_by_class__'.
    """
    if '__qt_class__' in vars(cls):
      return
    order = cls.__mro__[1:]
    halves = CuteHalves.findHalves(cls.__name__, order, beside)
    if not halves:
      return
    first = halves[0]
    type.__setattr__(cls, '__half_classes__', halves)
    type.__setattr__(cls, '__half_names__', dict())
    type.__setattr__(cls, '__main_order__', (*(
        one for one in cls.__mro__ if not CuteHalves.isOurs(one)
        or issubclass(first, one)),))
    for name in CuteHalves.__told_by_class__:
      told = getattr(first, name)
      if name not in vars(cls) and getattr(cls, name) is not told:
        type.__setattr__(cls, name, told)
    if CuteHalves._turnFor(halves, order, beside):
      #  A class made by calling 'type(QObject)' with a dictionary, of which
      #  'prepare' is not told, has the functions as they were.
      CuteHalves._createDispatchers(cls)
    else:
      CuteHalves._settleForms(cls)

  @staticmethod
  def turn(cls: type) -> None:
    """
    Turns the functions of a class of Qt: called on an object with several
    halves, each runs on the one of the class; see '_turned'. Every form of
    an overloaded name is turned where the class keeps it, so that a class
    made from here on has it so, and the dispatchers of the class are put
    together anew. An abstract method is left as it is: a class of the
    program writes it. So are static functions and class methods, which take
    no object, and what '__virtual_turns__' names: C++ calls that on the
    object of the program, whose function it calls.
    """
    space = vars(cls).get('__namespace__', None)
    if isinstance(space, BaseSpace):
      CuteHalves._turnForms(space, cls)
    kept = ('__new__', *(cls.__virtual_turns__ or {}).values())
    for name, held in list(vars(cls).items()):
      if type(held) is FunctionType and name not in kept:
        type.__setattr__(cls, name, CuteHalves._turned(
            held, cls, CuteHalves._isOwn(name)))
    CuteHalves._createDispatchers(cls)

  @staticmethod
  def _turnForms(space: BaseSpace, cls: type) -> None:
    """Turns every form of each overloaded name a class writes; see
    'turn'."""
    for forms in (
        space.getOverloads(), space.getVariadics(), space.getFlexes()):
      for name, pairs in forms.items():
        kinds = space.getFunctionKinds().get(name, [])
        pairs[:] = [
            (sig, func if space._kindIn(kinds, func) is not None
             else CuteHalves._turned(func, cls)) for sig, func in pairs]
    for name, functions in space.getFallbacks().items():
      kinds = space.getFunctionKinds().get(name, [])
      functions[:] = [
          func if space._kindIn(kinds, func) is not None
          else CuteHalves._turned(func, cls) for func in functions]

  @staticmethod
  def _isOwn(name: str) -> bool:
    """Says whether a name is that of a function every cute object has for
    its own working, as '_getUglySide', which a class may write anew."""
    from . import CuteMixin
    return not name.startswith('__') and type(
        vars(CuteMixin).get(name, None)) is FunctionType

  @staticmethod
  def _turned(func: Any, cls: type, own: bool = False) -> Any:
    """
    Gives a function of a class of Qt turned: called on an object with
    several halves, it runs on the one of the class. What gives back the
    object it is called on gives the object of the program.

    Parameters
    ----------

    func : Any
      The function. Anything else, as an abstract method, is given back as
      it is.

    cls : type
      The class of Qt.

    own : bool
      Whether it is one of '_isOwn': the object of the program is the first
      half, so what the class of that has by the name is run on it.
    """
    if type(func) is not FunctionType:
      return func
    name = func.__name__

    @functools.wraps(func)
    def onFirst(self: Any, *args: Any, **kwargs: Any) -> Any:
      """The function, or for an object with halves that of its first, which
      may be of this very class."""
      halves = self.__half_classes__
      if not halves or issubclass(halves[0], cls):
        return func(self, *args, **kwargs)
      return getattr(halves[0], name)(self, *args, **kwargs)

    if own:
      return onFirst

    @functools.wraps(func)
    def onHalf(self: Any, *args: Any, **kwargs: Any) -> Any:
      """The function, on the half of its class."""
      if not self.__half_classes__:
        return func(self, *args, **kwargs)
      side = self._halfOn(cls)
      out = func(side, *args, **kwargs)
      return self if out is side else out

    return onHalf

  @staticmethod
  def _createDispatchers(cls: type) -> None:
    """Puts the dispatchers of a class together anew, as worktoy does when a
    class is made, of the forms its classes have now."""
    space = vars(cls).get('__namespace__', None)
    if not isinstance(space, BaseSpace):
      return
    for name in space.getOverloadNames():
      if dict.__contains__(space, name):
        continue
      held = vars(cls).get(name, None)
      if not isinstance(held, Dispatcher):
        continue
      dispatcher = space.loadSpaceHook._buildDispatcher(name)
      if dispatcher is not None:
        if type(held) is YieldingDispatcher:
          #  An object has something of its own there (the ledger's P232).
          dispatcher.__class__ = YieldingDispatcher
        type.__setattr__(cls, name, dispatcher)
        dispatcher.__set_name__(cls, name)
    if '__half_classes__' in vars(cls):
      CuteHalves._settleForms(cls)

  @staticmethod
  def _findPlaces(cls: type) -> Dict[type, int]:
    """
    Gives for each class a class of a program with several halves is built on
    the place of its half, as the class statement names them, from 0. A class
    several halves are built on, or that is built on several, has that of the
    first of them; one that has nothing to do with Qt that of the half named
    before it.
    """
    order = cls.__mro__[1:]
    named = sorted(cls.__half_classes__, key=order.index)
    places, passed = dict(), 0
    for one in order:
      own = [place for place, half in enumerate(named) if issubclass(
          half, one) or issubclass(one, half)]
      places[one] = own[0] if own else max(passed - 1, 0)
      passed += 1 if one in named else 0
    return places

  @staticmethod
  def _settleForms(cls: type) -> None:
    """
    Has the class statement of a class with several halves say whose function
    is meant at a name several of them have with forms of their own.

    worktoy gives the class one dispatcher for the name, with the forms of
    all of them, and takes one that fits exactly before one that needs a
    conversion: 'setRect(1, 2, 3, 4)' of a 'class Box(QGraphicsRectItem,
    QRect)' would go to the QRect, though the item is named first. So the
    dispatcher is put together anew, of the forms the class writes itself and
    those of the half named first among those that have the name. Where none
    of these takes the call, the next is asked, by its own dispatcher; see
    '_createAsking'.

    It is still a dispatcher worktoy made, of forms the class did not write,
    so 'CuteMixin._wroteItself' does not take it for one of the program, and
    a class built on this one gets its own. A name with a class method among
    its forms is left as worktoy has it, and so are the static functions of
    any name.
    """
    space = vars(cls).get('__namespace__', None)
    if not isinstance(space, CuteSpace):
      return
    places = CuteHalves._findPlaces(cls)
    placeOf = {
        id(vars(one).get('__namespace__', None)): place
        for one, place in places.items()}
    for name in space.getOverloadNames():
      whole = vars(cls).get(name, None)
      if not isinstance(whole, Dispatcher) or whole.getMethodKind():
        continue
      having = [
          each for each in space._getInheritedSpaces(name)
          if each.hasOverloads(name)]
      least = min((placeOf[id(each)] for each in having), default=0)
      if all(placeOf[id(each)] == least for each in having) or any(
          kind is classmethod for _, kind in space.collectFunctionKinds(
              name)):
        continue
      later, seen = [], set()
      for one in cls.__mro__[1:]:
        if places[one] <= least or one in seen or name not in vars(one):
          continue
        #  Its dispatcher has the forms of all it is built on.
        seen.update(one.__mro__)
        if CuteHalves._formsAt(one, name) is not None:
          later.append(one)
      #  worktoy gathers the forms from the classes 'CuteSpace' names here.
      kept = space.__inherited_spaces__
      space.__inherited_spaces__ = {**kept, name: [
          each for each in having if placeOf[id(each)] == least]}
      try:
        first = space.loadSpaceHook._buildDispatcher(name)
      finally:
        space.__inherited_spaces__ = kept
      if not later or first.getMethodKind():
        continue
      first.__fallback_func__ = CuteHalves._createAsking(
          first, whole, (*later,), name)
      #  A static function is found through the class, whose ever it is.
      first.__class_dispatcher__ = whole.getClassDispatcher()
      first.__whole_forms__ = whole
      type.__setattr__(cls, name, first)
      first.__set_name__(cls, name)

  @staticmethod
  def _formsAt(cls: type, name: str) -> Optional[Dispatcher]:
    """Gives the dispatcher a class has at a name, also where that is the
    name of a signal, or None where it takes no object or there is none."""
    held = vars(cls).get(name, None)
    held = getattr(held, 'getEmitFunction', lambda: held)()
    if not isinstance(held, Dispatcher) or held.getMethodKind():
      return None
    return held

  @staticmethod
  def _createAsking(
      first: Dispatcher,
      whole: Dispatcher,
      later: Tuple[type, ...],
      name: str,
  ) -> Callable:
    """
    Makes the function a dispatcher of '_settleForms' calls where no form of
    the half named first takes a call as it is: what worktoy has it call,
    which converts as C++ does, see 'CuteSpace', and where that takes the
    call not either, the dispatcher of each next class in turn.

    Only a refusal of the very call by the dispatcher asked leads on, or an
    operator that gives NotImplemented. What the function chosen raises goes
    out to the caller, a refusal of another call in it among that.

    Parameters
    ----------

    first : Dispatcher
      The dispatcher of the half named first.

    whole : Dispatcher
      The one with the forms of all, which the refusal names in the end.

    later : Tuple[type, ...]
      The classes asked next, in their order.

    name : str
      The name.
    """
    convert = first._getFallbackFunction()

    @functools.wraps(convert)
    def ask(receiver: Any, *args: Any, **kwargs: Any) -> Any:
      """Converts the call for the first, or asks the next."""
      tries, isPassed = CuteSpace._getTries(), False
      for one in (None, *later):
        held = first if one is None else CuteHalves._formsAt(one, name)
        call = functools.partial(convert, receiver)
        if one is not None:
          call = held.__get__(receiver, type(receiver))
        try:
          given = call(*args, **kwargs)
        except DispatchException as refusal:
          #  A try the door of the first makes with the call converted comes
          #  back here: the door goes on with it.
          isTry = one is None and tries and refusal is tries[-1][-1]
          if isTry or not CuteHalves._isRefusal(
              refusal, held, args, kwargs):
            raise
          #  Nobody sees it; see 'CuteSpace._tryOnce'.
          refusal.__traceback__ = None
          continue
        if given is not NotImplemented:
          return given
        isPassed = True
      if isPassed:
        return NotImplemented
      raise DispatchException(whole, args, kwargs)

    return ask

  @staticmethod
  def _isRefusal(
      refusal: DispatchException,
      held: Dispatcher,
      args: Tuple[Any, ...],
      kwargs: Dict[str, Any],
  ) -> bool:
    """Says whether a refusal is that of a dispatcher for the very call it
    was handed, and none of another call further in."""
    wholeForms = vars(held).get('__whole_forms__', held)
    return (refusal.dispatch is held or refusal.dispatch is wholeForms) and (
        CuteSpace._isSameCall(
            refusal.posArgs, refusal.keyArgs, args, kwargs))
