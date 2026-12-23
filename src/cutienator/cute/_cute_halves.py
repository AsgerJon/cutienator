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

from ..occult import HalfAddress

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
    their class.
  - Two classes built on QObject are refused with 'TypeError', as in C++, and
    so are two built on one class of Qt, of which the object would have two.
  - Qt removes each half by itself, as it does with an object of its class:
    the parent of a 'Worker' removes the QObject, a QThreadPool the
    QRunnable.

  Written by hand on 2026-12-23 (the ledger's P222).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The classes of Qt whose functions are turned, and those of a program
  #  whose dispatchers were put together anew since; see 'turn'.
  __turned_classes__ = weakref.WeakSet()  # type: Any
  #  What a class says of the C++ objects of its class of Qt, which a class
  #  of a program with several has from the one of its first half.
  __told_by_class__ = (
      '__delete_ritual__', '__watched_by_qt__', '__removed_with__',
      '__takes_other_parent__', '__looks_first__', '__ugly_class__',
      '__virtual_turns__',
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
  def _findTurning(
      halves: Tuple[type, ...],
      order: Sequence[type],
      beside: Tuple[str, ...],
  ) -> List[type]:
    """Gives the classes whose functions run on a half after the first: the
    classes of Qt it is built on, and what cutienator has between them, as
    QList under a QPolygonF."""
    others = {each for one in halves[1:] for each in one.__mro__}
    package = '%s.' % __name__.partition('.')[0]
    return [
        one for one in order if one in others
        and one.__name__ not in beside
        and one.__module__.startswith(package)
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
      Two of them are built on QObject, or both on another class of Qt. Or a
      class that needs no C++ object stands before the one that has it.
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
        shared = [each.__name__ for each in named if issubclass(
            one, each) and issubclass(other, each)]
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
    but the first are turned; see '_findTurning'. 'MetaCute.__new__' calls this for each
    class statement.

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
    if not halves:
      return
    HalfAddress.__in_use__ = True
    turning = CuteHalves._findTurning(halves, order, beside)
    known = CuteHalves.__turned_classes__
    for one in reversed(turning):
      if one not in known:
        CuteHalves.turn(one)
        known.add(one)
    #  A class of the program made before has the functions as they were.
    for one in reversed(order):
      if one in known or CuteHalves._isQtClass(one) or not any(
          issubclass(one, each) for each in turning):
        continue
      CuteHalves._createDispatchers(one)
      known.add(one)

  @staticmethod
  def settleClass(cls: type, beside: Tuple[str, ...]) -> None:
    """
    Tells a class of a program just made of its halves; see
    'CuteMixin.__half_classes__'. What is asked of the class about its C++
    objects is answered for the first; see '__told_by_class__'.
    """
    if '__qt_class__' in vars(cls):
      return
    halves = CuteHalves.findHalves(cls.__name__, cls.__mro__[1:], beside)
    if not halves:
      return
    first = halves[0]
    type.__setattr__(cls, '__half_classes__', halves)
    type.__setattr__(cls, '__half_names__', dict())
    type.__setattr__(cls, '__main_order__', (*(
        one for one in cls.__mro__ if not CuteHalves._isQtClass(one)
        or issubclass(first, one)),))
    for name in CuteHalves.__told_by_class__:
      told = getattr(first, name)
      if name not in vars(cls) and getattr(cls, name) is not told:
        type.__setattr__(cls, name, told)

  @staticmethod
  def turn(cls: type) -> None:
    """
    Turns the functions of a class of Qt: called on an object with several
    halves, each runs on the one of the class; see '_turned'. Every form of
    an overloaded name is turned where the class keeps it, so that a class
    made from here on has it so, and the dispatchers of the class are put
    together anew. An abstract method is left as it is: a class of the
    program writes it. So are static functions and class methods, which take
    no object.
    """
    space = vars(cls).get('__namespace__', None)
    if isinstance(space, BaseSpace):
      CuteHalves._turnForms(space, cls)
    for name, held in list(vars(cls).items()):
      if type(held) is FunctionType and name != '__new__':
        type.__setattr__(
            cls, name, CuteHalves._turned(held, cls, CuteHalves._isOwn(name)))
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
      """The function, or for an object with halves that of its first."""
      if not self.__half_classes__:
        return func(self, *args, **kwargs)
      return getattr(self.__half_classes__[0], name)(self, *args, **kwargs)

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
      if not isinstance(vars(cls).get(name, None), Dispatcher):
        continue
      dispatcher = space.loadSpaceHook._buildDispatcher(name)
      if dispatcher is not None:
        type.__setattr__(cls, name, dispatcher)
        dispatcher.__set_name__(cls, name)
