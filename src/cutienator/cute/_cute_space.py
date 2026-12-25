"""
CuteSpace is the namespace the body of a cute class runs in.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import functools
import importlib
import threading
from typing import TYPE_CHECKING

from worktoy.core.sentinels import ARGS, THIS
from worktoy.dispatch import Dispatcher, TypeSig, abstract
from worktoy.mcls import ABCSpace, BaseSpace
from worktoy.waitaminute.dispatch import DispatchException

from ..occult import Rituals

from . import BytesLike, DoorNumber, CuteFlags, CuteJoin, CuteNum
from . import CuteLoadHook, PlainValue, ReadSpace
from ._program_tr import ProgramTr

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Iterator, List, Optional
  from typing import Sequence
  from typing import Tuple

#  The tries the doors have under way, for each thread apart, the one
#  begun last at the end; see 'CuteSpace._tryOnce'.
_PASSING = threading.local()


class CuteSpace(ReadSpace, ABCSpace):
  """
  The namespace 'MetaCute' prepares for the body of every cute class.
  It is worktoy's 'ABCSpace' with two things added: every overloaded
  name of the class gets a door, the function its dispatcher calls when no
  signature takes a call as it is written; and a form that takes a
  QByteArray, a QByteArrayView or a QCborValue takes Python's bytes as well,
  see 'addOverload'.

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
  There a member is swapped for its number at a position of its own,
  only where the signature takes a number and not the member, so a call
  that gives one member to its own enum and another where a number is
  taken, as 'headerData(0, Horizontal, DisplayRole)', is placed. Where
  that conversion is the very call tried already, it is not tried
  again: a function that refused the call would run twice.

  An operator has a fallback of its own, '@overload.fallback', which tells
  Python to ask the other side. At '+', '-', '*', '/', '%', at '|', '&',
  '^' and at '<', '>', '<=', '>=' a door stands before it, and tries there
  what C++ converts unasked, as in 'QPointF(1, 2) + QPoint(3, 4)'. '==' and
  '!=' convert nothing; see '_createOperatorDoor'.

  What to expect
  --------------

  - A body behaves exactly as in worktoy's 'ABCSpace'. The body reads
    the names its file imported: '@overload' is the 'overload' of the
    file, as in any class of worktoy.
  - A name that holds an overload, in the body or in a class the body
    is built on, has a door, unless the class or a class it is built on
    declares a fallback of its own with '@overload.fallback'. The operators
    named above have one before that fallback.
  - A call the door cannot place either is refused with
    'DispatchException', naming the call as it was written, members and
    all. A try that no signature takes comes back to the door with the
    very objects it was tried with, and is taken as not taken there, so
    a door never loops; see '_tryOnce'.
  - A call of the name made while a try runs, by the function it went
    to or by Qt calling back, passes the door as any other call does,
    on the same object too. A refusal raised inside the function a try
    went to is no refusal of the try, and comes out as it is.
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

  #  The overloaded names that have a form for Python's bytes; see
  #  'addOverload'.
  __bytes_names__: Optional[set] = None

  #  The operators at which a door stands before the fallback the class
  #  declares: those of arithmetic and '|', '&' and '^', for this object on
  #  the left, on the right and changed itself, and those of order. See
  #  '_createOperatorDoor'.
  __converting_operators__ = (
      *('__%s%s__' % (side, name) for side in ('', 'r', 'i')
        for name in ('add', 'sub', 'mul', 'truediv', 'mod', 'or', 'and',
                     'xor')),
      '__lt__', '__gt__', '__le__', '__ge__',
  )

  #  The classes of Qt whose objects C++ makes text of unasked; see
  #  '_textOf'.
  __text_classes__ = ('QByteArray', 'QString', 'QChar', 'QLatin1String',
                      'QStringView', 'QAnyStringView')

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
      if doorKind is staticmethod:
        receiver, given = owner, args
      else:
        receiver, given = args[0], args[1:]
      #  A signature that waits for a late class takes no call, and
      #  converts nothing, until the late class is made: it is made now,
      #  which has the dispatcher compiled again.
      CuteSpace.makeLateClasses(owner, methodName)
      dispatcher = owner.__dict__[methodName]
      #  At the name of a signal of Qt stands its 'Signal', which emits
      #  through the function built there.
      dispatcher = getattr(dispatcher, 'getEmitFunction', lambda: (
          dispatcher))() or dispatcher
      #  The dispatcher gives the function that takes the calls this door
      #  stands for: read through an object for the door that is an
      #  ordinary method, and through the class for the others. At a
      #  name with ordinary methods beside others those are two.
      if doorKind is None:
        bound = dispatcher.__get__(receiver, owner)
      else:
        bound = dispatcher.__get__(None, owner)
      function = getattr(bound, '__func__', bound)
      #  A try of this door that no signature took comes back here with
      #  the very objects it was tried with: it was not taken.
      bounce = CuteSpace._findBounce(
          door, function, receiver, given, kwargs)
      if bounce is not None:
        raise bounce
      written = given
      given = (*(PlainValue.ofNumber(arg) for arg in given),)
      #  A QString is the text it holds. Beside a member the text alone is
      #  tried first: in 'lastIndexOf(QString('b'), Qt.CaseSensitive)' the
      #  number of the member would be taken for the place to begin at (by
      #  hand on 2026-12-25, the ledger's P319).
      texts = [str(arg) if BytesLike._isOf(type(arg), ('QString',)) else arg
               for arg in given]
      swapped = [DoorNumber(arg.value) if isinstance(
          arg, (CuteNum, CuteFlags, CuteJoin)) else arg for arg in texts]
      tries = [swapped]
      if any(one is not arg for one, arg in zip(texts, given)) and any(
          one is not arg for one, arg in zip(swapped, texts)):
        tries.insert(0, texts)
      #  The call is tried once more on the function as it is now, with
      #  each member swapped. With nothing swapped it is still tried:
      #  the function that sent it here may have been read off its
      #  object before a class it waited for was made.
      for tried in tries:
        taken, result = CuteSpace._tryOnce(
            door, dispatcher, function, receiver, (*tried,), kwargs)
        if taken:
          return result
      #  Last, what C++ would convert unasked, each member swapped only
      #  where a number is taken: see 'findImplicit'. Where that is the
      #  very call just tried, it is not tried again: a function that
      #  refuses the call it got, as a refusal of its own name for the
      #  very objects it was given, would run twice.
      converted = CuteSpace.findImplicit(dispatcher, given)
      if converted is not None and not any(CuteSpace._isEqualCall(
          converted, tried) for tried in tries):
        taken, result = CuteSpace._tryOnce(
            door, dispatcher, function, receiver, (*converted,), kwargs)
        if taken:
          return result
      #  What is a list in all but its class, where a list is taken.
      for lists in CuteSpace._findLists(dispatcher, given):
        taken, result = CuteSpace._tryOnce(
            door, dispatcher, function, receiver, (*lists,), kwargs)
        if taken:
          return result
      #  The refusal names the call as it was written, members and all.
      raise DispatchException(dispatcher, written, kwargs)

    return door

  def _createOperatorDoor(self, name: str, fallback: Callable) -> Callable:
    """
    Makes the function the dispatcher of an operator calls when no signature
    takes what stands on the other side: it hands the operator what C++
    makes of that by itself, as a QMarginsF of a QMargins in 'QRectF() +
    QMargins()', see 'findImplicit', or else calls the fallback the class
    declares, by which Python asks the other side.

    A member of an enumerating class is never made its number here, as it is
    for a function: 'point * Qt.AlignmentFlag.AlignLeft' is refused.

    Parameters
    ----------

    name : str
      The operator, as '__add__'.

    fallback : Callable
      The fallback declared, which gives NotImplemented.
    """
    space = self

    @functools.wraps(fallback)
    def operate(receiver: Any, *given: Any) -> Any:
      owner = space.getCuteClass()
      CuteSpace.makeLateClasses(owner, name)
      dispatcher = owner.__dict__[name]
      converted = CuteSpace.findImplicit(dispatcher, given)
      if converted is None or any(
          isinstance(one, DoorNumber) for one in converted):
        return fallback(receiver, *given)
      return dispatcher.__get__(receiver, owner)(*converted)

    return operate

  @staticmethod
  def _getTries() -> List[Tuple[Any, ...]]:
    """
    Gives the tries the doors have under way in this thread, the one
    begun last at the end, making the list at the first asking. Each is
    the door, the function tried, the object, the arguments and the
    keywords it was tried with, and the refusal it raises when it comes
    back; see '_tryOnce'.
    """
    try:
      return _PASSING.tries
    except AttributeError:
      _PASSING.tries = []
      return _PASSING.tries

  @staticmethod
  def _tryOnce(door: Callable, dispatcher: Any, function: Callable,
               receiver: Any, tried: Tuple, kwargs: Dict[str, Any],
               ) -> Tuple[bool, Any]:
    """
    Tries a call once more, from its door, on the function of the
    dispatcher as it is now, and tells whether a signature took it, with
    what it gave.

    A call no signature takes goes to the door again, its fallback, with
    the very objects it was tried with: '_findBounce' knows it there by
    the try this puts on record while it runs, and raises the refusal
    of the try, which this takes as 'not taken'. So does a refusal by
    the dispatcher itself of exactly the call tried, as one with no
    fallback for the way it was read raises. Anything else the try
    raises comes out as it is: a refusal raised inside the function a
    signature took, as by a call of the name inside it or inside a
    function of Python that Qt calls back, is no refusal of the try.

    Parameters
    ----------

    door : Callable
      The door trying the call.

    dispatcher : Any
      The dispatcher of the name.

    function : Callable
      The function the dispatcher gives for the calls of the door.

    receiver : Any
      What the function is handed first: the object, or the class.

    tried : Tuple
      The arguments to try.

    kwargs : Dict[str, Any]
      The keywords of the call.

    Returns
    -------

    Tuple[bool, Any]
      True and what the function gave, or False and None when no
      signature took the call.
    """
    refusal = DispatchException(dispatcher, tried, kwargs)
    tries = CuteSpace._getTries()
    tries.append((door, function, receiver, tried, kwargs, refusal))
    try:
      return True, function(receiver, *tried, **kwargs)
    except DispatchException as dispatchException:
      held = dispatchException.dispatch
      if held is not dispatcher and held is not getattr(
          dispatcher, '__class_dispatcher__', None):
        raise
      if not CuteSpace._isSameCall(
          dispatchException.posArgs, dispatchException.keyArgs,
          tried, kwargs):
        raise
      #  The refusal and the frames it was raised through hold each other,
      #  and those frames hold the function that made the call, with all
      #  its objects: a QPainter would go on painting after 'paintEvent'
      #  returned, until Python's collector ran. Nobody sees this one.
      dispatchException.__traceback__ = None
    finally:
      tries.pop()
    return False, None

  @staticmethod
  def _findBounce(door: Callable, function: Callable, receiver: Any,
                  given: Tuple, kwargs: Dict[str, Any],
                  ) -> Optional[DispatchException]:
    """
    Gives the refusal of the try begun last in this thread when a call
    reaching a door is that try come back, else None: the same door,
    the function the dispatcher gives now the one tried, the same
    object, the very same arguments and keywords. Nothing reaches a
    door between a try and its coming back but what the dispatcher runs
    to fit the arguments, which ends before, so it is the try begun
    last.

    A call of the name made inside the function a try went to is no
    such thing. Given the very same objects, the function tried would
    take it as it took the try, and it would not reach the door; given
    other objects, or reaching it after the dispatcher was compiled
    again, it is not the try, and passes the door as any call does.
    """
    tries = CuteSpace._getTries()
    if not tries:
      return None
    triedDoor, triedFunction, triedReceiver, tried, keywords, refusal = (
        tries[-1])
    if triedDoor is not door or triedFunction is not function:
      return None
    if triedReceiver is not receiver:
      return None
    if not CuteSpace._isSameCall(given, kwargs, tried, keywords):
      return None
    return refusal

  @staticmethod
  def _isSameCall(args: Tuple, kwargs: Dict[str, Any], otherArgs: Tuple,
                  otherKwargs: Dict[str, Any]) -> bool:
    """Tells whether two calls hand over the very same objects, by
    position and by keyword."""
    if len(args) != len(otherArgs) or len(kwargs) != len(otherKwargs):
      return False
    for arg, other in zip(args, otherArgs):
      if arg is not other:
        return False
    for key, value in kwargs.items():
      if key not in otherKwargs or otherKwargs[key] is not value:
        return False
    return True

  @staticmethod
  def _isEqualCall(args: Sequence, otherArgs: Sequence) -> bool:
    """
    Tells whether two lists of arguments are the same call: as many,
    and each the very object of the other, or of the same type and
    equal to it, as the 'DoorNumber' of one member twice. The door
    tries what 'findImplicit' gives only where it is not the call it
    tried already.
    """
    if len(args) != len(otherArgs):
      return False
    for arg, other in zip(args, otherArgs):
      if arg is other:
        continue
      if type(arg) is not type(other) or not arg == other:
        return False
    return True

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
  def findInPart(partName: str, dotted: str) -> Any:
    """
    Gives what the package of a part of Qt holds at a name Qt writes
    with '::', given with dots, as 'QFont.Tag' of QtGui or
    'Qt.FocusPolicy' of QtCore, read one name after the other as Python
    reads it. The package is brought in if it is not yet.

    A namespace of Qt that has the name of its part is the package of
    that part itself, and no name inside it: 'QtConcurrent.Median' of
    QtConcurrent is the 'Median' of the package 'cutienator.QtConcurrent',
    and 'Qt3DCore.QEntity' of Qt3DCore the 'QEntity' of
    'cutienator.Qt3DCore'. So the first name is left out where it is
    the name of the part.

    Parameters
    ----------

    partName : str
      The part of Qt, as 'QtCore'.

    dotted : str
      The name Qt has, with dots for '::'.

    Raises
    ------

    AttributeError
      The package holds nothing at the name.
    """
    found = importlib.import_module('..%s' % partName, __package__)
    words = dotted.split('.')
    if words[0] == partName:
      words = words[1:]
    for word in words:
      found = getattr(found, word)
    return found

  @staticmethod
  def _bringLateClass(lateName: str) -> bool:
    """
    Asks the parts of Qt, in their order, for the class a late name
    names, which makes it, and tells whether one had it. A name with a
    part before a colon, as 'QtCharts:QBarSeries', is asked of that
    part alone; a dotted one, as 'Qt3DCore.QEntity', is read one name
    after the other; see 'findInPart'.
    """
    partName, _, dotted = lateName.rpartition(':')
    for partName in (partName,) if partName else Rituals.getComponents():
      try:
        CuteSpace.findInPart(partName, dotted)
      except AttributeError:
        continue
      return True
    return False

  def _findBytesLike(self, taken: Any) -> Any:
    """
    Gives the type that takes Python's bytes in the place of a type of a
    signature that stands for QByteArray, QByteArrayView or QCborValue: the
    class itself, the placeholder of 'WAIT' until it is made, or 'THIS' in
    the body of one of them. None for any other type.
    """
    name = getattr(taken, '__name__', None)
    if taken is THIS:
      name = self.getClassName()
      if name not in BytesLike.__taken_classes__:
        return None
      module = dict.get(self, '__module__', None) or ''
      if not module.startswith('%s.' % __package__.rpartition('.')[0]):
        return None
      return BytesLike.typeFor(name)
    if name not in BytesLike.__taken_classes__:
      return None
    late = getattr(taken, '__late_name__', None)
    if late is not None:
      return BytesLike.typeFor(name) if (
          late.rpartition(':')[2] == name) else None
    if taken.__dict__.get('__qt_class__', None) != name:
      return None
    return BytesLike.typeFor(name)

  @staticmethod
  def _createBytesForm(
      name: str, func: Callable, places: Dict[int, Any], count: int,
  ) -> Callable:
    """
    Makes the function of a form that takes Python's bytes: it hands the
    function written a cute object in the place of each, and has an
    object just made, or a view given back, hold those, since Qt may go
    on reading where they are.

    Parameters
    ----------

    name : str
      The overloaded name.

    func : Callable
      The function the class body wrote for the form.

    places : Dict[int, Any]
      The type of 'BytesLike' at each place that takes bytes.

    count : int
      How many arguments the form has. A function is handed its object or
      its class before them, or nothing.
    """

    @functools.wraps(func)
    def taking(*args: Any, **kwargs: Any) -> Any:
      """The function written, handed what stands for the bytes."""
      handed = [*args]
      before = len(handed) - count
      made = []
      for place, stands in places.items():
        given = handed[before + place]
        fitting = stands.make(given)
        if fitting is not given:
          handed[before + place] = fitting
          made.append(fitting)
      result = func(*handed, **kwargs)
      holder = handed[0] if name == '__init__' else result
      if made and (name == '__init__' or BytesLike._isOf(
          type(result), ('QByteArrayView',))):
        holder.__kept_bytes__ = (*(holder.__kept_bytes__ or ()), *made)
      return result

    return taking

  @staticmethod
  def _findLists(dispatcher: Any, given: Tuple) -> Iterator[Sequence]:
    """
    Gives the calls to try with the lists of Python that arrays, the keys of
    a dict and their like stand for; see 'PlainValue.ofList'. One is made
    only where a signature takes a list at its position, so that a long
    'range' handed to a function by mistake is refused at once.

    Parameters
    ----------

    dispatcher : Any
      The dispatcher of the name called.

    given : Tuple
      The arguments of the call.
    """
    taking = set()
    for signature in dispatcher._getDeclaredSigs():
      types = tuple(signature)
      if len(types) == len(given):
        taking.update(place for place, wanted in enumerate(types) if (
            wanted in (list, tuple) or hasattr(wanted, '__convert_as__')))
    made = [PlainValue.ofList(arg) if place in taking else arg
            for place, arg in enumerate(given)]
    if all(one is other for one, other in zip(made, given)):
      return
    yield made
    converted = CuteSpace.findImplicit(dispatcher, (*made,))
    if converted is not None and not CuteSpace._isEqualCall(converted, made):
      yield converted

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
    argument then fits is the one taken, one that takes a member as it is
    before one that takes its number (P319). A member of an enum, a value of
    flags or a join of them is swapped for its number, 'DoorNumber', at
    each position whose type takes the number and not the member, and
    kept as it is at the others; bytes, a QByteArray, a QChar and a
    QLatin1String are text where a signature takes text and no signature
    takes the call with them left as they are; see '_fitImplicit'.

    Parameters
    ----------

    dispatcher : Any
      The dispatcher of the name called.

    given : Tuple
      The arguments, as the call wrote them.
    """
    hasText = any(BytesLike.isBytes(arg) or BytesLike._isOf(
        type(arg), CuteSpace.__text_classes__) for arg in given)
    for asText in (False, True) if hasText else (False,):
      numbered = None
      for signature in dispatcher._getDeclaredSigs():
        types = tuple(signature)
        if len(types) != len(given):
          continue
        made, changed = [], False
        for wanted, arg in zip(types, given):
          fitting = CuteSpace._fitImplicit(wanted, arg, asText)
          if fitting is None:
            break
          made.append(fitting[0])
          changed = changed or fitting[1]
        else:
          if not changed:
            continue
          if not any(isinstance(one, DoorNumber) for one in made):
            return made
          numbered = numbered or made
      if numbered is not None:
        return numbered
    return None

  @staticmethod
  def _fitImplicit(
      wanted: Any,
      arg: Any,
      asText: bool = True,
      asCarried: bool = True,
  ) -> Optional[Tuple[Any, bool]]:
    """
    Gives what an argument is where a signature takes a type, and
    whether it was made anew, or None when it does not fit: itself when
    it is of the type or the type takes it as it is, as a number Qt gave
    a name where an enum is taken; else an object of the type made of
    it, when the type names it in '__implicit_from__'; else, for a
    member of an enum, a value of flags or a join of them, its number,
    'DoorNumber', when the type takes that number, as 'int' does.

    What is taken as a QVariant may be any object of Python: one Qt has no
    QVariant of is carried in one as it is, once nothing else fits, unless
    'asCarried' is False, as for the items of a list or a map; see
    '__carry_as__' of QVariant.

    A list, a set or a map of Python fits one of Qt where C++ would make
    each of its items one the container holds; see '__convert_as__' of
    'CuteContainer'.

    So a member is swapped for its number only where the signature
    takes a number and not the member: in 'headerData(0, Horizontal,
    DisplayRole)' the role is swapped and 'Horizontal' is handed in as
    it is, to the parameter of its own enum, which refuses a number
    that came off a member. Bytes, and a QByteArray, are made text where
    text is taken, unless 'asText' is False.
    """
    if isinstance(arg, wanted):
      return arg, False
    if wanted is float and isinstance(arg, int):
      #  A bool and a sized number too, as where no argument is made anew.
      return arg, False
    cast = getattr(wanted, '__cast_as__', None)
    if cast is not None:
      value = cast(arg)
      if value is not NotImplemented:
        return value, False
    sources = wanted.__dict__.get('__implicit_from__', ())
    if CuteSpace._isImplicitSource(arg, sources):
      return wanted(arg), True
    convert = getattr(wanted, '__convert_as__', None)
    if convert is not None:
      value = convert(arg)
      return None if value is NotImplemented else (value, True)
    if wanted is str:
      text = CuteSpace._textOf(arg) if asText else None
      return None if text is None else (text, True)
    if not isinstance(arg, (CuteNum, CuteFlags, CuteJoin)):
      #  A QVariant holds any object, where nothing else fits.
      carry = getattr(wanted, '__carry_as__', None)
      if carry is None or not asCarried:
        return None
      return carry(arg), True
    number = DoorNumber(arg.value)
    if isinstance(number, wanted) or wanted is float:
      return number, True
    if cast is not None:
      value = cast(number)
      if value is not NotImplemented:
        return value, True
    return None

  @staticmethod
  def _isImplicitSource(arg: Any, sources: Tuple[str, ...]) -> bool:
    """
    Tells whether an argument is of one of the sources a class names in
    '__implicit_from__': a class by the name Qt has for it, with '::' or
    with dots where it is written inside another, an enum by its name with
    dots, or a number or text by its Python type. A whole number fits where a
    number with a fraction does, as in C++. Python's bytes fit where a
    QByteArray does. A join fits where a QKeyCombination does, when one of
    what it joins is a key: C++ makes one of 'Qt::CTRL | Qt::Key_Q'.
    """
    if not sources:
      return False
    for cls in type(arg).__mro__:
      if cls.__module__ == 'builtins' and cls.__name__ in sources:
        return True
      name = cls.__dict__.get('__qt_class__', None)
      if name is not None and (
          name in sources or name.replace('::', '.') in sources):
        return True
    if isinstance(arg, (CuteNum, CuteFlags)):
      return type(arg).getQtName() in sources
    if isinstance(arg, CuteJoin):
      return 'QKeyCombination' in sources and any(
          name.startswith('Key_') for name in arg.getNames())
    if BytesLike.isBytes(arg):
      return 'QByteArray' in sources
    return type(arg) is int and 'float' in sources

  @staticmethod
  def _textOf(arg: Any) -> Optional[str]:
    """
    Gives the text of Python's bytes or of a QByteArray, as C++ makes a
    'const char *' or a QString of one: read as UTF-8; that of a QString, a
    QChar or a QLatin1String, which C++ makes a QString of unasked too, and
    that of a QStringView or a QAnyStringView, which are a 'str' wherever Qt
    takes one (by hand on 2026-12-25, the ledger's P311). None for anything
    else, and for bytes that are no UTF-8, which are then refused.
    """
    if BytesLike._isOf(type(arg), ('QString',)):
      return str(arg)
    if BytesLike._isOf(type(arg), ('QChar',)):
      return chr(arg.unicode())
    if BytesLike._isOf(type(arg), CuteSpace.__text_classes__[3:]):
      return arg.toString()
    if BytesLike._isOf(type(arg), ('QByteArray',)):
      arg = bytes(arg)
    elif not BytesLike.isBytes(arg):
      return None
    try:
      return bytes(arg).decode('utf-8')
    except UnicodeDecodeError:
      return None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _definesPlainly(cls: type, name: str) -> bool:
    """
    Says whether a class holds at a name what hides the overloads behind it,
    as worktoy asks where it gathers those a class inherits. A 'ProgramTr'
    hides none: it stands where worktoy put a dispatcher, and a class of a
    program may add a form to the 'tr' of Qt. Written by hand on 2026-12-22.
    """
    if isinstance(vars(cls).get(name), ProgramTr):
      return False
    return ABCSpace._definesPlainly(cls, name)

  def getOverloadNames(self) -> List[str]:
    """
    Gives the overloaded names worktoy puts a dispatcher of its own on the
    class for: not those the class inherits whole, where Python finds the
    dispatcher of the class it is built on, as it finds any function.

    worktoy puts one on every class for every such name of all it is built
    on. A class of a program on QWidget has over 300 and writes forms of
    none, and each class statement took 42 ms; a name is inherited whole
    where the class writes no form of it and the nearest class that has the
    name is built on all the others with forms that this one is built on.
    With two halves, 'class Worker(QObject, QRunnable)', the names of the
    first are not. Written by hand on 2026-12-23 (the ledger's P229).
    """
    order = self._getLookupOrder()
    whole = dict()  # type: Dict[type, bool]
    out = []
    for name in ABCSpace.getOverloadNames(self):
      nearest = None
      if not self.hasOverloads(name):
        nearest = next((one for one in order if name in vars(one)), None)
      if nearest is not None and nearest not in whole:
        #  A class with no namespace of worktoy's has no forms.
        ahead, own = (
            [one for one in given if self._getOwnSpace(one) is not None]
            for given in (order[order.index(nearest):], nearest.__mro__))
        whole[nearest] = ahead == own
      if nearest is None or not whole[nearest]:
        out.append(name)
    return out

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

  def addOverload(self, name: str, sig: Any, func: Callable) -> None:
    """
    Takes one form of an overloaded name, as worktoy does, and puts
    beside a form that names QByteArray, QByteArrayView or QCborValue a
    second one, in which Python's bytes stand there as well; see
    'BytesLike'. '==' and '!=' make no QCborValue of bytes, as they make
    none of a number. worktoy
    takes a form whose types a call has before it converts anything, so
    the second form takes bytes before one for text does, to which
    worktoy would convert them. It stands after every form the class body
    wrote, so one for 'bytes' itself or for any 'object', as
    'uploadStaticBuffer' has for memory of every sort, goes on taking them.

    An abstract method gets none: a class of a program writes it.

    Parameters
    ----------

    name : str
      The overloaded name.

    sig : TypeSig
      The types of the form.

    func : Callable
      The function the class body wrote for it.
    """
    ABCSpace.addOverload(self, name, sig, func)
    types = sig.getRawTypes()
    places = {}  # type: Dict[int, Any]
    for place, each in enumerate(types):
      stands = self._findBytesLike(each)
      if stands is None or name in ('__eq__', '__ne__') and (
          stands is BytesLike.typeFor('QCborValue')):
        continue
      places[place] = stands
    if places and not isinstance(func, abstract):
      self._addBytesForm(name, types, func, places)
    if name in (self.__bytes_names__ or ()):
      #  worktoy looks at the forms in the order of this list.
      self.getOverloads()[name].sort(
          key=lambda pair: BytesLike.isForm(pair[0]))

  def _addBytesForm(
      self,
      name: str,
      types: Tuple[Any, ...],
      func: Callable,
      places: Dict[int, Any],
  ) -> None:
    """Puts the form for Python's bytes beside one the class body wrote;
    see 'addOverload'. 'places' has the type of 'BytesLike' for each place
    of the types that takes them."""
    taking = self._createBytesForm(name, func, places, len(types))
    kinds = self._gatherFunctionKinds((self,), name)
    self.addFunctionKind(name, self._kindIn(kinds, func), taking)
    BaseSpace.addOverload(self, name, TypeSig(*(
        places.get(place, each) for place, each in enumerate(types))),
        taking)
    self.__bytes_names__ = {*(self.__bytes_names__ or ()), name}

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
      The declared fallback, for some operators behind a door of its own,
      see '_createOperatorDoor'; or the door, or None for a name with
      nothing on record.
    """
    fallback = ABCSpace.collectFallback(self, name)
    if fallback is not None:
      if name in self.__converting_operators__:
        return self._createOperatorDoor(name, fallback)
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
