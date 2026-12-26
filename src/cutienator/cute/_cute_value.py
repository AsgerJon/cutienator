"""CuteValue turns values of Qt into values of Python and back."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import itertools
import sys
import warnings
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Optional, Tuple

  Kind = Tuple[str, Any, Callable[[Any], Any], Callable[[Any], Any]]

#  QMetaType's numbers of the values Python takes as its own: signed
#  and unsigned whole numbers, floating ones, and the rest by number.
SIGNED = (2, 4, 32, 33, 34, 40)
UNSIGNED = (3, 5, 35, 36, 37)
FLOATING = (6, 38)
BOOL, QSTRING, QSTRINGLIST, QBYTEARRAY = 1, 10, 11, 12
QVARIANTMAP, QVARIANTLIST, QLONGLONG = 8, 9, 4
QVARIANTHASH, QOBJECTSTAR = 28, 39
NULLPTR = 51
#  QMetaType::User: every enumerating class of Qt has a number from here on,
#  but one, QCborSimpleType, which QMetaType has a number of its own for.
USER = 0x10000
SIMPLETYPE = 52
#  The one key of the QVariantMap a signal hands over for a dict whose keys
#  are not all text; see 'CuteValue.carryInside'.
WHOLE = 'cutienator: a dict of the program, as it is'
#  The names of the types QtDBus wraps a value in, which are made plain
#  before Python reads them.
WRAPPED = ('QDBusArgument', 'QDBusVariant', 'QDBusObjectPath',
           'QDBusSignature', 'QDBusUnixFileDescriptor')


class CuteValue:
  """
  Turns values of Qt into values of Python and back, for what Python
  hands Qt and takes from it without a cute function between: the
  arguments of signals and slots of a program, and the values of D-Bus.

  - 'fromVariant' gives what a QVariant holds as Python has it: bool,
    int, float, str, bytes, a list, or a dict of a QVariantMap or a
    QVariantHash, each value of a list or dict so too; the cute object
    of a QObject held by its address, 'QObject *', as PySide gives it,
    or None for no object; a value of another class stays a QVariant. A
    value QtDBus packed or wrapped, as a dict or a struct D-Bus carried,
    is made plain first.
  - 'opened' gives a value of another class too, as the QPointF or the
    QColor it is: what a slot or a property of 'object', and each item of a
    list or a dict, is handed (the ledger's P284).
  - 'toVariant' makes a QVariant of a value of Python.
  - A member of an enumerating class goes in as its own type of Qt, as
    'Qt::Key', and comes out as the member. In a list or a dict it goes as
    its number, as C++ puts it into a QVariantList: the types of Qt's
    enumerating classes have no name a QSettings or a QDataStream could
    read them back by in another program, and D-Bus carries none.
  - None in a list or a dict is an empty QVariant, 'null' in JSON and
    'undefined' in QML, and comes out as None. D-Bus carries none.
  - 'findKind' says how a type of Python a signal or slot names, as
    'bytes', 'List[str]' or 'dict', is handed to Qt: the type of Qt, as
    'QStringList', and how a value is turned each way.

  The types a signal or slot of a program takes besides the plain ones
  of 'Signal': 'bytes', as 'QByteArray'; a list of str, int or float,
  written 'List[str]' or 'list[str]', as 'QStringList',
  'QList<qlonglong>' or 'QList<double>'; any other list, as
  'QVariantList'; a tuple, as 'QVariantList' too; a dict, its keys
  text, as 'QVariantMap', which D-Bus carries as 'a{sv}'; and 'Any' or
  'object', as 'QVariant'. A QObject handed through 'Any' or 'object' is
  held by its address and reaches the slot as itself. Any other object
  Qt has no QVariant of, as one of a class of Python, crosses there in a
  QVariant of cutienator's own, 'CutePythonObject', and reaches the slot
  as itself too, also through a queued connection; see 'carryOf' (the
  ledger's P58, his word of 2026-12-20).
  """

  #  The enumerating class of each type of Qt asked for so far, by the number
  #  QMetaType gives the type.
  __member_classes__: Dict[int, type] = dict()
  #  Each object of Python a QVariant of 'CutePythonObject' holds, by the
  #  number C++ keeps for it, until the last copy of the QVariant goes;
  #  the numbers; the number QMetaType gives the type, once it is made;
  #  and the function of C each last copy calls. See 'carryOf'.
  __python_objects__: Dict[int, Any] = dict()
  __python_keys__ = itertools.count(1)
  __python_type__: Optional[int] = None
  __python_drop__: Any = None
  __python_equals__: Any = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _readHint(hint: Any) -> Tuple[Any, tuple]:
    """Gives the class a hint names and the types in its brackets, as
    'list' and (str,) of 'List[str]'; for a plain class, the class and
    nothing."""
    origin = getattr(hint, '__origin__', None)
    if origin is None:
      return hint, ()
    return origin, (*(getattr(hint, '__args__', None) or ()),)

  @staticmethod
  def baseOf(hint: Any) -> Any:
    """Gives the class a value of a hint is of, as 'list' for
    'List[str]'."""
    return CuteValue._readHint(hint)[0]

  @staticmethod
  def findKind(hint: Any) -> Optional[Kind]:
    """
    Gives how a type of Python a signal or slot names is handed to Qt:
    the name of the type of Qt, its cute class, the function turning a
    value of the cute class into one of Python and the function turning
    one of Python into one of the cute class. None for a type that is
    not one of these; see the class.
    """
    import typing
    from ..QtCore import QByteArray, QList, QMap, QStringList, QVariant
    if hint is typing.Any or hint is object:
      return ('QVariant', QVariant, CuteValue.opened, CuteValue.carryOf)
    origin, inside = CuteValue._readHint(hint)
    if origin is tuple:
      kind = QList[QVariant]
      return ('QVariantList', kind,
              lambda value: (*(CuteValue._itemOf(each)
                               for each in value),),
              lambda value: kind([CuteValue._insideOf(each)
                                  for each in value]))
    if origin is bytes:
      return ('QByteArray', QByteArray, bytes, QByteArray)
    if origin is list:
      if inside == (str,):
        return ('QStringList', QStringList, list, QStringList)
      if inside == (int,):
        kind = QList['qlonglong']
        return ('QList<qlonglong>', kind, list, kind)
      if inside == (float,):
        kind = QList[float]
        return ('QList<double>', kind, list, kind)
      kind = QList[QVariant]
      return ('QVariantList', kind,
              lambda value: [CuteValue._itemOf(each)
                             for each in value],
              lambda value: kind([CuteValue._insideOf(each)
                                  for each in value]))
    if origin is dict:
      kind = QMap[str, QVariant]
      return ('QVariantMap', kind,
              CuteValue._dictOf,
              lambda value: kind({CuteValue._keyOf(key):
                                  CuteValue._insideOf(each)
                                  for key, each in value.items()}))
    if CuteValue.isOfPython(hint):
      return ('QVariant', QVariant, CuteValue.fromVariant,
              CuteValue._pythonVariant)
    return None

  @staticmethod
  def isOfPython(hint: Any) -> bool:
    """
    Says whether a type is a class of Python that Qt knows nothing of, as a
    dataclass of the program, 'pathlib.Path' or 'numpy.ndarray'. A signal,
    slot or property names one, 'Signal(Task)', and hands its objects over as
    'object' does, each as itself, or None. Written by hand on 2026-12-23
    (the ledger's P230).
    """
    import typing
    from ._cute_flags import CuteFlags
    from ._cute_mixin import CuteMixin
    from ._cute_num import CuteNum
    from ._cute_number import CuteNumber
    if not isinstance(hint, type) or hint in (
        object, bool, int, float, str, type(None), typing.Any):
      return False
    return getattr(hint, '__qt_class__', None) is None and not issubclass(
        hint, (CuteMixin, CuteNum, CuteFlags, CuteNumber))

  @staticmethod
  def fits(value: Any, hint: Any) -> bool:
    """Says whether a value is one of a type a signal or slot names: of
    its class, an int where a float is named, or a list or dict whose
    values are of the types its brackets name."""
    from ._cute_number import CuteNumber
    import typing
    if hint is typing.Any or hint is object:
      return True
    origin, inside = CuteValue._readHint(hint)
    if isinstance(origin, type) and issubclass(origin, CuteNumber):
      return origin.holds(value)
    if origin is float and isinstance(value, int) and not isinstance(
        value, bool):
      return True
    if value is None and CuteValue.isOfPython(origin):
      return CuteValue.findKind(origin)[0] == 'QVariant'
    if not isinstance(origin, type) or not isinstance(value, origin):
      return False
    if origin is list and len(inside) == 1 and isinstance(
        inside[0], type):
      return all(CuteValue.fits(each, inside[0]) for each in value)
    return True

  @staticmethod
  def _keyOf(key: Any) -> str:
    """
    Gives a key of a dict handed to Qt, which takes text alone.

    Raises
    ------

    TypeException
      The key is not text: a dict handed to Qt takes text as its keys,
      as D-Bus carries it ('a{sv}').
    """
    if not isinstance(key, str):
      raise TypeException('key', key, str)
    return key

  @staticmethod
  def fromVariant(variant: Any, typeId: Optional[int] = None) -> Any:
    """
    Gives what a QVariant holds as Python has it; see the class. A value
    that is no QVariant is given back as it is.

    - A QVariantMap and a QVariantHash each give a dict, of each value
      so too.
    - The null of JSON, a 'std::nullptr_t', gives None, and so does an
      empty QVariant in a list or a map.
    - A 'QObject *' gives the cute object of the QObject, the one the
      program made where there is one, or None for no object, as
      'QVariant.value' gives it. The box never kept the object alive.
    - A value of an enumerating class of Qt gives the member, as
      'Qt.Key.Key_A' for a 'Qt::Key', or its number where no package in use
      has the class.

    One that asked the QVariant for its 'typeId' already hands that over
    (2026-12-23, the ledger's P233): a program that sorts asks for the value
    of each cell many times.
    """
    from ..QtCore import QObject, QVariant
    if not isinstance(variant, QVariant):
      return variant
    if typeId is None:
      typeId = variant.typeId()
    if typeId >= USER and (variant.typeName() or '') in WRAPPED:
      address = Rituals.callFrom(
          'QtDBus', 'ritual_cute_dbus_plain', variant._addressAs('QVariant'))
      variant = QVariant._cuteOwning(address)
      typeId = variant.typeId()
    if typeId == BOOL:
      return variant.toBool()
    if typeId in SIGNED:
      return variant.toLongLong()[0]
    if typeId in UNSIGNED:
      return variant.toULongLong()[0]
    if typeId in FLOATING:
      return variant.toDouble()[0]
    if typeId == QSTRING:
      return variant.toString()
    if typeId == QSTRINGLIST:
      return list(variant.toStringList())
    if typeId == QBYTEARRAY:
      return bytes(variant.toByteArray())
    if typeId == QVARIANTLIST:
      return [CuteValue._itemOf(each) for each in variant.toList()]
    if typeId in (QVARIANTMAP, QVARIANTHASH):
      return CuteValue._dictOf(
          variant.toMap() if typeId == QVARIANTMAP else variant.toHash())
    if typeId == NULLPTR:
      #  The null of JSON.
      return None
    if typeId == QOBJECTSTAR:
      #  With the class named: 'value()' with none asks this function
      #  first, which would never end.
      return variant.value(QObject)
    if typeId >= USER and typeId == CuteValue.__python_type__:
      return CuteValue._pythonIn(variant)
    if typeId >= USER or typeId == SIMPLETYPE:
      return CuteValue._memberIn(variant, typeId)
    return variant

  @staticmethod
  def opened(variant: Any) -> Any:
    """
    Gives what a QVariant holds, as 'fromVariant', and a value of a class of
    Qt as one of its cute class too: a slot of 'object' is handed the QPointF
    that was sent, and a property of 'object' the QColor that QML writes, as
    in PySide6. Each came as a closed QVariant before. One of a type Python
    has no class for stays a QVariant. Written by hand on 2026-12-24 (the
    ledger's P284).
    """
    from ..QtCore import QVariant
    found = CuteValue.fromVariant(variant)
    if not isinstance(found, QVariant) or not found.typeId():
      return found
    try:
      return found.value()
    except TypeError:
      return found

  @staticmethod
  def fromScript(variant: Any) -> Any:
    """
    Gives what a QVariant holding a QJSValue is to Python: a list for an
    array of JavaScript and a dict for an object of it, each a copy, as a
    slot is handed one; and the QJSValue itself for a function, which 'call'
    calls, an error or a regular expression. Written by hand on 2026-12-24
    (the ledger's P259): a property of 'object' was given the closed
    QVariant.
    """
    value = variant.value()
    if value.isCallable() or value.isError() or value.isRegExp():
      return value
    return CuteValue.fromVariant(value.toVariant())

  @staticmethod
  def _itemOf(variant: Any) -> Any:
    """Gives what an item of a list or a map of QVariant holds, None where it
    holds nothing; see 'opened'."""
    return CuteValue.opened(variant) if variant.typeId() else None

  @staticmethod
  def _dictOf(found: Any) -> dict:
    """Gives what a QVariantMap or a QVariantHash holds as a dict, and the
    very dict of the program where one crosses in it whole; see
    'carryInside'."""
    out = {key: CuteValue._itemOf(found[key]) for key in found.keys()}
    if len(out) == 1 and WHOLE in out:
      return out[WHOLE]
    return out

  @staticmethod
  def carryOf(value: Any) -> Any:
    """
    Gives a new QVariant of any value of Python, for what a signal or slot
    of a program hands over as 'object' or 'Any': as 'toVariant' makes
    one, and else one of 'CutePythonObject', which holds the object
    itself. Qt copies such a QVariant as any other, as for a queued
    connection; the object is held until the last copy goes, and
    'fromVariant' gives it back, the same object. Qt, QML and D-Bus see
    nothing of what it holds (the ledger's P58).

    Raises
    ------

    OverflowError
      An int does not fit in a 'qlonglong'; see 'toVariant'.
    """
    try:
      return CuteValue.toVariant(value)
    except TypeError:
      return CuteValue._pythonVariant(value)

  @staticmethod
  def isCarrying(variant: Any) -> bool:
    """Says whether a QVariant carries an object of Python, one Qt has no
    QVariant of; see 'carryOf'."""
    typeId = CuteValue.__python_type__
    return typeId is not None and variant.typeId() == typeId

  @staticmethod
  def _pythonVariant(value: Any) -> Any:
    """Gives a new QVariant of 'CutePythonObject' holding the object;
    see 'carryOf'."""
    from ..QtCore import QVariant
    CuteValue._makePythonType()
    key = next(CuteValue.__python_keys__)
    CuteValue.__python_objects__[key] = value
    try:
      address = Rituals.callFrom(
          'QtCore', 'ritual_cute_python_variant', key)
    except BaseException:
      CuteValue.__python_objects__.pop(key, None)
      raise
    return QVariant._cuteOwning(address)

  @staticmethod
  def _makePythonType() -> None:
    """Hands C++ the function its last copy of a QVariant of
    'CutePythonObject' calls, and notes the number of the type, once.
    'Signal.endCalls' takes the function back at Python's end."""
    if CuteValue.__python_type__ is not None:
      return
    dropType = ctypes.CFUNCTYPE(None, ctypes.c_longlong)
    drop = dropType(CuteValue._dropPython)
    CuteValue.__python_drop__ = drop
    Rituals.callFrom(
        'QtCore', 'ritual_cute_set_python_drop',
        ctypes.cast(drop, ctypes.c_void_p).value)
    equalsType = ctypes.CFUNCTYPE(
        ctypes.c_bool, ctypes.c_longlong, ctypes.c_longlong)
    equals = equalsType(CuteValue._equalPython)
    CuteValue.__python_equals__ = equals
    Rituals.callFrom(
        'QtCore', 'ritual_cute_set_python_equals',
        ctypes.cast(equals, ctypes.c_void_p).value)
    CuteValue.__python_type__ = Rituals.callFrom(
        'QtCore', 'ritual_cute_python_type')

  @staticmethod
  def _dropPython(key: int) -> None:
    """Lets go of the object of Python the last copy of a QVariant of
    'CutePythonObject' held, as C++ removes that copy."""
    CuteValue.__python_objects__.pop(key, None)

  @staticmethod
  def _equalPython(key: int, other: int) -> bool:
    """
    Says whether two QVariants of 'CutePythonObject' hold equal objects of
    Python, or one and the same, as Python's own list asks: Qt compares them
    for 'combo.findData(node)', 'model.match' and a data set anew. Two that
    '==' says neither yes nor no of, as two arrays of numpy, are not equal,
    nor are two it raises for, of which Python is warned: a data set anew
    was never compared before. Written by hand on 2026-12-23 (the ledger's
    P228).
    """
    try:
      held = CuteValue.__python_objects__
      if key not in held or other not in held:
        return False
      one, another = held[key], held[other]
      if one is another:
        return True
      try:
        found = one == another
      except Exception as exception:
        infoSpec = """Qt compared a '%s' and a '%s' of the program, and '=='
        raised %s: %s. They are taken for different."""
        info = infoSpec % (
            type(one).__name__, type(another).__name__,
            type(exception).__name__, exception)
        warnings.warn(' '.join(info.split()), RuntimeWarning, stacklevel=2)
        return False
      try:
        return bool(found)
      except Exception:
        return False
    except BaseException as exception:
      Rituals.keepException(exception)
      return False

  @staticmethod
  def _pythonIn(variant: Any) -> Any:
    """
    Gives the object of Python a QVariant of 'CutePythonObject' holds.

    Raises
    ------

    LookupError
      The object is not held any more, which no copy that is there can
      ask for.
    """
    key = Rituals.callFrom(
        'QtCore', 'ritual_cute_python_key', variant._addressAs('QVariant'))
    try:
      return CuteValue.__python_objects__[key]
    except KeyError:
      infoSpec = """The QVariant holds the object of Python numbered %d,
      which is held no more."""
      raise LookupError(' '.join((infoSpec % key).split())) from None

  @staticmethod
  def _memberIn(variant: Any, typeId: int) -> Any:
    """Gives the member a QVariant of an enumerating class of Qt holds, or
    its number where the class is not found; the QVariant itself where it
    holds no such value."""
    from ._signal import ENUMERATION, Signal
    flags, name = Signal._askMetaType(typeId)
    if not flags & ENUMERATION:
      return variant
    kind = Signal._enumNumber(variant.metaType().sizeOf(), flags)
    number = kind.from_address(variant.constData()).value
    cls = CuteValue._memberClassOf(typeId, name)
    return number if cls is None else cls(number)

  @staticmethod
  def _memberClassOf(typeId: int, name: str) -> Optional[type]:
    """Gives the enumerating class of a type of Qt by its name, as
    'Qt::Key' or 'QFlags<Qt::AlignmentFlag>', looked for in each package of
    cutienator in use; None where none has it."""
    from . import CuteFlags, CuteNum
    known = CuteValue.__member_classes__.get(typeId, None)
    if known is not None:
      return known
    if name.startswith('QFlags<'):
      name = name[len('QFlags<'):].rstrip('> ')
    for moduleName in sorted(sys.modules):
      if not moduleName.startswith('cutienator.Qt') or (
          moduleName.count('.') != 1):
        continue
      found = sys.modules[moduleName]
      for word in name.split('::'):
        found = getattr(found, word, None)
      if isinstance(found, type) and issubclass(
          found, (CuteNum, CuteFlags)):
        CuteValue.__member_classes__[typeId] = found
        return found
    return None

  @staticmethod
  def toVariant(value: Any) -> Any:
    """
    Gives a new QVariant of a value of Python: bool, int (as
    'qlonglong'), float, str, bytes, a list (of text alone as a
    'QStringList'), a dict with text keys, a QVariant as it is, a
    QObject by its address (as 'QObject *', as 'QVariant.fromValue'
    holds one), a member of an enumerating class of Qt as its own type (as
    'Qt::Key'; as its number, an 'int', where Qt's meta-types do not know
    the class), or a copy of a value of a class of Qt.

    Raises
    ------

    TypeError
      Qt has no QVariant of such a value: no QMetaType, or one whose
      values cannot be copied.

    OverflowError
      An int does not fit in a 'qlonglong', 64 bits with a sign. One up
      to 2 ** 64 - 1 is handed as a 'quint64', as 'quint64(value)'.
    """
    from ..QtCore import QByteArray, QObject, QStringList, QVariant
    if isinstance(value, QVariant):
      return value
    from . import CuteFlags, CuteNum
    from ._cute_mixin import CuteMixin
    from ._cute_number import CuteNumber
    if isinstance(value, bool):
      return QVariant(value)
    if isinstance(value, CuteNumber):
      return CuteValue._variantOfSized(value)
    qtClass = getattr(type(value), '__qt_class__', None)
    if qtClass in ('QStringView', 'QAnyStringView'):
      #  The text itself, as Qt has it of a QLatin1StringView: a QVariant
      #  goes its way in Qt, where nobody keeps what a view looks into. By
      #  hand on 2026-12-25 (the ledger's P312).
      return QVariant(value.toString())
    if qtClass == 'QByteArrayView':
      return QVariant(QByteArray(bytes(value)))
    if isinstance(value, int):
      CuteMixin._checkWhole(
          ctypes.c_longlong, value,
          "A QVariant holds an int as a 'qlonglong', and was handed")
      number = ctypes.c_longlong(value)
      address = Rituals.callFrom(
          'QtCore', 'ritual_cute_variant_of', QLONGLONG,
          ctypes.addressof(number))
      return QVariant._cuteOwning(address)
    if isinstance(value, float):
      return QVariant(value)
    if isinstance(value, str):
      return QVariant(value)
    if isinstance(value, (bytes, bytearray)):
      return QVariant(QByteArray(bytes(value)))
    if isinstance(value, (list, tuple)):
      if value and all(isinstance(each, str) for each in value):
        return QVariant(QStringList(list(value)))
      return CuteValue._variantOfKind(list, value)
    if isinstance(value, dict):
      return CuteValue._variantOfKind(dict, value)
    if isinstance(value, (CuteNum, CuteFlags)):
      return CuteValue._variantOfMember(value)
    if isinstance(value, QObject):
      #  A QObject is never copied: the box holds its address, as
      #  'QObject *', and does not keep it alive.
      held = ctypes.c_void_p(value._addressAs('QObject'))
      address = Rituals.callFrom(
          'QtCore', 'ritual_cute_variant_of', QVariant.__qobject_star__,
          ctypes.addressof(held))
      return QVariant._cuteOwning(address)
    from ._signal import Signal
    qtClass = getattr(type(value), '__qt_class__', None)
    if isinstance(qtClass, str) and not Signal._isByAddress(type(value)):
      #  The address first: making the C++ object opens the target file
      #  of its part, and so Qt's library of it, which tells Qt the
      #  names of its types ('QColor' is unknown until QtGui is open).
      held = value._addressAs(qtClass)
      typeId = Rituals.callFrom(
          'QtCore', 'ritual_cute_type_id', qtClass.encode())
      if not typeId:
        #  A type nothing has registered yet, as QFileInfo or a
        #  specialization: its QMetaType as C++ has the compiler fill it
        #  in, which registers it (2026-12-06).
        from ..QtCore import QMetaType
        typeId = QMetaType.fromType(type(value)).id()
      return QVariant._cuteOwning(Rituals.callFrom(
          'QtCore', 'ritual_cute_variant_of', typeId, held))
    infoSpec = """Qt has no QVariant of %r, a '%s'."""
    info = infoSpec % (value, type(value).__name__)
    raise TypeError(' '.join(info.split()))

  @staticmethod
  def carryInside(value: Any) -> Any:
    """
    Gives the QList[QVariant] or the QMap[str, QVariant] a signal of a
    program hands over for a list, a tuple or a dict: what Qt has no QVariant
    of, as an object of the program or an item, goes in it as it is; see
    'carryOf'. Where Qt or QML reads the list itself it is refused, by
    'findKind'. Written by hand on 2026-12-23 (the ledger's P227). A dict
    with a key that is no text, which no map of Qt holds, crosses as itself,
    as in PySide6 (2026-12-24, P279).
    """
    from ..QtCore import QList, QMap, QVariant

    def carried(each: Any) -> Any:
      """One of them."""
      try:
        return CuteValue._insideOf(each)
      except TypeError:
        return CuteValue.carryOf(each)

    if isinstance(value, dict):
      if not all(isinstance(key, str) for key in value):
        return QMap[str, QVariant]({WHOLE: CuteValue._pythonVariant(value)})
      return QMap[str, QVariant]({
          key: carried(each) for key, each in value.items()})
    return QList[QVariant]([carried(each) for each in value])

  @staticmethod
  def plainOf(value: Any) -> Any:
    """Gives the number of a member of an enumerating class, and any other
    value as it is: what D-Bus, a list and a dict carry of it."""
    from . import CuteFlags, CuteNum
    if isinstance(value, (CuteNum, CuteFlags)):
      return value.value
    return value

  @staticmethod
  def _insideOf(value: Any) -> Any:
    """Gives the QVariant a list or a dict holds of a value: a member as its
    number, an 'int' as 'QVariant(member)' has it, None as 'QVariant()',
    which '_itemOf' gives as None again, any other value as 'toVariant'
    makes it."""
    from ..QtCore import QVariant
    from . import quint64
    if value is None:
      return QVariant()
    plain = CuteValue.plainOf(value)
    if plain is value:
      return CuteValue.toVariant(value)
    if -2 ** 31 <= plain < 2 ** 31:
      return QVariant(plain)
    return CuteValue.toVariant(quint64(plain) if plain >> 63 > 0 else plain)

  @staticmethod
  def _variantOfMember(value: Any) -> Any:
    """Gives a new QVariant of a member of an enumerating class: of its type
    of Qt, or of its number where Qt's meta-types do not know it."""
    from ..QtCore import QMetaType, QVariant
    from ._signal import ENUMS
    cls = type(value)
    try:
      metaType = QMetaType.fromType(cls)
    except (TypeError, NotImplementedError):
      #  Qt marks the enumerating class with no macro of its own, as that of
      #  'QDir::Filter'.
      return CuteValue._insideOf(value)
    typeId = metaType.id()
    CuteValue.__member_classes__[typeId] = cls
    number = ENUMS[metaType.sizeOf()](value.value)
    address = Rituals.callFrom(
        'QtCore', 'ritual_cute_variant_of', typeId, ctypes.addressof(number))
    return QVariant._cuteOwning(address)

  @staticmethod
  def _variantOfSized(value: Any) -> Any:
    """Gives a new QVariant of a sized whole number, of its type of
    C++, as 'uint' of a 'quint32'."""
    from ..QtCore import QVariant
    from ._signal import SIZED
    qtType = type(value).__qt_type__
    number = SIZED[qtType](int(value))
    typeId = Rituals.callFrom(
        'QtCore', 'ritual_cute_type_id', qtType.encode())
    address = Rituals.callFrom(
        'QtCore', 'ritual_cute_variant_of', typeId, ctypes.addressof(number))
    return QVariant._cuteOwning(address)

  @staticmethod
  def _variantOfKind(origin: type, value: Any) -> Any:
    """Gives a new QVariant of a list or dict, through its kind."""
    from ..QtCore import QVariant
    name, cuteClass, _, toCute = CuteValue.findKind(origin)
    held = toCute(value)
    typeId = Rituals.callFrom('QtCore', 'ritual_cute_type_id', name.encode())
    address = Rituals.callFrom(
        'QtCore', 'ritual_cute_variant_of', typeId,
        held._addressAs(cuteClass.__qt_class__))
    return QVariant._cuteOwning(address)
