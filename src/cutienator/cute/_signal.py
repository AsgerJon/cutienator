"""Signal is a signal of Qt on a cute class: one Qt declares, or one a
class of a program declares."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import inspect
import itertools
import sys
import weakref
from types import FunctionType
from typing import TYPE_CHECKING

from worktoy.core import Object
from worktoy.core.sentinels import THIS
from worktoy.dispatch import Dispatcher

from ..occult import Rituals
from ._slot import Slot
from ._cute_value import CuteValue
from ._cute_number import CuteNumber

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

  Form = Tuple[type, ...]
  Reader = Callable[[int, int], Any]

#  The numbers QMetaType gives the types a signal hands over as numbers,
#  each with the type of C it is read as.
NUMBERS = {
    1: ctypes.c_bool,
    2: ctypes.c_int,
    3: ctypes.c_uint,
    4: ctypes.c_longlong,
    5: ctypes.c_ulonglong,
    6: ctypes.c_double,
    32: ctypes.c_long,
    33: ctypes.c_short,
    34: ctypes.c_byte,
    35: ctypes.c_ulong,
    36: ctypes.c_ushort,
    37: ctypes.c_ubyte,
    38: ctypes.c_float,
    40: ctypes.c_byte,
}
#  The type of C a sized whole number is handed over as, by the name
#  Qt's meta-types give it; see 'CuteNumber'.
SIZED = {
    'uchar': ctypes.c_ubyte,
    'short': ctypes.c_short,
    'ushort': ctypes.c_ushort,
    'int': ctypes.c_int,
    'uint': ctypes.c_uint,
    'qlonglong': ctypes.c_longlong,
    'qulonglong': ctypes.c_ulonglong,
}
#  The type of C an enum of each size is read as.
ENUMS = {
    1: ctypes.c_byte,
    2: ctypes.c_short,
    4: ctypes.c_int,
    8: ctypes.c_longlong,
}
#  QMetaType's number of QString, and of QObject *.
QSTRING = 10
QOBJECT_STAR = 39
#  The flags of QMetaType::TypeFlag telling an enum and a QObject *.
ENUMERATION = 0x10
POINTER_TO_QOBJECT = 0x8
#  QMetaType::IsPointer: a pointer to an object of a class that is no
#  QObject, as 'QListWidgetItem *'.
IS_POINTER = 0x800


class Signal(Object):
  """
  A signal of Qt on a cute class. There are two kinds, both of this one
  class:

  - A signal Qt declares, as 'QAbstractButton.clicked'. The generated
    class names its signals in '__qt_signals__', and 'MetaCute' puts a
    'Signal' at each of those names around the function that emits it.
  - A signal a class of a program declares in its body:

      class Counter(QObject):
        changed = Signal(int)

    Each object of such a class gets the signals of its class added to
    the meta-object of its C++ object when it is made, so Qt knows them
    as its own: they connect, queue between threads and end with the
    object as every signal of Qt does.

  Read through the class, a 'Signal' is the declaration. Read through an
  object, it is a 'Signal' tied to that object, the same one at every
  read:

    button.clicked.connect(self.onClicked)
    counter.changed.emit(7)

  'connect' takes any function of Python and gives the
  'QMetaObject.Connection' Qt made; 'disconnect' takes that, the
  function, or nothing for all; 'emit' emits. As in Qt, the function
  may take fewer arguments than the signal hands over, and gets the
  first ones. As in PySide6, a method of an object is held weakly: when
  the object goes, so does the connection. Any other function is held
  for as long as the connection lasts. Qt ends the connection when the
  object that sends or the object of a method that receives goes; that
  receiving object, when it is a QObject, also decides the thread the
  function runs in, as in Qt.

  Overloads
  ---------

  A signal Qt declares in several forms, as 'QCompleter.activated' with
  a 'QString' or a 'QModelIndex', emits the form whose types the
  arguments of 'emit' match, as overloads of a cute function pick one.
  'connect' connects the first form Qt declares, or, for a function with
  '@overload' records, the form one of those names. A form Qt makes of
  a default argument, as 'clicked()' of 'clicked(bool checked = false)',
  is the full form: the function takes what it can.

  A signal of a program declares its forms by its types,
  'Signal(int, str)', or, declared bare, by the records of the methods
  connected to it in the body of the class:

    class Thing(QObject):
      derp = Signal()

      @derp.connect
      @overload(int, int)
      def derpSlot(self, a: int, b: int) -> None: ...

      @derp.connect
      @overload(int)
      def derpSlot(self, a: int) -> None: ...

  Connected in the body of the class, a method is connected for every
  object of the class, when the object is made.

  The types a signal of a program takes: bool, int (as 'qlonglong'),
  float (as 'double'), str (as 'QString'), an enum or flags of Qt (as
  'int'), a QObject of any cute class (as 'QObject*'), and a value class
  of Qt, as 'QPoint'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _argumentAt(args: int, index: int) -> int:
    """Gives the address of argument 'index' of the array of addresses
    Qt hands a slot."""
    size = ctypes.sizeof(ctypes.c_void_p)
    return ctypes.c_void_p.from_address(args + index * size).value

  @staticmethod
  def _countTaken(slot: Any, handed: int) -> int:
    """
    Gives how many of the arguments a signal hands over a function
    takes: all of them for a function taking any number, else as many
    as its parameters, at most what is handed over. For a cute function
    of overloads, the most that one of its forms takes.
    """
    dispatcher = Signal._findDispatcher(slot)
    if dispatcher is not None:
      counts = [len(sig.getRawTypes())
                for sig in dispatcher._getDeclaredSigs()]
      fitting = [count for count in counts if count <= handed]
      return max(fitting) if fitting else handed
    try:
      parameters = inspect.signature(slot).parameters.values()
    except (TypeError, ValueError):
      return handed
    count = 0
    for parameter in parameters:
      if parameter.kind == parameter.VAR_POSITIONAL:
        return handed
      if parameter.kind in (parameter.POSITIONAL_ONLY,
                            parameter.POSITIONAL_OR_KEYWORD):
        count += 1
    return min(count, handed)

  @staticmethod
  def _holdSlot(slot: Any) -> Callable[[], Any]:
    """Gives what gives the function back: weakly for a method of an
    object, as PySide6 holds one, else strongly."""
    if inspect.ismethod(slot):
      held = weakref.WeakMethod(slot)
      return held
    return lambda: slot

  @staticmethod
  def _findIdentity(slot: Any) -> Any:
    """Gives what tells one function from another for 'disconnect': a
    method of an object by its object and function, which make a new
    method at each read."""
    if inspect.ismethod(slot):
      return id(slot.__self__), slot.__func__
    return slot

  @staticmethod
  def _readFormsOf(slot: Any) -> List[Form]:
    """Gives the forms the '@overload' records of a function name, as
    the types of each, or nothing for a plain function."""
    found = getattr(slot, '_getSigFuncDict', None)
    if found is not None:
      return [(*sig.getRawTypes(),) for sig in found()]
    dispatcher = Signal._findDispatcher(slot)
    if dispatcher is None:
      return []
    return [(*sig.getRawTypes(),) for sig in dispatcher._getDeclaredSigs()]

  @staticmethod
  def _findDispatcher(slot: Any) -> Optional[Dispatcher]:
    """Gives the cute function of overloads a function is, or is read
    from: a method of an object read through it is a plain function
    standing for the one in its class, found there by its name. None
    for any other function."""
    if isinstance(slot, Dispatcher):
      return slot
    if not inspect.ismethod(slot):
      return None
    found = inspect.getattr_static(
        type(slot.__self__), slot.__func__.__name__, None)
    return found if isinstance(found, Dispatcher) else None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  #  The function emitting a signal Qt declares; None for one of a
  #  program.
  __emit_function__ = None
  #  The forms of a signal of a program, each as its types.
  __signal_forms__ = None
  #  The methods connected through a class, each as the class it was
  #  connected through, None for the body of the class the signal is
  #  declared in, and its name.
  __class_slots__ = None
  #  In a 'Signal' read through a class built on the one it is placed
  #  in: that class.
  __class_owner__ = None
  #  The 'Signal' tied to each object, made at its first read.
  __tied_signals__ = None
  #  In a 'Signal' tied to an object: the object, held weakly, and the
  #  declaration it was read from.
  __tied_object__ = None
  __tied_declaration__ = None
  #  In a 'Signal' tied to an object: what each 'connect' made, as the
  #  function's identity and the connection.
  __tied_connections__ = None
  #  What each connection keeps, by the key Qt hands back with each
  #  call: the function, the readers of the arguments, how many it takes
  #  and the connection.
  __signal_links__ = dict()  # type: Dict[int, list]
  __next_keys__ = itertools.count(1)
  #  The two functions of C every connection calls, made at the first.
  __call_function__ = None
  __drop_function__ = None
  #  The function of C Qt's call of a slot of a program comes to, made
  #  with the first extra method list holding one, and each such slot,
  #  by its list and place there: its name, form, and the readers of its
  #  arguments, made at its first call.
  __slot_call_function__ = None
  __slot_entries__ = dict()  # type: Dict[Tuple[int, int], list]
  #  The extra method list of each class of a program whose objects
  #  have signals of a program, made with the class, as its address,
  #  with the method index of each of those signals, by name and form;
  #  or the error the Qt of this machine gave; see 'settleClass'.
  __class_lists__ = weakref.WeakKeyDictionary()
  #  What an object of each class needs when it is made; see '_findPlan'.
  __class_plans__ = weakref.WeakKeyDictionary()

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getEmitFunction(self) -> Any:
    """Gives the function emitting a signal Qt declares, or None for a
    signal of a program."""
    return self.__emit_function__

  def isDeclaredByQt(self) -> bool:
    """Tells whether Qt declares the signal, as opposed to a class of a
    program."""
    return self.__emit_function__ is not None

  def getForms(self) -> List[Form]:
    """Gives the forms of a signal of a program, each as its types: the
    types it was declared with, else those of the '@overload' records
    of the methods connected in the body, else the one form taking
    nothing."""
    if self.__signal_forms__:
      return list(self.__signal_forms__)
    return [()]

  def getClassSlots(self, objectClass: Optional[type] = None) -> Tuple[
      str, ...]:
    """Gives the names of the methods connected through a class: those
    connected in the body of the class the signal is declared in, and,
    for an object of a class given, those connected through that class
    or one it is built on."""
    found = []  # type: List[str]
    for owner, name in self.__class_slots__ or ():
      if owner is None or (
          objectClass is not None and owner in objectClass.__mro__):
        if name not in found:
          found.append(name)
    return (*found,)

  def _getTiedObject(self) -> Any:
    """
    Gives the object a 'Signal' read through an object is tied to.

    Raises
    ------

    TypeError
      The 'Signal' was read through the class: it is the declaration,
      which has no object to connect or emit.

    RuntimeError
      Python has let go of the object.
    """
    if self.__tied_object__ is None:
      infoSpec = """The signal '%s' was read through the class, where it
      is the declaration. Read it through an object to connect or emit
      it; in the body of a class, '@%s.connect' connects a method for
      every object."""
      name = self.getFieldName()
      info = infoSpec % (name, name)
      raise TypeError(' '.join(info.split()))
    found = self.__tied_object__()
    if found is None:
      raise RuntimeError('The object of the signal is gone.')
    return found

  @classmethod
  def _getCallFunctions(cls) -> Tuple[Any, Any]:
    """Gives the two functions of C every connection calls: one for a
    call, with the key and Qt's arguments, and one for the end of the
    connection, with the key. Made once and held here, as C++ keeps
    only their addresses."""
    if cls.__call_function__ is None:
      callType = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p)
      dropType = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      type.__setattr__(cls, '__call_function__', callType(cls._callSlot))
      type.__setattr__(cls, '__drop_function__', dropType(cls._dropLink))
    return cls.__call_function__, cls.__drop_function__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setEmitFunction(self, function: Any) -> None:
    """
    Sets the function emitting a signal Qt declares: a cute function,
    of overloads or not, or the function standing at a signal that has
    no cute function yet, as a private signal of Qt ('QTimer.timeout'),
    which raises NotImplementedError when emitted and connects all the
    same. 'MetaCute' calls this when it puts the 'Signal' in place, and
    again when it builds that function anew, after a class one of its
    forms names is made.

    Raises
    ------

    TypeError
      What is given is no function.
    """
    if not isinstance(function, (Dispatcher, staticmethod, FunctionType)):
      infoSpec = """A signal of Qt emits through a cute function, not
      through '%s'."""
      info = infoSpec % type(function).__name__
      raise TypeError(' '.join(info.split()))
    self.__emit_function__ = function

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _callSlot(cls, key: int, args: int) -> None:
    """
    Calls the function of a connection, with the arguments Qt hands
    over, as many as it takes. A method whose object is gone ends the
    connection instead. Whatever is raised is kept by
    'Rituals.keepException', which raises it where Python was.
    """
    try:
      link = cls.__signal_links__.get(key, None)
      if link is None:
        return
      slot, readers, count, connection = link
      function = slot()
      if function is None:
        if connection is not None:
          from ..QtCore import QObject
          QObject.disconnect(connection)
        return
      values = [read(args, index + 1)
                for index, read in enumerate(readers[:count])]
      function(*values)
    except BaseException as exception:
      Rituals.keepException(exception)

  @classmethod
  def _dropLink(cls, key: int) -> None:
    """Lets go of what a connection kept, when Qt ends it."""
    cls.__signal_links__.pop(key, None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __get__(self, instance: Any, owner: type) -> Any:
    """
    Read through the class the signal is placed in, the declaration;
    through an object, the 'Signal' tied to it, see '__instance_get__';
    through a class built on the one it is placed in, a 'Signal' tied
    to that class, whose 'connect' connects a method for the objects of
    that class and of those built on it alone.
    """
    if instance is not None or owner is self.getFieldOwner():
      return super().__get__(instance, owner)
    view = Signal()
    view.__emit_function__ = self.__emit_function__
    view.__signal_forms__ = self.__signal_forms__
    view.__field_name__ = self.getFieldName()
    view.__field_owner__ = self.getFieldOwner()
    view.__class_owner__ = owner
    view.__tied_declaration__ = self
    return view

  def __instance_get__(self, instance: Any, owner: type, **kwargs) -> Any:
    """Gives the 'Signal' tied to the object read through, the same one
    at each read."""
    if self.__tied_signals__ is None:
      self.__tied_signals__ = weakref.WeakKeyDictionary()
    tied = self.__tied_signals__.get(instance, None)
    if tied is None:
      tied = Signal()
      tied.__emit_function__ = self.__emit_function__
      tied.__signal_forms__ = self.__signal_forms__
      tied.__field_name__ = self.getFieldName()
      tied.__field_owner__ = self.getFieldOwner()
      tied.__tied_object__ = weakref.ref(instance)
      tied.__tied_declaration__ = self
      tied.__tied_connections__ = []
      self.__tied_signals__[instance] = tied
    return tied

  def __repr__(self) -> str:
    """Says which signal it is, and of what."""
    owner = self.getFieldOwner()
    where = owner.__name__ if owner is not None else '?'
    if self.__tied_object__ is None:
      return '<Signal %s.%s>' % (where, self.getFieldName())
    return '<Signal %s.%s of %r>' % (
        where, self.getFieldName(), self.__tied_object__())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, *types: type) -> None:
    """
    A signal a class of a program declares, with the types it hands
    over, or bare: see the class.

    Raises
    ------

    TypeError
      One of the types is not a class.
    """
    super().__init__(*types)
    for given in types:
      if not isinstance(given, type) and CuteValue.findKind(given) is None:
        infoSpec = """A signal is declared with the types it hands over,
        as 'Signal(int, str)', not with '%r'."""
        raise TypeError(' '.join((infoSpec % (given,)).split()))
    self.__signal_forms__ = [(*types,)] if types else []
    self.__class_slots__ = []

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findMethods(self, sender: Any) -> List[Any]:
    """
    Gives the methods of the sender's meta-object that are the forms of
    this signal, in the order Qt declares them, each a QMetaMethod. A
    form Qt makes of a default argument is left out: its connections
    get the full form's arguments.

    Raises
    ------

    LookupError
      The sender's meta-object has no such signal.
    """
    from ..QtCore import QMetaMethod
    name = self.getFieldName().encode()
    meta = sender.metaObject()
    if not self.isDeclaredByQt():
      indexes = Signal._indexesOf(sender)
      found = [meta.method(indexes[key]) for key in sorted(indexes)
               if key[0] == self.getFieldName()]
    else:
      found = []
      signal = QMetaMethod.MethodType.Signal
      cloned = QMetaMethod.Attributes.Cloned.value
      for index in range(meta.methodCount()):
        method = meta.method(index)
        if method.methodType() != signal:
          continue
        if bytes(method.name()) != name:
          continue
        if method.attributes() & cloned:
          continue
        found.append(method)
    if not found:
      infoSpec = """The meta-object of %r has no signal '%s'."""
      info = infoSpec % (sender, self.getFieldName())
      raise LookupError(' '.join(info.split()))
    return found

  def _findTypes(self, method: Any, sender: Any) -> Form:
    """Gives the types of Python a form of the signal hands over: those
    of the form of its emitting function taking as many, for a signal of
    Qt, else, when it names none, those its meta-types say; the form
    declared, for a signal of a program."""
    count = method.parameterCount()
    emitting = self.__emit_function__
    if emitting is None:
      forms = self.getForms()
    elif isinstance(emitting, Dispatcher):
      forms = [(*sig.getRawTypes(),)
               for sig in emitting._getDeclaredSigs()]
    else:
      forms = []
    owner = self.getFieldOwner() or type(sender)
    for form in forms:
      if len(form) == count:
        return (*(owner if each is THIS else each for each in form),)
    return (*(self._findPythonType(method.parameterType(index))
              for index in range(count)),)

  @staticmethod
  def _findPythonType(typeId: int) -> type:
    """
    Gives the type of Python an argument of a meta-type is handed to a
    function as, for a signal of Qt whose emitting function names no
    types: a number, text, a QObject of the cute class it really is, or
    a value class of Qt whose cute class is made, or the cute class of an
    object handed by its address, as 'QListWidgetItem *'.

    Raises
    ------

    TypeError
      Python cannot take an argument of that type from a signal yet.
    """
    from ..QtCore import QMetaType, QObject
    if typeId == 1:
      return bool
    if typeId in (6, 38):
      return float
    if typeId in NUMBERS:
      return int
    if typeId == QSTRING:
      return str
    metaType = QMetaType(typeId)
    flags = metaType.flags().value
    if flags & ENUMERATION:
      return int
    if flags & POINTER_TO_QOBJECT or typeId == QOBJECT_STAR:
      return QObject
    name = metaType.name() or ''
    if flags & IS_POINTER:
      name = name.rstrip('*').strip()
    #  A cute class is made when it is first asked for: each part of Qt
    #  imported so far is asked for it.
    for moduleName in sorted(sys.modules):
      if moduleName.startswith('cutienator.Qt') and (
          moduleName.count('.') == 1):
        found = getattr(sys.modules[moduleName], name, None)
        if isinstance(found, type):
          return found
    infoSpec = """A signal cannot hand Python a '%s' yet (QMetaType
    %d)."""
    raise TypeError(' '.join((infoSpec % (name, typeId)).split()))

  @staticmethod
  def _makeReader(given: type, typeId: int) -> Reader:
    """
    Gives the function reading an argument Qt hands over, by the type of
    Python a form of the signal names and the number QMetaType gives the
    type of C++.

    Raises
    ------

    TypeError
      Python cannot take an argument of that type from a signal yet.
    """
    from ..QtCore import QMetaType, QObject
    from ._cute_num import CuteNum
    from ._cute_flags import CuteFlags
    at = Signal._argumentAt
    kind = CuteValue.findKind(given)
    if kind is not None:
      #  A value Python takes as its own, as bytes or a list: read as its
      #  cute class, then turned.
      cuteClass, toPython = kind[1], kind[2]

      def readKind(args: int, i: int) -> Any:
        address = Rituals.callFrom(
            'QtCore', 'ritual_cute_slot_copy', args, i, typeId)
        return toPython(cuteClass._cuteOwning(address))

      return readKind
    if given is type(None):
      #  A form taking 'None' in the place of no object: the type the
      #  meta-type says.
      given = Signal._findPythonType(typeId)
    if given is bool:
      return lambda args, i: ctypes.c_bool.from_address(at(args, i)).value
    if given is str and typeId == QSTRING:
      return lambda args, i: Rituals.callFrom(
          'QtCore', 'ritual_cute_slot_text', args, i)
    if given in (int, float) or issubclass(
        given, (CuteNum, CuteFlags, CuteNumber)):
      number = NUMBERS.get(typeId, None)
      if number is None:
        number = ENUMS.get(QMetaType(typeId).sizeOf(), None)
      if number is None:
        infoSpec = """A signal hands over a number of QMetaType %d, of a
        size Python does not read."""
        raise TypeError(' '.join((infoSpec % typeId).split()))
      if given in (int, float) or issubclass(given, CuteNumber):
        return lambda args, i: number.from_address(at(args, i)).value
      return lambda args, i: given(number.from_address(at(args, i)).value)
    if isinstance(given, type) and issubclass(given, QObject):
      def readObject(args: int, i: int) -> Any:
        address = ctypes.c_void_p.from_address(at(args, i)).value
        return given._cuteAt(address)

      return readObject
    pointer = QMetaType(typeId).flags().value & IS_POINTER
    if pointer and getattr(given, '__qt_class__', None) is not None:
      #  An object Qt hands by its address, as the item of a list: the
      #  cute object standing for it, made around it, not a copy.
      def readPointer(args: int, i: int) -> Any:
        address = ctypes.c_void_p.from_address(at(args, i)).value
        return given._cuteAt(address)

      return readPointer
    if getattr(given, '__qt_class__', None) is not None:
      def readValue(args: int, i: int) -> Any:
        address = Rituals.callFrom(
            'QtCore', 'ritual_cute_slot_copy', args, i, typeId)
        return given._cuteOwning(address)

      return readValue
    infoSpec = """A signal cannot hand Python a '%s' yet (QMetaType
    %d)."""
    info = infoSpec % (getattr(given, '__name__', given), typeId)
    raise TypeError(' '.join(info.split()))

  def _chooseMethods(
      self,
      methods: List[Any],
      slot: Any,
      sender: Any,
  ) -> List[Any]:
    """Gives the forms a function connects to: each form one of its
    '@overload' records names by the same types, else the first form."""
    wanted = self._readFormsOf(slot)
    chosen = [method for method in methods
              if self._findTypes(method, sender) in wanted]
    return chosen or methods[:1]

  def connect(self, slot: Any, type_: Any = None) -> Any:
    """
    Connects a function to the signal of the object, or, read through
    the class, a method for every object; see the class.

    Parameters
    ----------

    slot : Any
      The function. Through the class: a function or '@overload' record
      in the body of the class, which is given back as it is, so
      worktoy still makes the method of it.

    type_ : Qt.ConnectionType
      How Qt calls the function; Qt.ConnectionType.AutoConnection when
      left out.

    Returns
    -------

    QMetaObject.Connection
      The connection Qt made. Through the class, the function given.

    Raises
    ------

    TypeError
      The slot cannot be called, or the signal hands over an argument
      Python cannot take yet.

    RuntimeError
      Qt refused the connection.
    """
    if self.__tied_object__ is None:
      return self._connectInClass(slot)
    if not callable(slot):
      infoSpec = """A signal connects to a function, not to '%r'."""
      raise TypeError(' '.join((infoSpec % (slot,)).split()))
    from ..QtCore import QObject, Qt
    sender = self._getTiedObject()
    if type_ is None:
      type_ = Qt.ConnectionType.AutoConnection
    context = getattr(slot, '__self__', None)
    if not isinstance(context, QObject):
      context = sender
    methods = self._chooseMethods(self._findMethods(sender), slot, sender)
    made = [self._connectMethod(sender, method, slot, context, type_)
            for method in methods]
    return made[0]

  def _connectMethod(
      self,
      sender: Any,
      method: Any,
      slot: Any,
      context: Any,
      type_: Any,
  ) -> Any:
    """Connects one form of the signal to a function; see 'connect'."""
    from ..QtCore import QMetaObject
    types = self._findTypes(method, sender)
    readers = (*(self._makeReader(given, method.parameterType(index))
                 for index, given in enumerate(types)),)
    count = self._countTaken(slot, len(readers))
    key = next(Signal.__next_keys__)
    link = [self._holdSlot(slot), readers, count, None]
    Signal.__signal_links__[key] = link
    call, drop = self._getCallFunctions()
    address = Rituals.callFrom(
        'QtCore', 'ritual_cute_connect_slot', sender._addressAs('QObject'),
        method.methodIndex(), context._addressAs('QObject'),
        ctypes.cast(call, ctypes.c_void_p).value,
        ctypes.cast(drop, ctypes.c_void_p).value, key, type_.value)
    connection = QMetaObject.Connection._cuteOwning(address)
    if not Rituals.callFrom(
        'QtCore', 'ritual_cute_connection_made', address):
      Signal.__signal_links__.pop(key, None)
      infoSpec = """Qt refused to connect '%s' of %r to %r."""
      info = infoSpec % (self.getFieldName(), sender, slot)
      raise RuntimeError(' '.join(info.split()))
    link[3] = connection
    self.__tied_connections__.append(
        (self._findIdentity(slot), connection))
    return connection

  def _connectInClass(self, slot: Any) -> Any:
    """
    Notes a method as connected for every object: of the class the
    signal is declared in, connected in its body, or of the class it
    was read through and those built on it; and the forms its
    '@overload' records name as forms of a bare signal of a program.
    Gives the function back, as it is.

    Raises
    ------

    TypeError
      What is given has no name of a method.
    """
    name = getattr(slot, '__name__', None)
    if not isinstance(name, str):
      infoSpec = """'@%s.connect' in the body of a class takes a method
      of the class, not '%r'."""
      info = infoSpec % (self.getFieldName(), slot)
      raise TypeError(' '.join(info.split()))
    declaration = self.__tied_declaration__ or self
    entry = (self.__class_owner__, name)
    if entry not in declaration.__class_slots__:
      declaration.__class_slots__.append(entry)
    if not self.isDeclaredByQt():
      for form in self._readFormsOf(slot):
        if form not in declaration.__signal_forms__:
          declaration.__signal_forms__.append(form)
    return slot

  def disconnect(self, what: Any = None) -> bool:
    """
    Ends connections of the signal of the object: the one a connection
    names, every one of a function, or, with nothing, every one made
    through 'connect'. Tells whether any was ended.
    """
    from ..QtCore import QMetaObject, QObject
    self._getTiedObject()
    kept, ended = [], False
    for identity, connection in self.__tied_connections__:
      if what is None:
        hit = True
      elif isinstance(what, QMetaObject.Connection):
        hit = connection is what
      else:
        hit = identity == self._findIdentity(what)
      if hit:
        ended = QObject.disconnect(connection) or ended
      else:
        kept.append((identity, connection))
    self.__tied_connections__ = kept
    return ended

  def emit(self, *args: Any) -> None:
    """
    Emits the signal of the object with the arguments: a signal Qt
    declares through its emitting function, which picks the form by the
    types of the arguments; a signal of a program through the form
    whose types the arguments are of.

    Raises
    ------

    TypeError
      No form of the signal takes these arguments.
    """
    sender = self._getTiedObject()
    if self.isDeclaredByQt():
      emitting = self.__emit_function__.__get__(sender, type(sender))
      emitting(*args)
      return
    self._emitDeclared(sender, args)

  def _emitDeclared(self, sender: Any, args: Tuple[Any, ...]) -> None:
    """Emits a signal of a program: the arguments made into what Qt
    takes, by the form they fit."""
    from ..QtCore import QObject
    forms = self.getForms()
    for number, form in enumerate(forms):
      if len(form) != len(args):
        continue
      if all(CuteValue.fits(arg, given)
             for arg, given in zip(args, form)):
        break
    else:
      infoSpec = """No form of the signal '%s' takes %s. Its forms: %s."""
      shown = ', '.join(type(arg).__name__ for arg in args) or 'nothing'
      known = '; '.join('(%s)' % ', '.join(
          getattr(t, '__name__', str(t)) for t in form) for form in forms)
      info = infoSpec % (self.getFieldName(), shown, known)
      raise TypeError(' '.join(info.split()))
    index = Signal._indexesOf(sender)[(self.getFieldName(), number)]
    held, texts = [], []
    argv = (ctypes.c_void_p * (len(args) + 1))()
    try:
      for place, (arg, given) in enumerate(zip(args, form), 1):
        value = self._makeArgument(arg, given, texts)
        held.append(value)
        argv[place] = self._addressOfArgument(value)
      Rituals.callFrom(
          'QtCore', 'ritual_cute_emit', sender._addressAs('QObject'), index,
          ctypes.addressof(argv))
    finally:
      for text in texts:
        Rituals.callFrom('QtCore', 'ritual_cute_value_free', text, QSTRING)

  @staticmethod
  def _addressOfArgument(value: Any) -> int:
    """Gives the address Qt is handed for what '_makeArgument' gave:
    the address itself, that of a value of C, or that of the C++ object
    of a cute object, which the caller holds until Qt is done."""
    if isinstance(value, int):
      return value
    qtClass = getattr(type(value), '__qt_class__', None)
    if isinstance(qtClass, str):
      return value._addressAs(qtClass)
    return ctypes.addressof(value)

  @staticmethod
  def _makeArgument(arg: Any, given: type, texts: List[int]) -> Any:
    """Gives what stands for one argument of a signal of a program: a
    value of C to take the address of, the address itself of a value in
    C++, or a cute object made of a value Python takes as its own, as a
    list; see '_addressOfArgument'. A QString made for text is noted in
    'texts', to be freed after the emission."""
    from ..QtCore import QObject
    from ._cute_num import CuteNum
    from ._cute_flags import CuteFlags
    kind = CuteValue.findKind(given)
    if kind is not None:
      return kind[3](arg)
    if isinstance(given, type) and issubclass(given, CuteNumber):
      return SIZED[given.__qt_type__](arg)
    if given is bool:
      return ctypes.c_bool(arg)
    if given is int:
      return ctypes.c_longlong(arg)
    if given is float:
      return ctypes.c_double(arg)
    if given is str:
      text = Rituals.callFrom(
          'QtCore', 'ritual_cute_text_new', arg.encode('utf-8'))
      texts.append(text)
      return text
    if issubclass(given, (CuteNum, CuteFlags)):
      return ctypes.c_int(arg.value)
    if issubclass(given, QObject):
      return ctypes.c_void_p(arg._addressAs('QObject'))
    return arg._addressAs(given.__qt_class__)

  @staticmethod
  def _typeNameOf(given: type) -> str:
    """
    Gives the name of the type of C++ a type of Python is handed over as
    by a signal of a program.

    Raises
    ------

    TypeError
      A signal of a program cannot hand over that type yet.
    """
    from ..QtCore import QObject
    from ._cute_num import CuteNum
    from ._cute_flags import CuteFlags
    kind = CuteValue.findKind(given)
    if kind is not None:
      return kind[0]
    names = {bool: 'bool', int: 'qlonglong', float: 'double',
             str: 'QString'}
    if given in names:
      return names[given]
    if isinstance(given, type) and issubclass(given, CuteNumber):
      return given.__qt_type__
    if not isinstance(given, type):
      infoSpec = """A signal or slot of a program cannot hand over a
      '%s'."""
      raise TypeError(' '.join((infoSpec % (given,)).split()))
    if issubclass(given, (CuteNum, CuteFlags)):
      return 'int'
    if issubclass(given, QObject):
      return 'QObject*'
    qtClass = getattr(given, '__qt_class__', None)
    if isinstance(qtClass, str):
      return qtClass
    infoSpec = """A signal of a program cannot hand over a '%s' yet. It
    takes bool, int, float, str, bytes, a list, a dict, an enum or flags
    of Qt, a QObject of any cute class and a value class of Qt."""
    raise TypeError(' '.join((infoSpec % given.__name__).split()))

  @classmethod
  def settleObject(cls, cuteObject: Any) -> None:
    """
    Gives a QObject just made what its class declares: the extra method
    list of its class, holding the signals of the classes of the program
    it is of, and the methods connected in their bodies, connected.
    'CuteMixin' calls this when the C++ object has just been made.

    Raises
    ------

    RuntimeError
      The C++ object is no Cute++ object, and cannot hold the list.
    """
    declared, connected = cls._findPlan(type(cuteObject))
    held = cls.__class_lists__.get(type(cuteObject), None)
    if declared or held is not None:
      if isinstance(held, BaseException):
        #  Qt's library offers no method list of the class of Qt: the
        #  list is built on that of this object, its first.
        del cls.__class_lists__[type(cuteObject)]
        held = cls._findClassList(
            type(cuteObject), cuteObject._addressAs('QObject'))
      if held is None:
        infoSpec = """The class '%s' has no extra method list: MetaCute
        did not make it."""
        info = infoSpec % type(cuteObject).__name__
        raise RuntimeError(' '.join(info.split()))
      address = cuteObject._addressAs('QObject')
      if not Rituals.callFrom(
          'QtCore', 'ritual_cute_set_class_meta', address, held[0]):
        infoSpec = """The signals and slots of '%s' cannot be given to its
        C++ object: it is no Cute++ object."""
        info = infoSpec % type(cuteObject).__name__
        raise RuntimeError(' '.join(info.split()))
    for name, slotName in connected:
      getattr(cuteObject, name).connect(getattr(cuteObject, slotName))

  @classmethod
  def _indexesOf(cls, sender: Any) -> Dict[Tuple[str, int], int]:
    """Gives the method index of each signal of a program an object
    has, by name and form: those of the extra method list of its
    class, or none."""
    held = cls.__class_lists__.get(type(sender), None)
    return held[1] if isinstance(held, tuple) else {}

  @classmethod
  def settleClass(cls, newClass: type) -> None:
    """
    Makes the extra method list of a class of a program as MetaCute
    makes the class, when its objects have signals or slots of a
    program: a QObject of a class Qt does not declare. Where Qt's
    library does not offer the method list it is built on, as for many
    private classes, the error is kept, and the list is built when the
    first object of the class is made, on the list that object tells Qt
    of; see 'settleObject'.

    Raises
    ------

    TypeError
      A slot has a parameter with no type, or one Qt cannot be told of.
    """
    if '__qt_class__' in vars(newClass):
      return
    if not cls._isQObjectClass(newClass):
      return
    if not cls._hasEntries(newClass):
      return
    #  A slot of a type Qt cannot be told of is refused with the class,
    #  even where the list waits for the first object.
    for entries in Slot.findSlots(newClass).values():
      for form, giving in entries:
        for given in (*form, *(() if giving is None else (giving,))):
          cls._typeNameOf(given)
    try:
      cls._findClassList(newClass)
    except NotImplementedError as error:
      cls.__class_lists__[newClass] = error

  @classmethod
  def _hasEntries(cls, objectClass: type) -> bool:
    """Says whether the objects of a class have signals, slots or class
    infos of a program, which its extra method list holds; see 'Slot'
    and 'ClassInfo'."""
    return bool(cls._findDeclared(objectClass)
                or Slot.findForms(objectClass)
                or any(vars(holder).get('__class_info__', None)
                       for holder in objectClass.__mro__))

  @classmethod
  def _getSlotCallFunction(cls) -> Any:
    """Gives the function of C Qt's call of a slot of a program comes
    to, made and handed to the hand ritual file 'cute_slot_object' once,
    and held here, as C++ keeps only its address."""
    if cls.__slot_call_function__ is None:
      callType = ctypes.CFUNCTYPE(
          ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int,
          ctypes.c_void_p)
      function = callType(cls._callClassSlot)
      type.__setattr__(cls, '__slot_call_function__', function)
      Rituals.callFrom(
          'QtCore', 'ritual_cute_set_slot_call',
          ctypes.cast(function, ctypes.c_void_p).value)
    return cls.__slot_call_function__

  @classmethod
  def _callClassSlot(cls, address: int, meta: int, place: int,
                     args: int) -> int:
    """
    Calls a slot of a program Qt calls: the method of that name of the
    object, with the arguments Qt hands over, read by the types of the
    slot, and puts what it gives where Qt asked for it, as another
    program calling the slot over D-Bus does. Gives 0, or 1 when the
    slot raised, or gave a value of another type than its return hint:
    what was raised is then kept by 'Rituals.keepException', which
    raises it where Python was, and the caller sees the call failed.
    """
    try:
      entry = cls.__slot_entries__.get((meta, place), None)
      if entry is None:
        infoSpec = """Qt called method %d of an extra method list that
        holds no slot of a program there."""
        raise RuntimeError(' '.join((infoSpec % place).split()))
      name, form, giving, readers = entry
      if readers is None:
        from ..QtCore import QMetaObject
        offset = Rituals.callFrom(
            'QtCore', 'ritual_cute_method_offset', meta)
        method = QMetaObject._cuteAt(meta).method(offset + place)
        readers = [cls._makeReader(given, method.parameterType(index))
                   for index, given in enumerate(form)]
        returnId = method.returnType()
        entry[3] = readers = (readers, returnId)
      readers, returnId = readers
      from ..QtCore import QObject
      cuteObject = QObject._cuteAt(address)
      function = getattr(cuteObject, name, None)
      if not callable(function):
        infoSpec = """Qt called the slot '%s' of %r, which has no method
        of that name."""
        raise RuntimeError(' '.join((infoSpec % (name, cuteObject)).split()))
      given = function(*(read(args, index + 1)
                         for index, read in enumerate(readers)))
      if giving is not None:
        cls._giveBack(args, returnId, given, giving, name)
      return 0
    except BaseException as exception:
      Rituals.keepException(exception)
      return 1

  @classmethod
  def _giveBack(cls, args: int, returnId: int, given: Any, giving: Any,
                name: str) -> None:
    """
    Puts what a slot gave where Qt asked for it, 'args[0]'; nothing
    when Qt asked for nothing, as a signal calling the slot does.

    Raises
    ------

    TypeError
      The slot gave a value of another type than its return hint.
    """
    if not ctypes.c_void_p.from_address(args).value:
      return
    if not CuteValue.fits(given, giving):
      infoSpec = """The slot '%s' gave %r, and its return hint says
      '%s'."""
      info = infoSpec % (name, given, getattr(giving, '__name__', giving))
      raise TypeError(' '.join(info.split()))
    texts = []  # type: List[int]
    try:
      value = cls._makeArgument(given, giving, texts)
      Rituals.callFrom(
          'QtCore', 'ritual_cute_slot_give', args, returnId,
          cls._addressOfArgument(value))
    finally:
      for text in texts:
        Rituals.callFrom('QtCore', 'ritual_cute_value_free', text, QSTRING)

  @staticmethod
  def _isQObjectClass(objectClass: type) -> bool:
    """Says whether a class is built on Qt's QObject, read off the cute
    classes of its MRO, since QtCore is not made yet while MetaCute
    makes its classes."""
    return any(
        vars(holder).get('__qt_class__', None) == 'QObject'
        for holder in objectClass.__mro__)

  @classmethod
  def _findDeclared(cls, objectClass: type) -> Dict[str, Any]:
    """Gives the signals of a program the objects of a class have, by
    name: those declared in the bodies of its classes."""
    declared = {}  # type: Dict[str, Signal]
    for holder in reversed(objectClass.__mro__):
      for name, member in vars(holder).items():
        if isinstance(member, Signal) and not member.isDeclaredByQt():
          declared[name] = member
    return declared

  @classmethod
  def _findPlan(cls, objectClass: type) -> Tuple[Dict[str, Any], list]:
    """Gives what an object of a class needs when it is made: the
    signals of the program its classes declare, by name, and each
    method connected in a body, as the names of the signal and the
    method. Found once for each class."""
    plans = cls.__class_plans__
    plan = plans.get(objectClass, None)
    if plan is not None:
      return plan
    declared = {}  # type: Dict[str, Signal]
    connected = {}  # type: Dict[Tuple[str, str], None]
    for holder in reversed(objectClass.__mro__):
      for name, member in vars(holder).items():
        if not isinstance(member, Signal):
          continue
        if not member.isDeclaredByQt():
          declared[name] = member
        connected.update(
            ((name, slotName), None)
            for slotName in member.getClassSlots(objectClass))
    plan = (declared, [*connected])
    plans[objectClass] = plan
    return plan

  @classmethod
  def _findListParent(cls, objectClass: type) -> Optional[type]:
    """Gives the class whose extra method list the list of a class is
    built on, as moc builds the method list of a class on that of the
    class it is built on: the nearest class of the program after it, a
    QObject with signals or slots of a program, or None, when the list
    is built on the method list of its class of Qt."""
    for holder in objectClass.__mro__[1:]:
      if '__qt_class__' in vars(holder):
        continue
      if not cls._isQObjectClass(holder):
        continue
      if cls._hasEntries(holder):
        return holder
    return None

  @classmethod
  def _findQtMethodList(cls, objectClass: type,
                        address: Optional[int] = None) -> int:
    """Gives the address of the method list moc wrote for the class of
    Qt a class of a program is built on, the nearest cute class of its
    MRO, from the ritual RitualGenerator writes for each QObject. Where
    Qt's library does not offer it, as for many private classes, and an
    object of the class is given, from that object: the list it tells
    Qt of before it holds an extra one."""
    for holder in objectClass.__mro__:
      qtClass = vars(holder).get('__qt_class__', None)
      if isinstance(qtClass, str):
        break
    else:
      raise TypeError('%s is no cute class' % objectClass.__name__)
    ritualName = 'ritual_method_list_%s' % qtClass.replace('::', '_')
    partName = objectClass._getPartName()
    try:
      return Rituals.callFrom(partName, ritualName)
    except NotImplementedError:
      if address is None:
        raise
      return Rituals.callFrom('QtCore', 'ritual_cute_meta_of', address)

  @classmethod
  def _findClassList(cls, objectClass: type,
                     address: Optional[int] = None) -> Tuple[
      int, Dict[Tuple[str, int], int]]:
    """
    Gives the extra method list of a class of a program, made as the
    class is made, as its address, with the method index of each signal
    of a program its objects have, by name and form. The list holds the
    signals its parent's list does not, as their own; a signal a class
    declares again at a name of its parent's hides the parent's. After
    them it holds the slots its parent's list does not; see 'Slot'.

    Raises
    ------

    TypeError
      A signal or slot takes a type Qt cannot be told of.
    """
    held = cls.__class_lists__.get(objectClass, None)
    if isinstance(held, BaseException):
      if address is None:
        raise held
      del cls.__class_lists__[objectClass]
    elif held is not None:
      return held
    declared = cls._findDeclared(objectClass)
    slots = Slot.findSlots(objectClass)
    parent = cls._findListParent(objectClass)
    if parent is None:
      superMeta = cls._findQtMethodList(objectClass, address)
      indexes, inherited = {}, {}  # type: Dict, Dict
      inheritedSlots = {}  # type: Dict[str, List[Form]]
    else:
      superMeta, indexes = cls._findClassList(parent, address)
      inherited = cls._findDeclared(parent)
      inheritedSlots = Slot.findForms(parent)
    lines, keys = [], []
    for name, signal in declared.items():
      if inherited.get(name, None) is signal:
        continue
      for number, form in enumerate(signal.getForms()):
        lines.append('2%s(%s)' % (name, ','.join(
            cls._typeNameOf(given) for given in form)))
        keys.append((name, number))
    #  The slots after the signals, as moc orders them, each with the
    #  type it gives back after a tab.
    slotKeys = []  # type: List[Tuple[str, Form, Any]]
    for name, entries in slots.items():
      for form, giving in entries:
        if form in inheritedSlots.get(name, ()):
          continue
        line = '1%s(%s)' % (name, ','.join(
            cls._typeNameOf(given) for given in form))
        if giving is not None:
          line = '%s\t%s' % (line, cls._typeNameOf(giving))
        lines.append(line)
        slotKeys.append((name, form, giving))
    for key, value in (vars(objectClass).get('__class_info__', None)
                       or {}).items():
      lines.append('c%s\t%s' % (key, value))
    meta = Rituals.callFrom(
        'QtCore', 'ritual_cute_class_meta', superMeta,
        objectClass.__name__.encode(), '\n'.join(lines).encode())
    if slotKeys:
      cls._getSlotCallFunction()
    for place, (name, form, giving) in enumerate(slotKeys, len(keys)):
      cls.__slot_entries__[(meta, place)] = [name, form, giving, None]
    first = Rituals.callFrom('QtCore', 'ritual_cute_method_offset', meta)
    own = {name for name, _ in keys}
    indexes = {key: index for key, index in indexes.items()
               if key[0] not in own}
    indexes.update((key, first + place) for place, key in enumerate(keys))
    held = (meta, indexes)
    cls.__class_lists__[objectClass] = held
    return held
