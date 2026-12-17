"""DBusTypes turns the type hints of Python into the types of D-Bus."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import typing
from typing import TYPE_CHECKING

from ..cute import CuteNumber, CuteValue
from ..occult import Rituals
from ..QtCore import QVariant
from . import (QDBusObjectPath, QDBusSignature, QDBusUnixFileDescriptor,
               QDBusVariant)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple

#  The letters of D-Bus of the plain types of Python.
PLAIN_LETTERS = {bool: 'b', int: 'x', float: 'd', str: 's', bytes: 'ay'}


class DBusTypes:
  """
  Turns the type hints of a program into the types of D-Bus, by its
  signature, and values each way, for an object of a program put on
  the bus; see 'DBusExporter'.

  The hints and their signatures:

  - bool 'b', int 'x' (64 bits with a sign), float 'd', str 's', bytes
    'ay'; a sized whole number, as 'quint32' 'u', see 'CuteNumber';
  - 'QDBusObjectPath' 'o', 'QDBusSignature' 'g', and 'QVariant',
    'QDBusVariant', 'object' or 'Any' 'v', a value of any type;
  - 'QDBusUnixFileDescriptor' 'h', an open file handed to the other
    program: given as a file of Python, as 'open(...)' gives one, or the
    number of a descriptor, or a QDBusUnixFileDescriptor; the other
    program gets a copy, and the one given stays the giver's. One handed
    over comes as the number of a new descriptor, which the taker owns
    and closes, as 'os.fdopen(fd)' does. Only a file a program hands
    over on purpose, as an argument or what a method gives back, ever
    goes out.
  - 'List[T]' an array of T, 'aT'; a bare 'list' 'av';
  - 'Dict[K, V]' a dict, 'a{KV}', its keys a basic type; a bare 'dict'
    'a{sv}', as D-Bus carries a dict of named values;
  - 'Tuple[A, B]' a struct of an A and a B, '(AB)'; 'Tuple[T, ...]' an
    array of T.

  A value going out is checked against its hint, then written by the
  signature. A value coming in is made what its hint names: a struct a
  tuple, a list or a dict with their values made so too.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _readHint(hint: Any) -> Tuple[Any, tuple]:
    """Gives the class a hint names and the types in its brackets."""
    origin = getattr(hint, '__origin__', None)
    if origin is None:
      return hint, ()
    return origin, (*(getattr(hint, '__args__', None) or ()),)

  @staticmethod
  def _isAny(hint: Any) -> bool:
    """Says whether a hint takes a value of any type: 'Any', 'object',
    'QVariant' and 'QDBusVariant'."""
    import typing
    return hint is typing.Any or hint in (object, QVariant, QDBusVariant)

  @staticmethod
  def signatureOf(hint: Any) -> str:
    """
    Gives the signature of D-Bus a type hint names; see the class.

    Raises
    ------

    TypeError
      D-Bus has no type for the hint.
    """
    if DBusTypes._isAny(hint):
      return 'v'
    if isinstance(hint, type) and issubclass(hint, CuteNumber):
      if hint.__dbus_letter__ is None:
        infoSpec = """D-Bus has no number of the size of '%s': its one of a
        byte is 'quint8', without a sign."""
        raise TypeError(' '.join((infoSpec % hint.__name__).split()))
      return hint.__dbus_letter__
    if hint in PLAIN_LETTERS:
      return PLAIN_LETTERS[hint]
    if hint is QDBusObjectPath:
      return 'o'
    if hint is QDBusSignature:
      return 'g'
    if hint is QDBusUnixFileDescriptor:
      return 'h'
    origin, inside = DBusTypes._readHint(hint)
    if origin is list:
      if not inside:
        return 'av'
      return 'a%s' % DBusTypes.signatureOf(inside[0])
    if origin is dict:
      if not inside:
        return 'a{sv}'
      key = DBusTypes.signatureOf(inside[0])
      if len(key) != 1 or key in 'v':
        infoSpec = """The keys of a dict of D-Bus are of a basic type,
        not '%s'."""
        raise TypeError(' '.join((infoSpec % (inside[0],)).split()))
      return 'a{%s%s}' % (key, DBusTypes.signatureOf(inside[1]))
    if origin is tuple:
      if len(inside) == 2 and inside[1] is Ellipsis:
        return 'a%s' % DBusTypes.signatureOf(inside[0])
      if not inside:
        raise TypeError('A struct of D-Bus holds at least one value.')
      return '(%s)' % ''.join(DBusTypes.signatureOf(each)
                              for each in inside)
    infoSpec = """D-Bus has no type for the hint %r. It takes bool, int,
    float, str, bytes, a sized number as 'quint32', QDBusObjectPath,
    QDBusSignature, a value of any type as 'Any', and List, Dict and
    Tuple of those."""
    raise TypeError(' '.join((infoSpec % (hint,)).split()))

  @staticmethod
  def hintOf(signature: str) -> Any:
    """
    Gives the type hint of one complete type of D-Bus, the way back of
    'signatureOf': 'u' 'quint32', 'a(iiay)' 'List[Tuple[qint32, qint32,
    bytes]]', 'a{sv}' 'Dict[str, Any]', 'v' 'Any'. For what another
    program offers, which says its types by signature.

    Raises
    ------

    TypeError
      The signature is not one complete type D-Bus knows.
    """
    import typing
    from ..cute import (qint16, qint32, qint64, quint8, quint16, quint32,
                        quint64)
    letters = {
        'y': quint8, 'b': bool, 'n': qint16, 'q': quint16, 'i': qint32,
        'u': quint32, 'x': int, 't': quint64, 'd': float, 's': str,
        'o': QDBusObjectPath, 'g': QDBusSignature, 'v': typing.Any,
        'h': QDBusUnixFileDescriptor,
    }
    if signature in letters:
      return letters[signature]
    if signature == 'ay':
      return bytes
    if signature.startswith('a{') and signature.endswith('}'):
      inner = signature[2:-1]
      keyLength = DBusTypes._typeLength(inner)
      return typing.Dict[DBusTypes.hintOf(inner[:keyLength]),
                         DBusTypes.hintOf(inner[keyLength:])]
    if signature.startswith('a'):
      return typing.List[DBusTypes.hintOf(signature[1:])]
    if signature.startswith('(') and signature.endswith(')'):
      inner, parts = signature[1:-1], []  # type: str, List[Any]
      while inner:
        length = DBusTypes._typeLength(inner)
        if not length:
          break
        parts.append(DBusTypes.hintOf(inner[:length]))
        inner = inner[length:]
      if parts:
        return typing.Tuple[(*parts,)]
    infoSpec = """'%s' is not one complete type of D-Bus that Python
    takes."""
    raise TypeError(' '.join((infoSpec % signature).split()))

  @staticmethod
  def _typeLength(signature: str) -> int:
    """Gives the length of the one complete type a signature begins
    with, as 3 of 'a{sv}i'... 5: one letter, an array and its element,
    or all up to the bracket closing a struct or a dict entry."""
    if not signature:
      return 0
    if signature[0] == 'a':
      return 1 + DBusTypes._typeLength(signature[1:])
    if signature[0] in '({':
      depth = 0
      for index, each in enumerate(signature):
        depth += 1 if each in '({' else -1 if each in ')}' else 0
        if depth == 0:
          return index + 1
      return len(signature)
    return 1

  @staticmethod
  def guessHint(value: Any) -> Any:
    """
    Gives the hint a value of Python goes into a variant ('v') as, when
    nothing names its type: bool, a sized number as its size, int,
    float, str, bytes, an object path, a signature, a list of text as
    'List[str]', any other list as 'list', and a dict with text keys as
    'dict'; a 'DBusTyped' as its hint.

    Raises
    ------

    TypeError
      D-Bus has no type for the value.
    """
    from ._d_bus_typed import DBusTyped
    if isinstance(value, DBusTyped):
      return value.getHint()
    for kind in (bool, CuteNumber, int, float, str, QDBusObjectPath,
                 QDBusSignature):
      if isinstance(value, kind):
        return type(value) if kind is CuteNumber else kind
    if isinstance(value, (bytes, bytearray)):
      return bytes
    if isinstance(value, (list, tuple)):
      if value and all(isinstance(each, str) for each in value):
        return typing.List[str]
      return list
    if isinstance(value, dict) and all(isinstance(key, str)
                                       for key in value):
      return dict
    infoSpec = """D-Bus has no type for %r, a '%s'."""
    raise TypeError(infoSpec % (value, type(value).__name__))

  @staticmethod
  def fits(value: Any, hint: Any) -> bool:
    """Says whether a value of Python is one of what a hint names, all
    the way in."""
    if DBusTypes._isAny(hint):
      return True
    if isinstance(hint, type) and issubclass(hint, CuteNumber):
      return hint.holds(value)
    if hint is int:
      return isinstance(value, int) and not isinstance(value, bool)
    if hint is float:
      return isinstance(value, (int, float)) and not isinstance(
          value, bool)
    if hint is bytes:
      return isinstance(value, (bytes, bytearray))
    if hint in (QDBusObjectPath, QDBusSignature):
      return isinstance(value, (hint, str))
    if hint is QDBusUnixFileDescriptor:
      return isinstance(value, QDBusUnixFileDescriptor) or (
          isinstance(value, int) and not isinstance(value, bool)
          and value >= 0) or callable(getattr(value, 'fileno', None))
    origin, inside = DBusTypes._readHint(hint)
    if origin is list or (origin is tuple and len(inside) == 2
                          and inside[1] is Ellipsis):
      if not isinstance(value, (list, tuple)):
        return False
      return not inside or all(DBusTypes.fits(each, inside[0])
                               for each in value)
    if origin is dict:
      if not isinstance(value, dict):
        return False
      if not inside:
        return all(isinstance(key, str) for key in value)
      return all(DBusTypes.fits(key, inside[0])
                 and DBusTypes.fits(each, inside[1])
                 for key, each in value.items())
    if origin is tuple:
      return isinstance(value, (list, tuple)) and len(value) == len(
          inside) and all(DBusTypes.fits(each, kind)
                          for each, kind in zip(value, inside))
    return isinstance(origin, type) and isinstance(value, origin)

  @staticmethod
  def _plainOf(value: Any, hint: Any) -> Any:
    """Gives the plain QVariant the writer of 'cute_d_bus_value' reads
    a value of Python from: a struct and a list as a QVariantList, a
    dict as a QVariantMap, its keys text, an object path or signature
    as its text, a member of an enumerating class as its number, any other
    value as 'CuteValue.toVariant' makes it."""
    from ..QtCore import QList, QMap
    if DBusTypes._isAny(hint):
      from ._d_bus_typed import DBusTyped
      if isinstance(value, DBusTyped):
        #  The value inside the variant, written as its hint names.
        return CuteValue.toVariant(QDBusVariant(DBusTypes.marshal(
            value.getValue(), value.getHint())))
      return CuteValue.toVariant(CuteValue.plainOf(value))
    if hint is QDBusUnixFileDescriptor and not isinstance(
        value, QDBusUnixFileDescriptor):
      #  A file of Python by the number of its descriptor.
      fileno = getattr(value, 'fileno', None)
      return CuteValue.toVariant(fileno() if callable(fileno) else value)
    if hint in (QDBusObjectPath, QDBusSignature):
      if isinstance(value, str):
        return CuteValue.toVariant(value)
      return CuteValue.toVariant(value.path() if hint is QDBusObjectPath
                                 else value.signature())
    origin, inside = DBusTypes._readHint(hint)
    if origin in (list, tuple) and not (
        origin is tuple and inside and inside[-1] is not Ellipsis):
      element = inside[0] if inside else object
      return CuteValue.toVariant(QList[QVariant](
          [DBusTypes._plainOf(each, element) for each in value]))
    if origin is tuple:
      return CuteValue.toVariant(QList[QVariant](
          [DBusTypes._plainOf(each, kind)
           for each, kind in zip(value, inside)]))
    if origin is dict:
      element = inside[1] if inside else object
      return CuteValue.toVariant(QMap[str, QVariant](
          {str(key): DBusTypes._plainOf(each, element)
           for key, each in value.items()}))
    return CuteValue.toVariant(CuteValue.plainOf(value))

  @staticmethod
  def plain(value: Any, hint: Any) -> Any:
    """Gives a new QVariant holding a value of Python plainly, as Qt
    holds a value it read of a message: for a reply made in this program
    and read here, as for a call over the carrier, which no message of
    D-Bus carries."""
    return DBusTypes._plainOf(value, hint)

  @staticmethod
  def marshal(value: Any, hint: Any) -> Any:
    """
    Gives a new QVariant holding a QDBusArgument with a value of Python
    written as the type its hint names, which a message of D-Bus carries
    as that type exactly.

    Raises
    ------

    TypeError
      The value is not of what the hint names, or D-Bus has no type for
      the hint.
    """
    signature = DBusTypes.signatureOf(hint)
    if not DBusTypes.fits(value, hint):
      infoSpec = """%r is not of the type '%s' names, D-Bus '%s'."""
      info = infoSpec % (value, getattr(hint, '__name__', hint),
                         signature)
      raise TypeError(' '.join(info.split()))
    plain = DBusTypes._plainOf(value, hint)
    address = Rituals.callFrom(
        'QtDBus', 'ritual_cute_dbus_marshal', signature.encode(),
        plain._addressAs('QVariant'))
    return QVariant._cuteOwning(address)

  @staticmethod
  def readValue(value: Any, hint: Any) -> Any:
    """
    Gives a value D-Bus handed over, as 'CuteValue.fromVariant' gives
    it, made what its hint names: a struct a tuple, a list or a dict
    with its values made so too, an object path a QDBusObjectPath.

    Raises
    ------

    TypeError
      The value is not of what the hint names.
    """
    value = CuteValue.fromVariant(value)
    found = DBusTypes._readAs(value, hint)
    if not DBusTypes.fits(found, hint):
      infoSpec = """D-Bus handed %r, which is not of the type '%s'
      names."""
      info = infoSpec % (value, getattr(hint, '__name__', hint))
      raise TypeError(' '.join(info.split()))
    return found

  @staticmethod
  def _readAs(value: Any, hint: Any) -> Any:
    """Gives a plain value made what a hint names, as far as it can."""
    if DBusTypes._isAny(hint):
      return value
    if hint is QDBusObjectPath and isinstance(value, str):
      return QDBusObjectPath(value)
    if hint is QDBusSignature and isinstance(value, str):
      return QDBusSignature(value)
    if hint is bytes and isinstance(value, list):
      return bytes(value)
    origin, inside = DBusTypes._readHint(hint)
    if origin is list and isinstance(value, list) and inside:
      return [DBusTypes._readAs(each, inside[0]) for each in value]
    if origin is tuple and isinstance(value, (list, tuple)):
      if len(inside) == 2 and inside[1] is Ellipsis:
        return (*(DBusTypes._readAs(each, inside[0]) for each in value),)
      return (*(DBusTypes._readAs(each, kind)
                for each, kind in zip(value, inside)),)
    if origin is dict and isinstance(value, dict) and inside:
      return {DBusTypes._keyAs(key, inside[0]):
              DBusTypes._readAs(each, inside[1])
              for key, each in value.items()}
    return value

  @staticmethod
  def _keyAs(key: Any, hint: Any) -> Any:
    """Gives a key of a dict D-Bus handed over as the type its hint
    names: Qt hands every key as text, so a number is read from it."""
    if not isinstance(key, str):
      return key
    if hint is bool:
      return key == 'true'
    if hint is int or (isinstance(hint, type) and issubclass(
        hint, CuteNumber)):
      try:
        return int(key)
      except ValueError:
        return key
    if hint is float:
      try:
        return float(key)
      except ValueError:
        return key
    return DBusTypes._readAs(key, hint)

  @staticmethod
  def outputsOf(hint: Any) -> List[Any]:
    """Gives the types a method gives back, by its return hint: none for
    None, each of a 'Tuple[A, B]' for two, as D-Bus writes a method
    giving several values, and one for any other; 'Tuple[Tuple[A,
    B]]' gives one struct."""
    if hint is None or hint is type(None):
      return []
    origin, inside = DBusTypes._readHint(hint)
    if origin is tuple and inside and inside[-1] is not Ellipsis:
      return [*inside]
    return [hint]
