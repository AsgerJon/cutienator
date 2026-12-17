"""NamedCall is one call of a function of C++ that Qt finds by its name."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import math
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
  from typing import Any, List, Optional, Tuple

  #  One value as Qt is handed it: the number QMetaType has for its type,
  #  the name of the type where Qt has no number, where the value is, and
  #  what holds it there.
  Cell = Tuple[int, Optional[bytes], Optional[int], Any]
  #  How far a value is from what a function asks for, and its cell.
  Fit = Tuple[int, Cell]

#  QMetaType's numbers of the types looked at by number here.
BOOL, VOID, QVARIANT, NULLPTR = 1, 43, 41, 51
QVARIANTMAP, QVARIANTLIST, QVARIANTHASH = 8, 9, 28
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
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The most arguments a function called by its name may take: the rituals
  #  are written for that many ('MostArguments' of cute_named_calls.cpp).
  __most_arguments__ = 20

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
      return QVariant.fromValue(arg)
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
      return None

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
    if arg is None:
      return ALIKE, cls._cellAt(typeId, ctypes.c_void_p(None))
    if typeId == VOID_STAR:
      if isinstance(arg, bool) or not isinstance(arg, int):
        return None
      return ALIKE, cls._cellAt(typeId, ctypes.c_void_p(arg))
    if typeId == QOBJECT_STAR or flags & POINTER_TO_QOBJECT:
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
      return None
    if not isinstance(arg, pointed):
      return None
    held = ctypes.c_void_p(arg._addressAs(pointed.__qt_class__))
    return EXACT, cls._cellAt(typeId, held)

  @classmethod
  def _fitUntyped(cls, arg: Any, method: Any, index: int) -> Optional[Fit]:
    """Gives an argument for a type Qt has no number of, which it tells by
    its name: a plain reference, for the function to change, as the
    'QSqlRecord&' of 'beforeInsert', or a value or the address of an object
    of a class Qt's header only names. None for every other."""
    untyped = Signal._findUntyped(method, index, 0)
    name = method.parameterTypeName(index).data()
    if untyped is None:
      valued = NamedCall._findClass(name.decode())
      if valued is None or not isinstance(arg, valued):
        return None
      return EXACT, (0, name, arg._addressAs(valued.__qt_class__), arg)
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
    from ..QtCore import QVariant
    typeId = method.parameterType(index)
    if not typeId:
      return cls._fitUntyped(arg, method, index)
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
    if not isinstance(base, type):
      return False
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
    listed = cls._findValueClass(box.typeId()) if (
        box.typeName() or '').startswith('QList<') else None
    value = box.value() if listed is None else box.value(listed)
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
      elif base is int and isinstance(value, (CuteNum, CuteFlags)):
        return value.value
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
