"""NamedCall is one call of a function of C++ that Qt finds by its name."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import inspect
import keyword
import math
import weakref
from types import FunctionType, MethodType
from typing import TYPE_CHECKING

from worktoy.utilities import typeCast

from ..occult import Rituals
from ._bytes_like import BytesLike
from ._cute_flags import CuteFlags
from ._cute_num import CuteNum
from ._cute_number import CuteNumber
from ._cute_space import CuteSpace
from ._cute_value import CuteValue
from ._signal import ENUMERATION, IS_POINTER, NUMBERS, POINTER_TO_QOBJECT
from ._signal import QOBJECT_STAR, QSTRING, Signal, SIZED, VOID_STAR

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

  #  One value as Qt is handed it: the number QMetaType has for its type,
  #  the name of the type where Qt has no number, where the value is, and
  #  what holds it there.
  Cell = Tuple[int, Optional[bytes], Optional[int], Any]
  #  How far a value is from what a function asks for, and its cell.
  Fit = Tuple[int, Cell]

#  QMetaType's numbers of the types looked at by number here.
BOOL, VOID, QVARIANT, NULLPTR = 1, 43, 41, 51
QVARIANTMAP, QVARIANTLIST, QVARIANTHASH = 8, 9, 28
QSTRINGLIST, QBYTEARRAY = 11, 12
#  How far a value is from the type a function asks for, the nearest first:
#  of that very type; of the same sort, as an int for a 'qlonglong' or a
#  QLabel for a 'QWidget*'; made into it, as an int for a 'double'; and any
#  value for a QVariant, which is what a function of QML takes.
EXACT, ALIKE, MADE, ANYTHING = 0, 100, 10000, 1000000


class NamedCall:
  """
  One call of a function of a C++ object that Qt finds by its name, as
  'QMetaObject.invokeMethod(item, 'start', 5)' makes one: the arguments as
  Qt is handed them, and the place for what the function gives. It serves
  'QMetaObject.invokeMethod', 'QMetaObject.newInstance',
  'QMetaMethod.invoke' and 'QMetaMethod.invokeOnGadget'.

  Which function it is
  --------------------

  In C++ the types of the arguments pick the function: 'invokeMethod(spin,
  "setValue", 5)' finds 'setValue(int)' as 5 is an 'int', and finds
  nothing for a 5 of another type. A number of Python has no type of C++,
  so it goes the other way here: each function of that name taking as many
  arguments is asked what it takes, and each argument is made that, as a
  cute function naming the type would take it. An int goes to an 'int', a
  'qlonglong' or a 'double' that can hold it; a member of an enumerating
  class to that class; a QObject to a pointer to its class or to one it is
  built on; None to any pointer; a list, a tuple or a dict to the list or
  the map asked for; and everything to a QVariant, which is what a function
  written in QML takes. Text is never read as a number, and a number never
  made text.

  Where more than one function takes the arguments, the one that fits best
  is called: of the very types first, a QVariant last, and of two alike the
  first that Qt looks at, the class of the object before those it is built
  on. Where none does, Qt is handed the arguments by their own types and
  says so itself: it writes a warning naming the functions there are, and
  gives False.

  What the function gives
  -----------------------

  Nothing is kept of it, unless a place is named with 'qReturnArg'.

  What an object has beyond its cute class
  ----------------------------------------

  'findOn' gives what the C++ object has under a name in the classes its
  cute class does not stand for: those QML makes for an object it writes
  into, and those of C++ cutienator has no cute class of, as the Button of
  Qt Quick Controls. 'QObject.__getattr__' asks it: 'item.start()' calls a
  function, 'item.told.connect(f)' hears a signal, 'item.count' reads a
  property, and 'setOn' sets one for 'QObject.__setattr__'. Such a function
  gives its value itself, as Python has it, and raises TypeError where it
  does not take the arguments.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The most arguments a function called by its name may take: the rituals
  #  are written for that many ('MostArguments' of cute_named_calls.cpp).
  __most_arguments__ = 20
  #  The functions 'findOn' gives, each made once for a name and the forms
  #  it has: two reads of 'item.start' are the same method then, which
  #  'disconnect' finds the connection by.
  __named_functions__ = dict()  # type: Dict[tuple, Any]
  #  The classes of C++ each class of Python stands for, as the ritual
  #  takes them; see '_knownTo'.
  __known_names__ = weakref.WeakKeyDictionary()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def readRest(rest: tuple) -> Tuple[int, Any, tuple]:
    """
    Reads what follows the name of the function in order, as C++ picks the
    template: a Qt.ConnectionType first, if one is given, then a
    QMetaMethodReturnArgument, if one is given, then the arguments.

    Parameters
    ----------

    rest : tuple
      What the program wrote.

    Returns
    -------

    Tuple[int, Any, tuple]
      The number of the connection type, that of 'AutoConnection' where
      none is given; the QMetaMethodReturnArgument, or None; and the
      arguments.
    """
    from ..QtCore import QMetaMethodReturnArgument, Qt
    left = [*rest]
    number = Qt.ConnectionType.AutoConnection.value
    if left and isinstance(left[0], Qt.ConnectionType):
      number = left.pop(0).value
    place = None
    if left and isinstance(left[0], QMetaMethodReturnArgument):
      place = left.pop(0)
    return number, place, (*left,)

  @staticmethod
  def fillUp(rest: tuple) -> Optional[tuple]:
    """
    Gives what follows the name of the function with as many empty
    QGenericArgument behind it as Qt's older functions take, ten in all,
    which C++ fills in by itself; None where no QGenericArgument is among
    it, and Qt's templates are to be called.

    Raises
    ------

    TypeError
      A QGenericArgument stands beside a value of another type, or there
      are more than ten: the C++ compiler refuses both.
    """
    from ..QtCore import QGenericArgument, QGenericReturnArgument
    old = [each for each in rest if isinstance(each, QGenericArgument)]
    if not old:
      return None
    count = sum(not isinstance(each, QGenericReturnArgument) for each in old)
    if count >= 10:
      infoSpec = """A QGenericArgument belongs to Qt's older functions,
      which take ten of them at most, and no value of another type beside
      them. Hand over the values themselves."""
      raise TypeError(' '.join(infoSpec.split()))
    return (*rest, *(QGenericArgument() for _ in range(10 - count)))

  @staticmethod
  def findMethods(meta: Any, name: str, count: int, room: int = 8) -> list:
    """
    Gives the methods of a name taking as many arguments, each a
    QMetaMethod, in the order Qt looks at them: those of the class of the
    object, then those of each class it is built on.

    Parameters
    ----------

    meta : Any
      The cute QMetaObject of the object.

    name : str
      The name of the function.

    count : int
      How many arguments it takes.

    room : int
      How many C++ may write. Where there are more it is asked again with
      room for all.
    """
    numbers = (ctypes.c_int * room)()
    found = meta.uglySide.call(
        'ritual_cute_meta_object_methods_named', name.encode(), count,
        ctypes.addressof(numbers), room)
    if found > room:
      return NamedCall.findMethods(meta, name, count, found)
    return [meta.method(number) for number in numbers[:found]]

  @staticmethod
  def findOn(target: Any, name: str) -> Tuple[Any, ...]:
    """
    Gives what the C++ object of a QObject has under a name beyond its cute
    class, in a tuple: the Signal of a signal, a method calling a public
    function, or the value of a property, as Python has it. An empty tuple
    where it has none, or there is no C++ object to ask, as before
    'super().__init__()' has run.

    Parameters
    ----------

    target : Any
      The cute QObject.

    name : str
      The name.

    Raises
    ------

    AttributeError
      Qt has removed the C++ object, and what it had with it.

    TypeError
      Python cannot take a value of the type of the property yet.
    """
    ugly = target.__ugly_side__
    if ugly is None:
      return ()
    if ugly.isGone():
      infoSpec = """'%s' object has no attribute '%s'. Qt has removed the
      C++ object it stood for, and what QML wrote into that went with
      it."""
      info = infoSpec % (type(target).__name__, name)
      raise AttributeError(' '.join(info.split()))
    meta = target.metaObject()
    found = NamedCall._askBeyond(target, meta, name)
    if not found:
      return ()
    if found[0] == 'p':
      held = meta.property(int(found[2:]))
      return (NamedCall._readProperty(target, held),)
    if found.startswith('s\t') or '\ns\t' in found:
      return (Signal.foundOn(target, name),)
    function = NamedCall._functionOf(name, found)
    return () if function is None else (MethodType(function, target),)

  @staticmethod
  def _knownTo(cls: type) -> bytes:
    """Gives the names of the classes of C++ a class of Python stands for,
    its own and those it is built on, a line break around each."""
    known = NamedCall.__known_names__.get(cls, None)
    if known is None:
      names = [vars(each).get('__qt_class__', None) for each in cls.__mro__]
      known = ('\n%s\n' % '\n'.join(
          name for name in names if isinstance(name, str))).encode()
      NamedCall.__known_names__[cls] = known
    return known

  @staticmethod
  def _askBeyond(target: Any, meta: Any, name: str) -> str:
    """Gives what the meta-object of a QObject has under a name beyond its
    cute class, in one question: a line for each method, or 'p' and the
    number of a property; see 'ritual_cute_meta_object_beyond'."""
    return meta.uglySide.call(
        'ritual_cute_meta_object_beyond', NamedCall._knownTo(type(target)),
        name.encode())

  @staticmethod
  def _readProperty(target: Any, held: Any) -> Any:
    """Gives the value of a property of a QObject, a QMetaProperty, as
    Python has it."""
    box = held.read(target)
    try:
      return NamedCall.giveAsAsked(box, object)
    except TypeError as typeError:
      infoSpec = """Python cannot take the property '%s' yet, a '%s'."""
      info = infoSpec % (held.name(), held.typeName())
      raise TypeError(info) from typeError

  @staticmethod
  def setOn(target: Any, name: str, value: Any) -> bool:
    """
    Sets a property the C++ object of a QObject has beyond its cute class,
    and says whether there is one. Objects of a class of a program are
    asked only where QML made them: nothing else writes a property into
    one.

    Parameters
    ----------

    target : Any
      The cute QObject.

    name : str
      The name.

    value : Any
      The value, made the type of the property, as an argument is.

    Raises
    ------

    AttributeError
      The property is read only.

    TypeError
      The property takes no such value.
    """
    cls, ugly = type(target), target.__ugly_side__
    if ugly is None or name in vars(target) or ugly.isGone():
      return False
    if '__qt_class__' not in vars(cls) and not target.__made_by_qml__:
      return False
    if any(name in vars(each) for each in cls.__mro__):
      return False
    meta = target.metaObject()
    found = NamedCall._askBeyond(target, meta, name)
    if not found or found[0] != 'p':
      return False
    held = meta.property(int(found[2:]))
    if not held.isWritable():
      infoSpec = """The property '%s' of %r is read only."""
      raise AttributeError(infoSpec % (name, target))
    box = NamedCall._boxFor(value, held.typeId())
    if box is None or not held.write(target, box):
      infoSpec = """The property '%s' is a '%s', which %r is not."""
      raise TypeError(infoSpec % (name, held.typeName(), value))
    return True

  @staticmethod
  def _boxFor(value: Any, typeId: int) -> Any:
    """Gives a new QVariant of a type of Qt holding a value of Python, made
    that type as an argument is; None where it is none."""
    from ..QtCore import QVariant
    fitted = NamedCall._fitTyped(
        value, NamedCall._ownVariant(value), typeId)
    if fitted is None:
      return None
    _, _, address, held = fitted[1]
    if typeId == QVARIANT:
      return held
    return QVariant._cuteOwning(Rituals.callFrom(
        'QtCore', 'ritual_cute_variant_of', typeId, address))

  @staticmethod
  def _functionOf(name: str, found: str) -> Optional[FunctionType]:
    """
    Gives the function calling the methods of a name on the object it is
    read from, the same for the same answer of '_askBeyond'; None where none
    of them is public. Its signature has the names Qt knows of the
    parameters, those a shorter form leaves out with a default, so that a
    signal connected to it hands over as many as it takes.
    """
    key = (name, found)
    if key in NamedCall.__named_functions__:
      return NamedCall.__named_functions__[key]
    lines = [line.split('\t') for line in found.splitlines()]
    public = [line for line in lines if line[0] == 'f']
    if not public:
      return NamedCall.__named_functions__.setdefault(key, None)
    hidden = len(public) < len(lines)

    def called(self: Any, *args: Any) -> Any:
      """Calls the function."""
      return NamedCall.callOn(self, name, args, hidden)

    counts = [int(line[1]) for line in public]
    words = public[counts.index(max(counts))][3].split(',')
    kinds = inspect.Parameter
    parameters = [kinds('self', kinds.POSITIONAL_ONLY)]
    taken = {'self'}
    for at in range(max(counts)):
      word = words[at] if at < len(words) else ''
      if not word.isidentifier() or keyword.iskeyword(word) or (
          word in taken):
        word = 'value%d' % (at + 1)
      taken.add(word)
      default = kinds.empty if at < min(counts) else None
      parameters.append(
          kinds(word, kinds.POSITIONAL_ONLY, default=default))
    called.__signature__ = inspect.Signature(parameters)
    called.__name__ = name
    called.__qualname__ = name
    called.__doc__ = """Calls '%s' of the C++ object, which its cute class
    does not know: QML wrote it, or a class of C++ with no cute class of its
    own. Gives what it gives, as Python has it.""" % (
        "', '".join(line[2] for line in public))
    called.__named_call__ = True
    #  Of two threads asking at once, both get the first one's.
    return NamedCall.__named_functions__.setdefault(key, called)

  @staticmethod
  def _refuse(target: Any, name: str, args: tuple) -> TypeError:
    """Gives the exception saying that no form of a function or a signal
    of an object takes the arguments."""
    infoSpec = """No form of '%s' takes %s. Its forms: %s."""
    shown = ', '.join(type(arg).__name__ for arg in args) or 'nothing'
    lines = NamedCall._askBeyond(
        target, target.metaObject(), name).splitlines()
    forms = '; '.join(line.split('\t')[2] for line in lines)
    return TypeError(infoSpec % (name, shown, forms))

  @staticmethod
  def callOn(
      target: Any,
      name: str,
      args: tuple,
      hidden: bool = False,
  ) -> Any:
    """
    Calls a function of a QObject by its name, at once and in this thread,
    as a cute function calls Qt's, and gives what it gives, as Python has
    it: None for one that gives nothing.

    Parameters
    ----------

    target : Any
      The cute QObject.

    name : str
      The name.

    args : tuple
      The arguments, each made what the function asks for.

    hidden : bool
      Whether the name has forms that are not public as well, which are
      left out.

    Raises
    ------

    TypeError
      No form of the function takes the arguments; or Python cannot take
      what it gives yet, and it is not called.
    """
    from ..QtCore import QMetaMethod, Qt
    methods = NamedCall.findMethods(target.metaObject(), name, len(args))
    if hidden:
      public = QMetaMethod.Access.Public
      methods = [each for each in methods if each.access() is public]
    call = NamedCall.choose(methods, args)
    method = call.__called_method__
    if method is None:
      raise NamedCall._refuse(target, name, args)
    silent = method.returnType() == VOID
    if not silent:
      call.askFor(object)
    given = call.finish(call.run(
        'ritual_cute_invoke_method', method._addressAs('QMetaMethod'),
        target._addressAs('QObject'),
        Qt.ConnectionType.DirectConnection.value))
    return None if silent else given[1]

  @staticmethod
  def emitOn(target: Any, name: str, args: tuple) -> None:
    """
    Emits a signal of a QObject by its name, as 'callOn' calls a function.

    Raises
    ------

    TypeError
      No form of the signal takes the arguments.
    """
    from ..QtCore import Qt
    call = NamedCall.choose(NamedCall.findMethods(
        target.metaObject(), name, len(args)), args)
    method = call.__called_method__
    if method is None:
      raise NamedCall._refuse(target, name, args)
    call.run(
        'ritual_cute_invoke_method', method._addressAs('QMetaMethod'),
        target._addressAs('QObject'),
        Qt.ConnectionType.DirectConnection.value)

  @staticmethod
  def isNamed(function: Any) -> bool:
    """Says whether a function is one 'findOn' gave."""
    return getattr(function, '__named_call__', False) is True

  @staticmethod
  def typesOf(method: Any) -> tuple:
    """Gives the types of Python the arguments of a signal found by its
    name are handed to a function as: Python's own where it has one, and
    'object' where the type of C++ says no more, as that of a 'var' of
    QML."""
    from typing import List
    own = {QVARIANT: object, QVARIANTLIST: list, QVARIANTMAP: dict,
           QSTRINGLIST: List[str], QBYTEARRAY: bytes}
    found = []
    for index in range(method.parameterCount()):
      typeId = method.parameterType(index)
      flags, name = Signal._askMetaType(typeId)
      given = own.get(typeId, None)
      if given is None and flags & ENUMERATION:
        given = CuteValue._memberClassOf(typeId, name)
      if given is None:
        try:
          given = Signal._findArgumentType(method, index)
        except TypeError:
          given = object
      found.append(given)
    return (*found,)

  @staticmethod
  def makeReader(typeId: int) -> Callable[[int, int], Any]:
    """Gives the function reading an argument of any type Qt hands over,
    as Python has it: a copy of it in a QVariant, read as what a function
    gives is."""
    from ..QtCore import QVariant

    def read(args: int, index: int) -> Any:
      """Reads the argument at a place."""
      address = Signal._argumentAt(args, index)
      if typeId == QVARIANT:
        box = QVariant._cuteOwning(Rituals.callFrom(
            'QtCore', 'ritual_cute_slot_copy', args, index, typeId))
      else:
        box = QVariant._cuteOwning(Rituals.callFrom(
            'QtCore', 'ritual_cute_variant_of', typeId, address))
      return NamedCall.giveAsAsked(box, object)

    return read

  @staticmethod
  def _cellAt(typeId: int, held: Any) -> Cell:
    """Gives the cell of a number or an address 'ctypes' holds."""
    return typeId, None, ctypes.addressof(held), held

  @staticmethod
  def _cellOf(box: Any) -> Cell:
    """Gives the cell of what a QVariant holds."""
    return box.typeId(), None, box.constData(), box

  @staticmethod
  def _ownVariant(arg: Any) -> Any:
    """Gives a new QVariant of an argument, as 'QVariant.fromValue' makes
    one, or the exception saying that Qt has none of it."""
    from ..QtCore import QVariant
    try:
      return QVariant._ofQt(arg)
    except (TypeError, ValueError, OverflowError) as exception:
      return exception

  @staticmethod
  def _countSteps(arg: Any, typeId: int) -> Optional[int]:
    """Gives how many classes lie between the class of a QObject and the
    one a pointer of a type is to, 0 where it is that class, or None where
    the object is none of that class."""
    from ..QtCore import QMetaObject, QMetaType, QObject
    meta = arg.metaObject()
    if typeId == QOBJECT_STAR:
      wanted = QMetaObject.staticMetaObject(QObject)
    else:
      wanted = QMetaType(typeId).metaObject()
    if wanted is None or not meta.inherits(wanted):
      return None
    steps, name = 0, wanted.className()
    while meta is not None and meta.className() != name:
      meta, steps = meta.superClass(), steps + 1
    return steps

  @staticmethod
  def _findClass(name: str) -> Optional[type]:
    """Gives the cute class of a name of C++ the packages in use have, one
    inside another class too, as 'QMediaFormat::FileFormat'; or None."""
    first, *inner = name.split('::')
    found = Signal._findNamedClass(first)
    for word in inner:
      found = getattr(found, word, None)
    return found if isinstance(found, type) else None

  @staticmethod
  def _findListClass(typeId: int) -> Optional[type]:
    """Gives the cute class of a list of one type of Qt, as
    '_findValueClass', or None for any other type."""
    if not Signal._askMetaType(typeId)[1].startswith('QList<'):
      return None
    return NamedCall._findValueClass(typeId)

  @staticmethod
  def _findValueClass(typeId: int) -> Optional[type]:
    """Gives the cute class of a type of Qt that is a value: one of the
    packages in use by its name, or the list of one, as 'QList[QPoint]' of
    'QList<QPoint>' and 'QList[QPieSlice]' of 'QList<QPieSlice*>'. None
    where Python has none."""
    from ..QtCore import QList
    name = Signal._askMetaType(typeId)[1]
    if not name.startswith('QList<'):
      return NamedCall._findClass(name)
    inside = name[len('QList<'):-1].rstrip('* ')
    held = inside
    if inside not in SIZED:
      held = float if inside == 'double' else NamedCall._findClass(inside)
    if held is None:
      return None
    try:
      return QList[held]
    except (TypeError, KeyError, LookupError):
      return None

  @staticmethod
  def _isAnything(asked: Any) -> bool:
    """Says whether a type names any value, as 'object' and 'Any' do."""
    kind = CuteValue.findKind(asked)
    return kind is not None and kind[0] == 'QVariant'

  @staticmethod
  def _takenAs(cls: type, arg: Any) -> Any:
    """Gives an argument as a value of a cute class, as a cute function
    naming the class takes it: one of that class as it is, Python's bytes
    as a QByteArray, a list of Python as a QList, and what C++ makes one of
    by itself. None where it is none."""
    arg = BytesLike.fit(cls, arg)
    if isinstance(arg, cls):
      return arg
    if CuteSpace._isImplicitSource(
        arg, cls.__dict__.get('__implicit_from__', ())):
      return cls(arg)
    try:
      return typeCast(cls, [*arg] if isinstance(arg, tuple) else arg)
    except (TypeError, ValueError):
      convert = getattr(cls, '__convert_as__', None)
      made = NotImplemented if convert is None else convert(arg)
      return None if made is NotImplemented else made

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CLASS METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _fitNumber(cls, arg: Any, typeId: int) -> Optional[Fit]:
    """Gives an argument as a number of C++, or None where it is no number,
    or one that type cannot hold."""
    shape = NUMBERS[typeId]
    if shape is ctypes.c_bool:
      kind = bool
    else:
      kind = float if shape in (ctypes.c_double, ctypes.c_float) else int
    number = arg
    if kind is int and isinstance(arg, (CuteNum, CuteFlags)):
      #  As in C++, and as every cute function asking for an int takes it.
      number = arg.value
    try:
      taken = typeCast(kind, number)
    except (TypeError, ValueError, OverflowError):
      return None
    written = shape(taken)
    if kind is float:
      if math.isinf(written.value) and not math.isinf(taken):
        return None
    elif written.value != taken:
      return None
    alike = isinstance(arg, kind) and (
        kind is bool or not isinstance(arg, bool))
    return ALIKE if alike else MADE, cls._cellAt(typeId, written)

  @classmethod
  def _fitMember(cls, arg: Any, typeId: int) -> Optional[Fit]:
    """Gives an argument as the number of a member of an enumerating class,
    or None where it is none of it."""
    from ..QtCore import QMetaType
    flags, name = Signal._askMetaType(typeId)
    shape = Signal._enumNumber(QMetaType(typeId).sizeOf(), flags)
    members = CuteValue._memberClassOf(typeId, name)
    if shape is None or isinstance(arg, (bool, float)):
      return None
    if members is None:
      if not isinstance(arg, int):
        return None
      return MADE, cls._cellAt(typeId, shape(arg))
    try:
      taken = typeCast(members, arg)
    except (TypeError, ValueError):
      return None
    alike = isinstance(arg, (CuteNum, CuteFlags))
    return ALIKE if alike else MADE, cls._cellAt(
        typeId, shape(taken.value))

  @classmethod
  def _fitPointer(cls, arg: Any, typeId: int, flags: int) -> Optional[Fit]:
    """Gives an argument as the address of an object, of no object for
    None, or None where it is no object of that class."""
    from ..QtCore import QObject
    nothing = ALIKE, cls._cellAt(typeId, ctypes.c_void_p(None))
    if typeId == VOID_STAR:
      if arg is None:
        return nothing
      if isinstance(arg, bool) or not isinstance(arg, int):
        return None
      return ALIKE, cls._cellAt(typeId, ctypes.c_void_p(arg))
    if typeId == QOBJECT_STAR or flags & POINTER_TO_QOBJECT:
      if arg is None:
        return nothing
      if not isinstance(arg, QObject):
        return None
      steps = cls._countSteps(arg, typeId)
      if steps is None:
        return None
      held = ctypes.c_void_p(arg._addressAs('QObject'))
      return min(steps, ALIKE), cls._cellAt(typeId, held)
    try:
      pointed = Signal._findPythonType(typeId)
    except TypeError:
      #  None neither: the 'QQmlV4FunctionPtr' of 'append' of a ListModel is
      #  what QML alone makes, and is read without a look (2026-12-25).
      return None
    if arg is None:
      return nothing
    if not isinstance(arg, pointed):
      return None
    held = ctypes.c_void_p(arg._addressAs(pointed.__qt_class__))
    return EXACT, cls._cellAt(typeId, held)

  @classmethod
  def _fitUntyped(cls, arg: Any, method: Any, index: int) -> Optional[Fit]:
    """Gives an argument for a type Qt has no number of, which it tells by
    its name: a plain reference, for the function to change, as the
    'QSqlRecord&' of 'beforeInsert', or the address of an object of a class
    Qt's header only names. None for every other, as for a value of such a
    class: Qt has its number from the moment '_ownVariant' made a QVariant of
    the argument."""
    untyped = Signal._findUntyped(method, index, 0)
    if untyped is None:
      return None
    name = method.parameterTypeName(index).data()
    if arg is None:
      if not untyped.endswith('*'):
        return None
      held = ctypes.c_void_p(None)
      return ALIKE, (0, name, ctypes.addressof(held), held)
    pointed = Signal._findNamedClass(untyped[:-1])
    if pointed is None or not isinstance(arg, pointed):
      return None
    address = arg._addressAs(pointed.__qt_class__)
    if untyped.endswith('&'):
      return EXACT, (0, name, address, arg)
    held = ctypes.c_void_p(address)
    return EXACT, (0, name, ctypes.addressof(held), (held, arg))

  @classmethod
  def _fitVariant(cls, arg: Any, own: Any) -> Optional[Fit]:
    """Gives an argument as a QVariant: one as it is, an empty one for
    None, and one of any other value Qt has a QVariant of."""
    from ..QtCore import QVariant
    if isinstance(arg, QVariant):
      return EXACT, (QVARIANT, None, arg._addressAs('QVariant'), arg)
    box = QVariant() if arg is None else own
    if isinstance(box, Exception):
      return None
    return ANYTHING, (QVARIANT, None, box._addressAs('QVariant'), box)

  @classmethod
  def _fitList(cls, arg: Any, typeId: int) -> Any:
    """Gives a list, a tuple or a dict of Python as the list or map of
    QVariant a function asks for, or None."""
    from ..QtCore import QHash, QVariant
    if typeId == QVARIANTLIST and isinstance(arg, (list, tuple)):
      return CuteValue.findKind(list)[3](arg)
    if not isinstance(arg, dict):
      return None
    if typeId == QVARIANTMAP:
      return CuteValue.findKind(dict)[3](arg)
    if typeId == QVARIANTHASH:
      return QHash[str, QVariant]({
          CuteValue._keyOf(key): CuteValue._insideOf(each)
          for key, each in arg.items()})
    return None

  @classmethod
  def _fit(cls, arg: Any, own: Any, method: Any, index: int) -> Optional[
      Fit]:
    """
    Gives an argument as one a method takes: how far it is from it, and its
    cell; None where it is none.

    Parameters
    ----------

    arg : Any
      The argument.

    own : Any
      What '_ownVariant' gives for it.

    method : Any
      The QMetaMethod.

    index : int
      The place of the argument.
    """
    typeId = method.parameterType(index)
    if not typeId:
      return cls._fitUntyped(arg, method, index)
    return cls._fitTyped(arg, own, typeId)

  @classmethod
  def _fitTyped(cls, arg: Any, own: Any, typeId: int) -> Optional[Fit]:
    """Gives a value as one of a type of Qt, as '_fit' gives an argument;
    'own' is what '_ownVariant' gives for it."""
    from ..QtCore import QVariant
    if typeId == QVARIANT:
      return cls._fitVariant(arg, own)
    if isinstance(arg, QVariant):
      return None
    flags = Signal._askMetaType(typeId)[0]
    if flags & (IS_POINTER | POINTER_TO_QOBJECT) or (
        typeId in (QOBJECT_STAR, VOID_STAR)):
      return cls._fitPointer(arg, typeId, flags)
    if isinstance(own, QVariant) and own.typeId() == typeId:
      return EXACT, cls._cellOf(own)
    if typeId in NUMBERS:
      return cls._fitNumber(arg, typeId)
    if flags & ENUMERATION:
      return cls._fitMember(arg, typeId)
    if typeId == QSTRING or arg is None:
      return None
    taken = cls._fitList(arg, typeId)
    if taken is None:
      wanted = cls._findValueClass(typeId)
      if wanted is None:
        return None
      taken = cls._takenAs(wanted, arg)
    if taken is None:
      return None
    box = cls._ownVariant(taken)
    if isinstance(box, Exception) or box.typeId() != typeId:
      return None
    return MADE, cls._cellOf(box)

  @classmethod
  def choose(cls, methods: list, args: tuple) -> NamedCall:
    """
    Gives the call of the method that takes the arguments best; see the
    class. Where none does, the call hands over each argument by its own
    type, for Qt to say that there is no such function.

    Parameters
    ----------

    methods : list
      The methods, each a QMetaMethod taking as many arguments as there
      are.

    args : tuple
      The arguments.

    Raises
    ------

    TypeError
      There are more arguments than a function called by its name may take
      here; or no method takes them, and Qt has no type of one of them.
    """
    if len(args) > cls.__most_arguments__:
      infoSpec = """A function called by its name is handed %d arguments at
      most here, not %d."""
      info = infoSpec % (cls.__most_arguments__, len(args))
      raise TypeError(' '.join(info.split()))
    own = [cls._ownVariant(arg) for arg in args]
    nearest, chosen, found = None, None, []
    for method in methods:
      cells, distance = [], 0
      for index, arg in enumerate(args):
        fitted = cls._fit(arg, own[index], method, index)
        if fitted is None:
          break
        distance += fitted[0]
        cells.append(fitted[1])
      else:
        if nearest is None or distance < nearest:
          nearest, chosen, found = distance, method, cells
        if not distance:
          break
    if chosen is None:
      found = [cls._cellByItself(arg, box) for arg, box in zip(args, own)]
    return cls(chosen, found)

  @classmethod
  def _cellByItself(cls, arg: Any, own: Any) -> Cell:
    """Gives an argument by its own type, as C++ hands it over where no
    method is asked: a QVariant as a QVariant, None as C++'s 'nullptr'."""
    from ..QtCore import QVariant
    if arg is None:
      return cls._cellAt(NULLPTR, ctypes.c_void_p(None))
    if isinstance(own, Exception):
      raise own
    if isinstance(arg, QVariant):
      return QVARIANT, None, arg._addressAs('QVariant'), arg
    return cls._cellOf(own)

  @classmethod
  def _mayGive(cls, method: Any, asked: Any) -> bool:
    """
    Says whether what a method gives may be of the type 'qReturnArg' was
    handed. A function of QML says no type: it gives a QVariant of
    anything.

    Raises
    ------

    TypeError
      Python cannot take a value of the type the method gives yet.
    """
    from ..QtCore import QObject
    typeId = method.returnType()
    if typeId == QVARIANT:
      return True
    if typeId in (0, VOID):
      return False
    base = CuteValue.baseOf(asked)
    name = Signal._askMetaType(typeId)[1]
    try:
      given = Signal._findPythonType(typeId)
    except TypeError as typeError:
      given = cls._findValueClass(typeId)
      if given is None:
        infoSpec = """Python cannot take the '%s' that '%s' gives yet."""
        shown = method.methodSignature().data().decode()
        raise TypeError(infoSpec % (name, shown)) from typeError
    if base is given or cls._isAnything(asked):
      return True
    if base is bytes:
      return name == 'QByteArray'
    if base in (list, tuple):
      return name in ('QVariantList', 'QStringList') or (
          name.startswith('QList<'))
    if base is dict:
      return name in ('QVariantMap', 'QVariantHash')
    if base in (bool, str):
      return given is base
    if base is float:
      return given in (int, float)
    if base is int or issubclass(base, (CuteNumber, CuteNum, CuteFlags)):
      return given is int
    if given in (bool, int, float, str, tuple):
      return False
    if issubclass(base, QObject):
      return issubclass(given, base) or issubclass(base, given)
    return issubclass(given, base)

  @classmethod
  def makePlace(cls, asked: Any, typeId: Optional[int] = None) -> Cell:
    """
    Gives a new place C++ writes a value into, as a cell: the value in a
    new QVariant, or that QVariant itself where a QVariant is wanted. The
    QVariant is what holds it.

    Parameters
    ----------

    asked : Any
      The type 'qReturnArg' was handed.

    typeId : Optional[int]
      The number of the type of C++ the place is of; None, as left out,
      for the one a value of the type asked for is handed over as.

    Raises
    ------

    TypeError
      Qt makes no empty value of the type, for a function to write into.
    """
    from ..QtCore import QMetaType, QVariant
    if typeId is None:
      name = Signal._typeNameOf(asked)
      typeId = QMetaType.type(name)
      if not typeId:
        kind = CuteValue.findKind(asked)
        typeId = QMetaType.fromType(asked if kind is None else kind[1]).id()
    if typeId == QVARIANT:
      box = QVariant()
      return QVARIANT, None, box._addressAs('QVariant'), box
    box = QVariant(QMetaType(typeId))
    address = box.data()
    if box.typeId() != typeId or not address:
      #  The QVariant holds nothing then: C++ would write into no object.
      infoSpec = """Qt makes no empty '%s' for a function to put what it
      gives into; hand 'qReturnArg' an object of it instead."""
      info = infoSpec % Signal._askMetaType(typeId)[1]
      raise TypeError(' '.join(info.split()))
    return typeId, None, address, box

  @staticmethod
  def listAsAsked(given: Any, asked: Any) -> Any:
    """
    Gives a QVariant of the list a function of a program gave, as the list of
    Qt 'qReturnArg' was handed: 'List[int]', 'QList[QPoint]'. Qt makes none
    of the QVariantList a list of Python is otherwise. An empty QVariant for
    anything else.

    Written by hand on 2026-12-25 (the ledger's P307).

    Parameters
    ----------

    given : Any
      What the function gave.

    asked : Any
      The type 'qReturnArg' was handed, or None.

    Raises
    ------

    TypeError, ValueError
      One of the items is none the list holds.
    """
    from ..QtCore import QVariant
    if asked is None or not isinstance(given, (list, tuple)):
      return QVariant()
    kind = CuteValue.findKind(asked)
    convert = getattr(asked, '__convert_as__', None) if kind is None else (
        kind[3])
    made = NotImplemented if convert is None else convert(given)
    return QVariant() if made is NotImplemented else QVariant._ofQt(made)

  @classmethod
  def giveAsAsked(cls, box: Any, asked: Any) -> Any:
    """
    Gives what a function put into a QVariant as a value of the type
    'qReturnArg' was handed.

    Parameters
    ----------

    box : Any
      The QVariant.

    asked : Any
      The type: 'object' for the value as Python has it, whatever it is.

    Raises
    ------

    TypeError
      The function, which was called, gave something else. One written in
      QML may give anything.
    """
    from ..QtCore import QObject, QVariant
    if asked is QVariant:
      return box
    base = CuteValue.baseOf(asked)
    listed = cls._findListClass(box.typeId())
    value = box.value()
    if listed is not None and base is not listed:
      value = [*value]
    if getattr(type(value), '__qt_class__', None) == 'QJSValue' and (
        base is not type(value)):
      #  A list or an object JavaScript made.
      value = value.toVariant().value()
    if cls._isAnything(asked):
      return value
    cause = None
    try:
      if value is None:
        if issubclass(base, QObject):
          return None
      elif issubclass(base, CuteNumber) and isinstance(value, int):
        return base(value)
      elif base in (int, float) and isinstance(value, (CuteNum, CuteFlags)):
        return base(value.value)
      elif base is tuple and isinstance(value, list):
        return (*value,)
      elif type(value) is not base and isinstance(
          getattr(base, '__qt_class__', None), str):
        return value if isinstance(value, base) else box.value(base)
      elif CuteValue.fits(value, asked):
        return typeCast(base, value)
      elif base in (int, float) and not isinstance(value, str):
        return typeCast(base, value)
      elif issubclass(base, (CuteNum, CuteFlags)):
        return typeCast(base, value)
    except (TypeError, ValueError) as exception:
      cause = exception
    infoSpec = """The function was called and gave %r, where a '%s' was
    asked for."""
    info = infoSpec % (value, getattr(asked, '__name__', asked))
    raise TypeError(' '.join(info.split())) from cause

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, method: Any, cells: List[Cell]) -> None:
    """Takes the method the call is of, or None where no method takes the
    arguments, and the cell of each argument."""
    self.__called_method__ = method
    self.__value_cells__ = [(0, None, None, None), *cells]
    self.__asked_type__ = None
    self.__given_box__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def takePlace(self, place: Any) -> None:
    """
    Takes the place for what the function gives: what 'qReturnArg' made, or
    None for none. Where it was handed a type, the place is a new value of
    the very type the function gives, if that may be the type asked for,
    and is handed back by 'finish'. Where it may not, the place is one of
    the type asked for, and Qt refuses the call, as in C++.

    Parameters
    ----------

    place : Any
      The QMetaMethodReturnArgument, or None.
    """
    from ..QtCore import QMetaType
    if place is None:
      return
    asked = place.__asked_type__
    if asked is None:
      if place.data:
        name = place.name or ''
        self.__value_cells__[0] = (
            QMetaType.type(name), name.encode(), place.data, place)
      return
    self.askFor(asked)

  def askFor(self, asked: Any) -> None:
    """Makes a place for what the function gives, as a value of a type; see
    'takePlace'."""
    method = self.__called_method__
    typeId = None
    if method is not None and self._mayGive(method, asked):
      typeId = method.returnType()
    self.__asked_type__ = asked
    self.__value_cells__[0] = cell = self.makePlace(asked, typeId)
    self.__given_box__ = cell[3]

  def run(self, ritualName: str, *args: Any) -> Any:
    """
    Runs one of the rituals of cute_named_calls.cpp, with the rows of the
    call behind what it is handed. What the function raises, where it is
    one of Python, is raised here.

    Parameters
    ----------

    ritualName : str
      The ritual.

    *args : Any
      What the ritual takes before the rows.
    """
    cells = self.__value_cells__
    count = len(cells)
    types = (ctypes.c_int * count)(*(cell[0] for cell in cells))
    names = (ctypes.c_char_p * count)(*(cell[1] for cell in cells))
    places = (ctypes.c_void_p * count)(*(cell[2] for cell in cells))
    return Rituals.callFrom(
        'QtCore', ritualName, *args, count - 1, ctypes.addressof(types),
        ctypes.addressof(names), ctypes.addressof(places))

  def finish(self, done: bool) -> Any:
    """Gives what the cute function gives back: whether Qt made the call,
    and, where 'qReturnArg' was handed a type, a tuple of that and of what
    the function gave, which is None where Qt made no call."""
    if self.__asked_type__ is None:
      return done
    if not done:
      return False, None
    return True, self.giveAsAsked(self.__given_box__, self.__asked_type__)
