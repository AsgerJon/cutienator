"""Slot marks a method of a class of a program as a slot of Qt."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import inspect
import sys
from typing import TYPE_CHECKING, Any, ForwardRef, Union

from worktoy.core.sentinels import THIS
from worktoy.waitaminute import TypeException

from ._bytes_like import BytesLike

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, List, Optional, Tuple

  Form = Tuple[type, ...]


class Slot:
  """
  Marks a method of a class of a program as a slot of Qt: Qt can then
  call it by its name, as a slot moc wrote.

    class Receiver(QObject):

      @Slot
      def onChanged(self, text: str) -> None:
        ...

  'Signal.connect' takes any function of Python, marked or not. A slot
  is what Qt itself finds by name or number in the method list of the
  object: 'QObject.connect' with the text of a slot,
  'QTimer.singleShot(0, obj, "1onChanged()")', 'QMetaObject.invokeMethod',
  QML, and an object put on D-Bus by 'QDBusConnection.registerObject'.

  The types
  ---------

  The types of the slot are those of the hints of its parameters, or
  those written, as PySide6 has them:

      @Slot(str)
      def onChanged(self, text) -> None: ...

  where hints given must agree. Over '@overload' records, each form the
  records name is a slot of its own, as an overloaded slot of C++ is;
  the records name the types. A slot takes what a signal of a program
  hands over: bool, int, float, str, bytes, a list, a dict, an enum or
  flags of Qt, a QObject and a value class of Qt; see 'Signal' and
  'CuteValue'.

  What to expect
  --------------

  - 'MetaCute' puts the slots of a class in its extra method list as it
    makes the class, after its signals, as moc orders them; a parameter
    with no type, or of a type no slot takes, raises TypeError there.
  - Qt calling the slot calls the method of the object by its name: a
    class built on it that writes the method again, marked or not, has
    its own called.
  - What the method gives back goes to whoever asked for it, as
    another program calling the slot over D-Bus, by the type of its
    return hint: 'def volume(self) -> int'. With no return hint, or
    '-> None', the slot gives nothing. A value not of that type raises
    TypeError, and the caller gets an error, as D-Bus gives one; a
    signal calling the slot throws the value away, as in Qt.
  - The method is given back as it is: '@Slot' only marks it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  #  The types written, as '@Slot(str)'.
  __written_types__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __new__(cls, *args: Any) -> Any:
    """
    '@Slot' over a method marks it and gives it back; 'Slot(str)' gives
    the decorator marking a method with those types.

    Raises
    ------

    TypeException
      What is written is neither one method nor types.
    """
    if len(args) == 1 and not isinstance(args[0], type):
      return cls.markSlot(args[0], None)
    for given in args:
      if not isinstance(given, type):
        raise TypeException('type', given, type)
    self = object.__new__(cls)
    self.__written_types__ = (*args,)
    return self

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __call__(self, method: Any) -> Any:
    """Marks the method with the types written; see 'markSlot'."""
    return self.markSlot(method, self.__written_types__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def markSlot(method: Any, types: Optional[Form]) -> Any:
    """
    Marks a method, or each function of the '@overload' records over it,
    as a slot, with the types written, None for those of its hints, and
    gives it back.

    Raises
    ------

    TypeError
      What is given is no method of an object, or types are written
      over '@overload' records, which name their own.
    """
    found = getattr(method, '_getSigFuncDict', None)
    if found is not None:
      if types is not None:
        infoSpec = """'@Slot(...)' over '@overload' records: the records
        name the types of each form; write '@Slot' bare."""
        raise TypeError(' '.join(infoSpec.split()))
      if method.getMethodKind() is not None:
        Slot._refuseKind(method)
      for function in found().values():
        function.__cute_slot__ = True
      return method
    if not inspect.isfunction(method):
      Slot._refuseKind(method)
    method.__cute_slot__ = True
    method.__cute_slot_types__ = types
    return method

  @staticmethod
  def _refuseKind(method: Any) -> None:
    """Raises TypeError for what is no method of an object."""
    infoSpec = """'@Slot' marks a method of an object, as 'def
    onChanged(self, text: str)'; not %r."""
    raise TypeError(' '.join((infoSpec % (method,)).split()))

  @staticmethod
  def readSignature(function: Callable) -> inspect.Signature:
    """
    Gives the signature of a function, its hints as they can be read
    now. From Python 3.14 on, a module without 'from __future__ import
    annotations' has its hints read when they are asked for, and
    'inspect.signature' reads them all, raising NameError for a name not
    made yet, as the class of a method while its class statement runs.
    Such a hint is given as a 'ForwardRef' instead, which '_evalHint'
    reads, as it reads a hint written as text.

    Raises
    ------

    TypeError, ValueError
      Python has no signature of the function, as 'inspect.signature'.
    """
    if sys.version_info >= (3, 14):
      import annotationlib
      return inspect.signature(
          function, annotation_format=annotationlib.Format.FORWARDREF)
    return inspect.signature(function)

  @staticmethod
  def hintText(hint: Any) -> Optional[str]:
    """Gives the text of a hint not read yet, written as text or
    given as a 'ForwardRef' of a name not made yet, see
    'readSignature'; None for a hint read already."""
    if isinstance(hint, str):
      return hint
    if isinstance(hint, ForwardRef):
      return hint.__forward_arg__
    return None

  @staticmethod
  def _evalHint(hint: Any, space: dict, where: str) -> Any:
    """
    Gives what a hint names, a hint not read yet read in 'space'; see
    'hintText'. One written in quotes in a file with 'from __future__ import
    annotations' is text of a text, and is read twice (by hand on 2026-12-23,
    the ledger's P254).

    Raises
    ------

    TypeError
      The hint cannot be read.
    """
    for _ in range(2):
      text = Slot.hintText(hint)
      if text is None:
        break
      try:
        hint = eval(text, space)
      except Exception as exception:
        infoSpec = """The hint '%s' of %s cannot be read: %s"""
        info = infoSpec % (text, where, exception)
        raise TypeError(' '.join(info.split())) from exception
    return hint

  @staticmethod
  def _findReturn(function: Callable, owner: type) -> Optional[Any]:
    """
    Gives the type a slot gives back, by its return hint: None for no
    hint and for '-> None'.

    Raises
    ------

    TypeError
      The hint cannot be read.
    """
    space = dict(getattr(function, '__globals__', {}))
    space.setdefault(owner.__name__, owner)
    hint = Slot.readSignature(function).return_annotation
    if hint is inspect.Signature.empty:
      return None
    where = "what the slot '%s' gives back" % (function.__qualname__,)
    hint = Slot._evalHint(hint, space, where)
    return None if hint is None or hint is type(None) else hint

  @staticmethod
  def _readHints(function: Callable, owner: type,
                 isNeeded: bool = True) -> List[Optional[type]]:
    """
    Gives the type each parameter of a method after 'self' is hinted
    as, None for one not hinted, each read in the module of the method.
    Where '@Slot' writes the types, and no hint is needed, one that cannot
    be read counts as none: a name imported under 'TYPE_CHECKING' alone is
    not there as the program runs (by hand on 2026-12-25).

    Raises
    ------

    TypeError
      A hint cannot be read, and is needed.
    """
    space = dict(getattr(function, '__globals__', {}))
    space.setdefault(owner.__name__, owner)
    parameters = [*Slot.readSignature(function).parameters.values()][1:]
    found = []  # type: List[Optional[type]]
    for parameter in parameters:
      if parameter.kind not in (parameter.POSITIONAL_ONLY,
                                parameter.POSITIONAL_OR_KEYWORD):
        break
      hint = parameter.annotation
      if hint is parameter.empty:
        found.append(None)
        continue
      where = "the parameter '%s' of the slot '%s'" % (
          parameter.name, function.__qualname__)
      try:
        found.append(Slot._evalHint(hint, space, where))
      except TypeError:
        if isNeeded:
          raise
        found.append(None)
    return found

  @staticmethod
  def _findForm(function: Callable, owner: type) -> Form:
    """
    Gives the types of a slot written by a plain method: those written,
    else its hints.

    Raises
    ------

    TypeError
      A parameter has no type, or its hint and the type written
      disagree.
    """
    written = getattr(function, '__cute_slot_types__', None)
    hints = Slot._readHints(function, owner, written is None)
    name = function.__qualname__
    if written is None:
      for index, hint in enumerate(hints):
        if hint is None:
          infoSpec = """Parameter %d of the slot '%s' has no type: Qt
          needs one for each. Hint it, as 'text: str', or write the
          types, as '@Slot(str)'."""
          raise TypeError(' '.join((infoSpec % (index + 1, name)).split()))
      return (*hints,)
    for index, (said, hint) in enumerate(zip(written, hints)):
      if hint is not None and not Slot._admits(hint, said):
        infoSpec = """Parameter %d of the slot '%s' is hinted as '%s',
        and '@Slot' writes '%s'."""
        info = infoSpec % (index + 1, name, getattr(hint, '__name__', hint),
                           said.__name__)
        raise TypeError(' '.join(info.split()))
    return (*written,)

  @staticmethod
  def _admits(hint: Any, said: type) -> bool:
    """
    Says whether the hint of a parameter agrees with the type '@Slot' writes
    for it: the same, a class it is built on, one of several, 'Union[QPointF,
    QPoint]', or nothing certain, as 'Any'. What is written says what Qt is
    told. Written by hand on 2026-12-23 (the ledger's P230).
    """
    if hint is said or hint is Any:
      return True
    inside = getattr(hint, '__args__', None) or ()
    known = getattr(hint, '__origin__', None) or hint
    if known is Union or type(hint).__name__ == 'UnionType':
      return any(Slot._admits(each, said) for each in inside)
    if not isinstance(known, type):
      return True
    return known is float and said is int or issubclass(said, known)

  @staticmethod
  def findSlots(objectClass: type) -> Dict[str, List[Tuple[Form, Any]]]:
    """
    Gives the slots the objects of a class have, by name, each with its
    forms, as their types and the type the form gives back (None for
    nothing), in the order the classes of its MRO declare them, the
    farthest first. A name written again without '@Slot' keeps the slots
    of the class it is built on: Qt calls them by name. The classes of
    Qt, which have no slots of a program, are passed by.

    Raises
    ------

    TypeError
      A slot has a parameter with no type, or a hint cannot be read.
    """
    slots = {}  # type: Dict[str, List[Tuple[Form, Any]]]
    for holder in reversed(objectClass.__mro__):
      if '__qt_class__' in vars(holder) or holder is object:
        continue
      for name, member in vars(holder).items():
        found = []  # type: List[Tuple[Form, Any]]
        pairs = getattr(member, '_getSigFuncList', None)
        if pairs is not None:
          for sig, function in pairs():
            #  A form 'CuteSpace' put beside one written, for Python's
            #  bytes, is no slot of its own.
            if BytesLike.isForm(sig):
              continue
            if getattr(function, '__cute_slot__', False):
              form = (*(holder if each is THIS else each
                        for each in sig.getRawTypes()),)
              found.append((form, Slot._findReturn(function, holder)))
        elif getattr(member, '__cute_slot__', False):
          found.append((Slot._findForm(member, holder),
                        Slot._findReturn(member, holder)))
        known = slots.setdefault(name, []) if found else None
        for entry in found:
          if entry[0] not in [form for form, _ in known]:
            known.append(entry)
    return {name: known for name, known in slots.items() if known}

  @staticmethod
  def findForms(objectClass: type) -> Dict[str, List[Form]]:
    """
    Gives the forms of the slots the objects of a class have, by name;
    see 'findSlots'.

    Raises
    ------

    TypeError
      A slot has a parameter with no type, or a hint cannot be read.
    """
    return {name: [form for form, _ in entries]
            for name, entries in Slot.findSlots(objectClass).items()}
