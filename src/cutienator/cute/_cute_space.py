"""
CuteSpace is the namespace the body of a cute class runs in.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
import threading
from typing import TYPE_CHECKING

from worktoy.mcls import ABCSpace
from worktoy.waitaminute.dispatch import DispatchException

from ..occult import Rituals

from . import DoorNumber, CuteFlags, CuteJoin, CuteNum
from . import CuteLoadHook

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

#  The doors a call is passing through right now, for each thread apart;
#  see 'CuteSpace._createDoor'.
_PASSING = threading.local()


class CuteSpace(ABCSpace):
  """
  The namespace 'MetaCute' prepares for the body of every cute class.
  It is worktoy's 'ABCSpace' with one thing added: every overloaded name
  of the class gets a door, the function its dispatcher calls when no
  signature takes a call as it is written.

  You never make one and seldom meet one. 'MetaCute.__prepare__' makes
  it, the class body runs in it, and it stays with the class:

    space = QObject.getNamespace()     # the 'CuteSpace' of 'QObject'
    space.getCuteClass()                # QObject

  Terms
  -----

  - The body is the indented code under a class statement. Python runs
    it with a namespace taking every name it binds and answering every
    name it reads.
  - A late class, a placeholder and a waiting class are as 'MetaCute'
    explains them.
  - A dispatcher is the one object worktoy puts at an overloaded name,
    which picks the function for each call.

  The door
  --------

  A is A: a member of an enum of Qt is never a number. Qt still takes
  the number in many places, as 'data(index, int role)', and C++ lets
  a member be given there. So every overloaded name of a cute class
  gets a door: when no signature takes a call as it is written, each
  member of an enum, value of flags or join of them, 'CuteJoin', in it
  is swapped for its number, and the call is tried once more: the one
  place a number is made of them, on the way to C++. A call that is
  taken as written never comes near the door. See 'collectFallback' and
  'DoorNumber'.

  The door does two things more.

  - A signature naming a placeholder takes no call until its late
    class is made, and C++ may make an object of the late class of
    what the call hands over, as a 'QCursor' of a cursor shape given to
    'setCursor'. So the door first makes each late class the signatures
    of the name still wait for, as worktoy's 'getWaitingAt' names them,
    from the first part of Qt that has a class of the name; see
    'makeLateClasses'.
  - When a late class is made, each dispatcher whose signatures named
    it is compiled again at its next call, and a function read off an
    object before that still goes by the old one. Python reads the
    function before it works out what the call hands over, so in
    'mime.setData(name, mime.data(name))' the function is read first,
    'mime.data' then brings in QByteArray, and the call arrives at a
    function that still waits for it. So when the door is reached, the
    call is tried once more on the function as it is now, whether or
    not a member was swapped.

  Last, a call no signature takes as it is, with members swapped or
  not, is tried as C++ would convert it unasked; see 'findImplicit'.

  What to expect
  --------------

  - A body behaves exactly as in worktoy's 'ABCSpace'. The body reads
    the names its file imported: '@overload' is the 'overload' of the
    file, as in any class of worktoy.
  - A name that holds an overload, in the body or in a class the body
    is built on, has a door, unless the class or a class it is built on
    declares a fallback of its own with '@overload.fallback'.
  - A call the door cannot place either is refused with
    'DispatchException', naming the call as it was written, members and
    all. A try that comes back to the same door for the same object is
    refused too, so a door never loops.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  Tells the namespace which class its body became, which the doors
  #  need. It takes no part while the body runs; see 'CuteLoadHook'.
  cuteLoadHook = CuteLoadHook()

  #  Fallback Variables

  #  Private Variables
  #  The class the body became, once it is made; see 'setCuteClass'.
  __cute_class__: Optional[type] = None
  #  For each overloaded name asked about so far, the namespaces of the
  #  classes this one inherits overloads of that name from; see
  #  '_getInheritedSpaces'.
  __inherited_spaces__: Optional[Dict[str, List[Any]]] = None
  #  The doors of each overloaded name asked about so far, each with the
  #  kind of method it is; see '_getDoors'.
  __name_doors__: Optional[Dict[str, List[Tuple[Callable, Any]]]] = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getCuteClass(self) -> type:
    """
    Gives the class the body of this namespace became.

    Raises
    ------

    RuntimeError
      The class is not made yet.
    """
    if self.__cute_class__ is None:
      infoSpec = """The class '%s' is not made yet, so its namespace has
      no class to give."""
      info = infoSpec % (self.getClassName(),)
      raise RuntimeError(' '.join(info.split()))
    return self.__cute_class__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setCuteClass(self, cuteClass: type) -> None:
    """
    Tells the namespace which class its body became. 'CuteLoadHook'
    calls this once, as the class is made. You never call it.

    The doors of the class need it: a door finds the dispatcher it
    belongs to on this class.

    Raises
    ------

    RuntimeError
      The namespace was told its class already.
    """
    if self.__cute_class__ is not None:
      infoSpec = """The namespace of '%s' was told its class already."""
      raise RuntimeError(infoSpec % (self.getClassName(),))
    self.__cute_class__ = cuteClass

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findDoorKinds(self, methodName: str) -> Tuple[Any, ...]:
    """
    Says which doors a name gets, each by the kind of method it is.
    worktoy builds the dispatchers of a name by the kind of each
    function, so a door has to have one.

    - A name of ordinary methods alone: one door, an ordinary method.
      It is handed the object first.
    - A name with a classmethod: one door, a classmethod. worktoy lets
      such a fallback stand alone, and hands it the class either way.
    - A name of staticmethods alone: one door, a staticmethod. One
      dispatcher serves such a name both ways.
    - A name of ordinary methods beside staticmethods, as
      'file.exists()' beside 'QFile.exists(fileName)': two doors.
      worktoy gives such a name one dispatcher for calls on an object
      and one for calls on the class, and lets it hold one fallback
      for each. The ordinary one stands in the first and is handed the
      object, the static one in the second.

    Returns
    -------

    Tuple[Any, ...]
      For each door 'classmethod', 'staticmethod', or None for an
      ordinary method.
    """
    kinds = [k for _, k in ABCSpace.collectFunctionKinds(self, methodName)]
    if all(kind is None for kind in kinds):
      return (None,)
    if any(kind is classmethod for kind in kinds):
      return (classmethod,)
    if any(kind is None for kind in kinds):
      return (None, staticmethod)
    return (staticmethod,)

  def _getDoors(self, methodName: str) -> List[Tuple[Callable, Any]]:
    """
    Gives the doors of one overloaded name of the class, making them at
    the first asking, each with its kind of method. A door is the
    function a dispatcher of the name calls when no signature takes a
    call as written. 'collectFallback' and 'collectFallbacks' hand them
    to worktoy, and 'collectFunctionKinds' tells worktoy their kinds.
    """
    if self.__name_doors__ is None:
      self.__name_doors__ = dict()
    try:
      return self.__name_doors__[methodName]
    except KeyError:
      doors = [
          (self._createDoor(methodName, doorKind), doorKind)
          for doorKind in self._findDoorKinds(methodName)
      ]
      self.__name_doors__[methodName] = doors
      return doors

  def _createDoor(self, methodName: str, doorKind: Any) -> Callable:
    """
    Makes the door of one overloaded name of the class.

    Parameters
    ----------

    methodName : str
      The overloaded name, as 'data'.

    doorKind : Any
      The kind of method the door is: 'classmethod', 'staticmethod', or
      None for an ordinary method.

    Returns
    -------

    Callable
      The door. It takes the call as worktoy hands it to a function of
      its kind: the object first for an ordinary method, the class
      first for a classmethod, and nothing before the arguments for a
      staticmethod.
    """
    space = self

    def door(*args: Any, **kwargs: Any) -> Any:
      owner = space.getCuteClass()
      #  A signature that waits for a late class takes no call, and
      #  converts nothing, until the late class is made: it is made now,
      #  which has the dispatcher compiled again.
      CuteSpace.makeLateClasses(owner, methodName)
      dispatcher = owner.__dict__[methodName]
      #  At the name of a signal of Qt stands its 'Signal', which emits
      #  through the function built there.
      dispatcher = getattr(dispatcher, 'getEmitFunction', lambda: (
          dispatcher))() or dispatcher
      if doorKind is staticmethod:
        receiver, given = owner, args
      else:
        receiver, given = args[0], args[1:]
      #  The dispatcher gives the function that takes the calls this door
      #  stands for: read through an object for the door that is an
      #  ordinary method, and through the class for the others. At a
      #  name with ordinary methods beside others those are two.
      if doorKind is None:
        bound = dispatcher.__get__(receiver, owner)
      else:
        bound = dispatcher.__get__(None, owner)
      function = getattr(bound, '__func__', bound)
      swapped, wasSwapped = [], False
      for arg in given:
        if isinstance(arg, (CuteNum, CuteFlags, CuteJoin)):
          arg, wasSwapped = DoorNumber(arg.value), True
        swapped.append(arg)
      #  The call is tried once more on the function as it is now, with
      #  each member swapped. With nothing swapped it is still tried:
      #  the function that sent it here may have been read off its
      #  object before a class it waited for was made. A try that ends
      #  at this very door again, for the same object, is refused.
      try:
        passing = _PASSING.doors
      except AttributeError:
        passing = _PASSING.doors = set()
      mark = (door, id(receiver))
      if mark in passing:
        raise DispatchException(dispatcher, given, kwargs)
      passing.add(mark)
      try:
        try:
          return function(receiver, *swapped, **kwargs)
        except DispatchException as dispatchException:
          if dispatchException.dispatch is not dispatcher:
            if dispatchException.dispatch is not getattr(
                dispatcher, '__class_dispatcher__', None):
              raise
        #  Last, what C++ would convert unasked: see 'findImplicit'.
        converted = CuteSpace.findImplicit(dispatcher, given)
        if converted is not None:
          return function(receiver, *converted, **kwargs)
      finally:
        passing.discard(mark)
      #  The refusal names the call as it was written, members and all.
      raise DispatchException(dispatcher, given, kwargs)

    return door

  @staticmethod
  def makeLateClasses(owner: type, methodName: str) -> bool:
    """
    Makes the late classes that the signatures of a name of a class
    still wait for, its own and those it inherits, and tells whether
    it made one.

    A late class is made when something first asks for it. A call may
    come before that: a cursor shape given to 'setCursor', whose only
    signature waits for 'QCursor', which C++ would make of the shape.
    The signature takes the call, as it is or converted, only once
    'QCursor' is made; the door makes it then. worktoy names what the
    signatures of the name wait for, 'getWaitingAt', and puts each class
    made in the place of its placeholder, on the class waiting and on
    every class built on it.

    Parameters
    ----------

    owner : type
      The class the name is called on.

    methodName : str
      The name called, as 'setCursor'.
    """
    made = False
    for lateName in owner.getWaitingAt(methodName):
      made = CuteSpace._bringLateClass(lateName) or made
    return made

  @staticmethod
  def _bringLateClass(lateName: str) -> bool:
    """
    Asks the parts of Qt, in their order, for the class a late name
    names, which makes it, and tells whether one had it. A name with a
    part before a colon, as 'QtCharts:QBarSeries', is asked of that
    part alone; a dotted one, as 'Qt3DCore.QEntity', is read one name
    after the other, as Python reads it.
    """
    partName, _, dotted = lateName.rpartition(':')
    for partName in (partName,) if partName else Rituals.getComponents():
      found = importlib.import_module('..%s' % partName, __package__)
      try:
        for word in dotted.split('.'):
          found = getattr(found, word)
      except AttributeError:
        continue
      return True
    return False

  @staticmethod
  def findImplicit(dispatcher: Any, given: Tuple) -> Optional[List]:
    """
    Gives the arguments of a call no signature takes as C++ would make
    them fit one, or None. Where a signature takes a class and is given
    something else, C++ makes an object of the class by a constructor
    Qt does not declare 'explicit', as a QBrush of a QColor: each such
    class names what it is made of so in '__implicit_from__', and the
    argument is made one by calling the class with it. C++ makes one
    such object for an argument at most, and so does this. The first
    signature, in the order the dispatcher has them, that every
    argument then fits is the one taken.

    Parameters
    ----------

    dispatcher : Any
      The dispatcher of the name called.

    given : Tuple
      The arguments, as the call wrote them.
    """
    for signature in dispatcher._getDeclaredSigs():
      types = tuple(signature)
      if len(types) != len(given):
        continue
      made, changed = [], False
      for wanted, arg in zip(types, given):
        fitting = CuteSpace._fitImplicit(wanted, arg)
        if fitting is None:
          break
        made.append(fitting[0])
        changed = changed or fitting[1]
      else:
        if changed:
          return made
    return None

  @staticmethod
  def _fitImplicit(wanted: Any, arg: Any) -> Optional[Tuple[Any, bool]]:
    """
    Gives what an argument is where a signature takes a type, and
    whether it was made anew, or None when it does not fit: itself when
    it is of the type or the type takes it as it is, as a number Qt gave
    a name where an enum is taken; else an object of the type made of
    it, when the type names it in '__implicit_from__'.
    """
    if isinstance(arg, wanted):
      return arg, False
    if wanted is float and type(arg) is int:
      return arg, False
    cast = getattr(wanted, '__cast_as__', None)
    if cast is not None:
      value = cast(arg)
      if value is not NotImplemented:
        return value, False
    sources = wanted.__dict__.get('__implicit_from__', ())
    if CuteSpace._isImplicitSource(arg, sources):
      return wanted(arg), True
    return None

  @staticmethod
  def _isImplicitSource(arg: Any, sources: Tuple[str, ...]) -> bool:
    """
    Tells whether an argument is of one of the sources a class names in
    '__implicit_from__': a class by the name Qt has for it, an enum by
    its name with dots, or a number or text by its Python type. A
    whole number fits where a number with a fraction does, as in C++.
    """
    if not sources:
      return False
    for cls in type(arg).__mro__:
      if cls.__module__ == 'builtins' and cls.__name__ in sources:
        return True
      if cls.__dict__.get('__qt_class__', None) in sources:
        return True
    if isinstance(arg, (CuteNum, CuteFlags)):
      return type(arg).__qualname__ in sources
    return type(arg) is int and 'float' in sources

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getInheritedSpaces(self, name: str) -> List[Any]:
    """
    Gives the namespaces of the classes this one inherits overloads of
    a name from, as worktoy works them out, and keeps the answer.

    worktoy asks this each time it gathers something for the dispatcher
    of a name: its signatures of three kinds, its fallback, its
    finalizer and its kind of method, and the door asks three times
    more. Each asking walks every class this one is built on. A cute
    class has hundreds of overloaded names and is built on several
    classes, so the walk is done once for each name and the answer is
    kept. It cannot change while the namespace lives: it follows from
    the classes the body is built on, and from the kind of method the
    body gave the name, and both are fixed when the body has ended,
    which is before worktoy first asks.

    Parameters
    ----------

    name : str
      The overloaded name.

    Returns
    -------

    List[Any]
      The namespaces, in the order worktoy gives them. It is the list
      that is kept, so it is not to be changed.
    """
    if self.__inherited_spaces__ is None:
      self.__inherited_spaces__ = dict()
    try:
      return self.__inherited_spaces__[name]
    except KeyError:
      spaces = ABCSpace._getInheritedSpaces(self, name)
      self.__inherited_spaces__[name] = spaces
      return spaces

  def collectFallback(self, name: str) -> Optional[Callable]:
    """
    Gives the function the dispatcher of a name calls when no signature
    takes a call: the fallback the class or a class it is built on
    declares with '@overload.fallback', or else the door.

    worktoy asks this as it builds the dispatcher of a name. A name
    whose every signature still waits for a late class gets the door
    as well, as any other. A name with nothing on record gets none.

    Parameters
    ----------

    name : str
      The overloaded name.

    Returns
    -------

    Optional[Callable]
      The declared fallback, or the door, or None for a name with
      nothing on record.
    """
    fallback = ABCSpace.collectFallback(self, name)
    if fallback is not None:
      return fallback
    registries = (
      self.collectOverloads(name),
      self.collectFlexes(name),
      self.collectVariadics(name),
    )
    if not any(registries):
      return None
    return self._getDoors(name)[0][0]

  def collectFallbacks(self, name: str) -> list:
    """
    Gives every function the dispatchers of a name call when no
    signature takes a call: what 'collectFallback' gives, any fallback
    the class or a class it is built on declares for the other way of
    calling, and each door of the name that no declared one stands in
    the place of.

    worktoy asks this as it builds the dispatchers of a name. A name
    with ordinary methods beside staticmethods has two doors, and
    worktoy lets it hold one fallback for calls on an object and one
    for calls on the class. A fallback declared with
    '@overload.fallback' keeps its side, and a door fills the other.

    Parameters
    ----------

    name : str
      The overloaded name.

    Returns
    -------

    list
      The functions, as worktoy gathers them, with the doors added. It
      is empty for a name with nothing on record.
    """
    gathered = ABCSpace.collectFallbacks(self, name)
    if not gathered:
      return gathered
    doors = self._getDoors(name)
    kinds = self.collectFunctionKinds(name)
    for door, doorKind in doors:
      if any(held is door for held in gathered):
        continue
      heldKinds = [self._kindIn(kinds, held) for held in gathered]
      if any(self._mayMeet(heldKind, doorKind) for heldKind in heldKinds):
        #  A call that reaches this door reaches a fallback gathered
        #  already, which keeps its place.
        continue
      gathered.append(door)
    return gathered

  def collectFunctionKinds(self, name: str) -> list:
    """
    Gives each function of a name with its kind of method, as worktoy
    gathers them, and each door of the name with its own.

    worktoy asks this as it builds the dispatchers of a name, and takes
    a function it finds no kind for to be an ordinary method. A door is
    handed over by 'collectFallback' or 'collectFallbacks' and declared
    nowhere, so its kind is told here.

    Parameters
    ----------

    name : str
      The overloaded name.

    Returns
    -------

    list
      A 'List[Tuple[Callable, Any]]': each function with 'classmethod',
      'staticmethod', or None for an ordinary method.
    """
    kinds = ABCSpace.collectFunctionKinds(self, name)
    doors = (self.__name_doors__ or dict()).get(name, ())
    return [*kinds, *doors]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
