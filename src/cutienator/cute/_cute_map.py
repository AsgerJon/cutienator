"""
CuteMap is what the cute QMap and the cute QHash have in common.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import importlib
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..occult import Rituals
from . import BytesLike, CuteContainer, CuteMixin, CuteNumber, CuteSpace
from . import MetaCute, ShortNameMeta

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Iterator, List, Optional, Tuple


class CuteMap(CuteContainer):
  """
  The maps of Qt: QMap, QHash, QMultiMap and QMultiHash, each standing
  for a value at each of its keys, or, in a QMultiMap and a QMultiHash,
  for one or more values at each. Qt has one class of map for each template
  class of key and value, and so has cutienator: 'QMap[int, QVariant]' is the
  class of the maps from a number to a QVariant, which C++ writes
  'QMap<int, QVariant>'.

    roles = QMap[int, QVariant]({1: QVariant('a')})
    len(roles), roles[1], 1 in roles
    for key in roles: ...
    roles.insert(2, QVariant('b'))
    roles[3] = QVariant('c')
    del roles[1]
    roles.take(2), roles.remove(3), roles.key(QVariant('c'))

  You never use this class by name. It holds what 'QMap' and 'QHash'
  share, which in Qt are two classes with nothing in common but their
  functions: neither is built on the other, and neither is here.

  Terms
  -----

  - A specialization is one class of map: the QMaps from a number to a
    QVariant are one specialization, the QHashes from a number to a
    QByteArray another. C++ has compiled code for the specializations its
    own functions hand around, and for no others.
  - A root is 'QMap', 'QHash', 'QMultiMap' or 'QMultiHash' itself,
    which is of no specialization.

  What to expect
  --------------

  - A key and a value are each what its specialization says: text, a 'str'; a
    number, an 'int' or a 'float' (Qt's 'int' and 'qreal'), or a number
    Qt names otherwise, named so, as "QHash[int, 'qsizetype']"; a member
    of an enum of Qt; or an object of a class of Qt, as 'QByteArray'.
    Anything else is refused with 'TypeError', on the line that hands it
    over. A whole number its type of C++ cannot hold, as 2 ** 40 for
    Qt's 'int', is refused with 'OverflowError', where C++ would cut it
    down; it is in no map.
  - A map made of a dict or of pairs holds a copy of each key and value
    as it is on the line that makes it, as Qt copies what it is handed:
    a QByteArray changed after is not changed in the map.
  - Looking a key up, by 'in', '[key]', 'contains' or 'value', leaves
    a key crossing by its address, as a QObject, Python's: Qt only
    compares it. 'insert' hands it to Qt; see 'CuteMixin._addressOf'.
  - 'QMap[...]' with what is no side of a map, as '5' or a function,
    raises 'TypeError' on that line. One of sides that each have a name,
    whose specialization no file completed yet, is named on that line,
    as a signature names it: the file that completes it may come later,
    and a class of its keys or values may be made before that file is
    brought in. It raises 'TypeError' where it is first used, a map made
    of it or handed over, when Qt has no such map that cutienator knows.
  - A function of Qt that takes a map takes a dict of Python as well:
    the map of Qt is made from it, every key and value checked, and the
    call is refused when one does not fit.
  - A function of Qt that gives a map gives an object of the class of
    its specialization. It reads as a dict of Python reads: 'len', '[key]',
    'in' and 'for', which goes through the keys. It is a copy, which Python
    owns: changing it changes nothing in Qt.
  - '[key]' and 'del' raise 'KeyError' for a key the map does not have.
    Qt's own 'value(key)' gives a value made from nothing for such a key,
    and so do 'value' and 'take' here.
  - A map is made of a dict, of pairs, or of another map, which is copied
    so. Going through a map reads every key first, so a program may change
    the map meanwhile.
  - An object held by its address and taken out of a map is not removed.
  - A map never waits for the class of its keys or values. 'QMap[int,
    QVariant]' is the class of that specialization from the line that names
    it, also where QVariant is still the placeholder 'WAIT' gives, and
    brings the file of QVariant in itself the first time it needs it. So
    an empty dict goes through a function that takes such a map whether
    or not the program ever made a QVariant.

  What is left out, and why
  -------------------------

  Qt's functions that help C++ alone: those giving iterators ('begin',
  'find', 'lowerBound', 'asKeyValueRange'), memory ('reserve', 'squeeze') and
  a map of C++'s own library ('toStdMap').
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _findSideName(side: Any) -> Optional[str]:
    """
    Gives the name one side of a specialization, its keys or its values, is
    kept under: 'str' for text; for a number the name of its specialization,
    'int' for Python's 'int', 'qreal' for 'float', or the name Qt writes it
    by, as 'qsizetype' (see 'QList'); the name Qt has for a class or an enum,
    with dots for '::', as 'QFont.Tag'; the name a placeholder of 'WAIT'
    stands for, as it waits. None for what is no side of a map.
    """
    if isinstance(side, str):
      from ..QtCore import QList
      return QList.__number_names__.get(side, None)
    waited = MetaCute.findPlaceholderName(side)
    if waited is not None:
      return waited
    if not isinstance(side, type):
      return None
    if side is str:
      return 'str'
    if side in CuteMap.__python_numbers__:
      return CuteMap.__python_numbers__[side]
    qtClass = side.__dict__.get('__qt_class__', None)
    if isinstance(qtClass, str):
      #  A class whose name another part of Qt has too is named with its
      #  part first, as a 'WAIT' for it names it: 'QtGraphs:QBarSet'.
      qtPart = side.__dict__.get('__qt_part__', None)
      if isinstance(qtPart, str):
        return '%s:%s' % (qtPart, qtClass.replace('::', '.'))
      return qtClass.replace('::', '.')
    if isinstance(side, ShortNameMeta):
      return side.getQtName()
    if side.__module__ != 'builtins':
      return side.__qualname__
    return None

  @staticmethod
  def _findSideCrossing(side: Any, name: str) -> Optional[str]:
    """Gives how one side of a specialization crosses where Python can tell
    it by the side alone: 'text', 'number' or 'enum'. None for a class of Qt,
    which crosses as a value or by its address, as its specialization
    says."""
    from ._cute_num import CuteNum
    from ._cute_flags import CuteFlags
    if side is str:
      return 'text'
    if isinstance(side, str) or name in CuteMap.__python_numbers__.values():
      return 'number'
    if isinstance(side, type) and issubclass(side, (CuteNum, CuteFlags)):
      return 'enum'
    return None

  @staticmethod
  def _findSideClass(side: Any, name: str) -> Any:
    """Gives the class of Python one side of a specialization is: 'str' for
    text, 'int', 'float' or 'bool' for a number, else the class given."""
    if side is str or isinstance(side, type):
      if side in (int, float, bool, str):
        return side
      if CuteMap._findSideCrossing(side, name) == 'number':
        return CuteMap.__number_classes__.get(name, int)
      return side
    return CuteMap.__number_classes__.get(name, int)

  @staticmethod
  def _cppOf(name: str) -> str:
    """Gives how C++ writes one side of a specialization, by its name:
    'QString' for text, 'QFont::Tag' for 'QFont.Tag'."""
    return 'QString' if name == 'str' else name.replace('.', '::')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  In a root: the class of Qt it stands for, 'QMap', 'QHash',
  #  'QMultiMap' or 'QMultiHash'. The class that names it in its own body
  #  is a root.
  __map_pattern__: Optional[str] = None
  #  In a root: the class of each specialization collected so far, under the
  #  name of its keys and the name of its values; see '_findSideName'.
  __map_specializations__: Optional[Dict[Tuple[str, str], type]] = None
  #  In the specialization: for its keys and for its values, the name,
  #  as 'QVariant', 'str' or 'qsizetype'; the class of Python each is,
  #  once its file is brought in; and how one crosses to C++ ('text',
  #  'number', 'enum', 'value' or 'address'). And the rituals of the
  #  map, under 'make', 'put', 'size', 'key', 'value', 'has', 'get' and
  #  'drop'.
  __key_name__: Optional[str] = None
  __key_class__: Optional[type] = None
  __key_crossing__: Optional[str] = None
  __value_name__: Optional[str] = None
  __value_class__: Optional[type] = None
  __value_crossing__: Optional[str] = None
  __map_rituals__: Optional[Dict[str, str]] = None

  #  The numbers Python has its own class for, under the name of the
  #  type of number; and the class of Python of the kinds of
  #  number that are no 'int'.
  __python_numbers__ = {int: 'int', float: 'qreal', bool: 'bool'}
  __number_classes__ = {'qreal': float, 'float': float, 'bool': bool}
  #  The type of C each whole number crosses to C++ as, under the name
  #  of its type of number, as '_findSideName' gives it. A number the
  #  type cannot hold is refused; see 'CuteMixin._checkWhole'.
  __whole_types__ = {
      'int': ctypes.c_int, 'quint32': ctypes.c_uint,
      'qint64': ctypes.c_longlong, 'quint64': ctypes.c_ulonglong,
      'qsizetype': ctypes.c_ssize_t, 'qint16': ctypes.c_short,
      'quint16': ctypes.c_ushort, 'quint8': ctypes.c_ubyte,
      'qint8': ctypes.c_byte,
  }

  #  Fallback Variables

  #  Private Variables
  #  What a map was made of, kept until its C++ map is made: on the line
  #  that makes it, or at its first use where a gap put it off.
  __kept_pairs__: Optional[list] = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _getRoot(cls) -> type:
    """
    Gives the root a class of maps is built on: 'QMap' or 'QHash'.

    Raises
    ------

    TypeError
      The class is 'CuteMap' itself, which stands for no class of Qt.
    """
    for one in cls.__mro__:
      if one.__dict__.get('__map_pattern__', None) is not None:
        return one
    infoSpec = """'%s' stands for no class of Qt. The maps of Qt are
    'QMap', 'QHash', 'QMultiMap' and 'QMultiHash'."""
    raise TypeError(' '.join((infoSpec % cls.__name__).split()))

  @classmethod
  def _getSpecializations(cls) -> Dict[Tuple[str, str], type]:
    """Gives the classes of the specializations of one root collected so
    far. Kept on the root itself: 'QMap' and 'QHash' have a table each."""
    root = cls._getRoot()
    if root.__dict__.get('__map_specializations__', None) is None:
      type.__setattr__(root, '__map_specializations__', dict())
    return root.__dict__['__map_specializations__']

  @classmethod
  def _getSpecialization(cls) -> type:
    """
    Gives the specialization a class of maps is of: the class
    itself, or the specialization it is built on.

    Raises
    ------

    TypeError
      The class is a root, which is of no specialization.
    """
    for one in cls.__mro__:
      if one.__dict__.get('__value_name__', None) is not None:
        return one
    infoSpec = """A map is of one kind, as QMap[int, QVariant]({...}).
    '%s' alone says nothing of what the map holds."""
    raise TypeError(' '.join((infoSpec % cls.__name__).split()))

  @classmethod
  def _getMadeSpecialization(cls) -> type:
    """
    Gives the specialization a class of maps is of, completed: it
    knows the class of its values and its rituals.

    A specialization a class body named before the class of its values was
    brought in knows only the name of that class. The file of the class
    is brought in here, and ends with 'createSpecialization', which completes
    the specialization. A specialization completed while the class of its
    keys or values was still waited for knows the placeholder of 'WAIT'
    for it: the class is brought in here, and takes its place.

    Raises
    ------

    TypeError
      The class is a root. Or no part of Qt has a class of the name, or
      its file completes no such specialization: Qt has no map of it.
    """
    kind = cls._getSpecialization()
    for name in (kind.__value_name__, kind.__key_name__):
      if kind.__value_class__ is not None:
        break
      partName, _, name = name.rpartition(':')
      top = name.partition('.')[0]
      for partName in (partName,) if partName else Rituals.getComponents():
        package = importlib.import_module('..%s' % partName, __package__)
        if top in package.__class_files__:
          getattr(package, top)
          break
        if top == partName:
          #  A class of the namespace that has the name of its part, as
          #  'Qt3DCore.QEntity': the package of the part is that
          #  namespace; see 'CuteSpace.findInPart'.
          try:
            CuteSpace.findInPart(partName, name)
          except AttributeError:
            continue
          break
    if kind.__value_class__ is None:
      infoSpec = """Qt has no '%s' that cutienator knows."""
      raise TypeError(infoSpec % kind.__name__)
    #  A side completed while its class was still waited for holds the
    #  placeholder 'WAIT' gave: the class takes its place once it is
    #  made, and it is made here when it is not.
    for side in ('__key_class__', '__value_class__'):
      held = type.__getattribute__(kind, '__dict__').get(side, None)
      waited = MetaCute.findPlaceholderName(held)
      if waited is None:
        continue
      if MetaCute.findLateClass(held) is held:
        CuteSpace._bringLateClass(waited)
      late = MetaCute.findLateClass(held)
      if late is not held:
        type.__setattr__(kind, side, late)
    return kind

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def __class_getitem__(cls, pair: Any) -> Any:
    """
    Gives the class of the maps of one specialization: 'QMap[int, QVariant]'.

    Parameters
    ----------

    pair : Any
      The keys and the values, each 'str' for text, 'int' or 'float'
      for Qt's 'int' and 'qreal', the name Qt writes another number by,
      as 'qsizetype', a cute class or enum, or the placeholder a 'WAIT'
      gives for one that is not brought in yet. A specialization no file
      completed yet is given by the names alone, and completed later.

    Raises
    ------

    TypeError
      A side is no side of a map, or a class of a side is another class
      of the name of the one the specialization holds, or the class
      subscripted is the specialization already.
    """
    root = cls._getRoot()
    if cls is not root:
      infoSpec = """'%s' is one specialization of a map already."""
      raise TypeError(infoSpec % cls.__name__)
    infoSpec = """Qt has no '%s[%s]' that cutienator knows."""
    if not isinstance(pair, tuple) or len(pair) != 2:
      raise TypeError(infoSpec % (cls.__name__, pair))
    key, value = (CuteNumber.nameOf(side) for side in pair)
    late = any(
        MetaCute.findPlaceholderName(side) is not None for side in pair)
    keyName = cls._findSideName(key)
    valueName = cls._findSideName(value)
    shown = '%s, %s' % (keyName or key, valueName or value)
    if keyName is None or valueName is None:
      raise TypeError(infoSpec % (cls.__name__, shown))
    kinds = cls._getSpecializations()
    if (keyName, valueName) not in kinds:
      #  Named by the names alone: a class body naming it may run before
      #  the file that completes it, also where the classes of its sides
      #  are made, which 'WAIT' then gives. Where no file completes it,
      #  its first use is refused; see '_getMadeSpecialization'.
      kinds[keyName, valueName] = cls._createNamedSpecialization(
          keyName, valueName)
    kind = kinds[keyName, valueName]
    for side, held in ((key, kind.__key_class__),
                       (value, kind.__value_class__)):
      held = MetaCute.findLateClass(held)
      if late or not isinstance(side, type) or held is None:
        continue
      if side not in (int, float, bool, str) and held is not side:
        #  Another class of the same name, as one of a program.
        raise TypeError(infoSpec % (cls.__name__, shown))
    return kind

  @classmethod
  def __cast_as__(cls, value: Any) -> Any:
    """
    Says what a signature naming one specialization of a map takes in the
    place of a map of that specialization: a dict of Python whose every key
    and value fits, or a list or tuple of such pairs. worktoy asks this when
    a call hands a function something else than a map of the
    specialization.

    Returns
    -------

    Any
      A new map of the specialization made of the dict, or 'NotImplemented'
      for anything else, and for a dict with a key or a value the template
      class does not hold, a number too large for its type among them.
    """
    return cls._makeOfPython(value, True)

  @classmethod
  def _makeOfPython(cls, value: Any, asItIs: bool) -> Any:
    """Makes a map of the specialization of one of Python, each item as it
    is or converted as C++ does; 'NotImplemented' where it cannot be. See
    '__cast_as__' and '__convert_as__'."""
    if cls.__value_name__ is None or not isinstance(
        value, (dict, list, tuple)):
      return NotImplemented
    try:
      return cls._takeAsItIs(value) if asItIs else cls(value)
    except (TypeError, OverflowError):
      return NotImplemented

  def __contains__(self, key: Any) -> bool:
    """Says whether the map has a key. What is no key of the specialization,
    a number its type of key cannot hold among them, is in no map of
    it."""
    try:
      return self.contains(key)
    except (TypeError, OverflowError):
      return False

  def __getitem__(self, key: Any) -> Any:
    """
    Gives the value at a key.

    Raises
    ------

    KeyError
      The map has no such key.
    """
    if key not in self:
      raise KeyError(key)
    return self.value(key)

  def __setitem__(self, key: Any, value: Any) -> None:
    """Puts a value at a key, in the place of the one '[key]' gives where
    there is one, as Qt's 'T &operator[](const Key &key)' lets C++ do.
    Refuses what 'insert' refuses."""
    self.insert(key, value)

  def __delitem__(self, key: Any) -> None:
    """
    Takes a key out, with every value at it.

    Raises
    ------

    KeyError
      The map has no such key.
    """
    if key not in self:
      raise KeyError(key)
    self._removeKey(key)

  def __iter__(self) -> Iterator:
    """Gives the keys, in the order Qt keeps them."""
    yield from self.keys()

  def __eq__(self, other: object) -> Any:
    """
    Says whether two maps hold equal keys with equal values, as Qt's 'bool
    QMap::operator==(const QMap &lhs, const QMap &rhs)'; a dict of Python is
    compared so too. The values of a key that is there more than once are the
    same ones in a QMultiHash, and in the same order in a QMultiMap.
    NotImplemented for anything that is no map. As a dict of Python, it has
    no hash: it can change.
    """
    if self is other:
      return True
    if not isinstance(other, (CuteMap, dict)):
      return NotImplemented
    if len(self) != len(other):
      return False
    told = self._equalInQt(other)
    if told is not None:
      return told
    if self._holdsOnce() and (
        isinstance(other, dict) or other._holdsOnce()):
      try:
        return all(key in other and other[key] == value
                   for key, value in self.items())
      except TypeError:
        #  A key that has no hash is in no dict of Python.
        return False
    given = [*other.items()]
    if self._getRoot().__map_pattern__ == 'QMultiMap':
      return [*self.items()] == given
    for mine in self.items():
      for place, pair in enumerate(given):
        if mine[0] == pair[0] and mine[1] == pair[1]:
          del given[place]
          break
      else:
        return False
    return True

  __hash__ = None

  def _holdsOnce(self) -> bool:
    """Says whether a key is in the map once at most: in all but a QMultiMap
    and a QMultiHash."""
    return not self._getRoot().__map_pattern__.startswith('QMulti')

  def __str__(self) -> str:
    """Shows the map as it is made: its specialization, its keys and
    values."""
    shown = ', '.join('%r: %s' % pair for pair in self.items())
    return '%s({%s})' % (self._getSpecialization().__name__, shown)

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _createNamedSpecialization(cls, keyName: str, valueName: str) -> type:
    """Makes the class of the maps of one specialization by the names of its
    keys and its values alone. 'createSpecialization' completes it."""
    root = cls._getRoot()
    pattern = root.__dict__['__map_pattern__']
    space = dict(
        __qt_class__='%s<%s, %s>' % (
            pattern, cls._cppOf(keyName), cls._cppOf(valueName)),
        __key_name__=keyName, __value_name__=valueName,
    )
    kindName = '%s[%s, %s]' % (root.__name__, keyName, valueName)
    return type(root)(kindName, (root,), space)

  @classmethod
  def createSpecialization(
      cls,
      keyClass: Any,
      valueClass: Any,
      crossing: str,
      name: Optional[str] = None,
      keyCrossing: Optional[str] = None,
      **rituals: str,
  ) -> type:
    """
    Completes the class of the maps of one specialization, making it first
    when no class body named it yet. The class files the dev tooling writes
    call this at their end, on the root, for a specialization whose rituals
    the class of the file has; QtCore's maps call it for the template
    classes of text and numbers alone.

    Parameters
    ----------

    keyClass : Any
      The keys: 'str' for text, 'int' or 'float' for Qt's 'int' and
      'qreal', the name Qt writes another number by, as 'qsizetype', or
      a cute class or enum.

    valueClass : Any
      The values, as the keys are given.

    crossing : str
      How one value crosses to C++: 'text', 'number', 'enum', 'value'
      for a copy, 'address' for the address of an object.

    name : Optional[str]
      The name Qt has for the specialization, as 'QVariantMap'. Without one
      the class is named as it is asked for: 'QMap[int, QVariant]'.

    keyCrossing : Optional[str]
      How one key crosses to C++, as 'crossing' says it of a value. Left
      out for text, a number and an enum, which the key says itself.

    **rituals : str
      The rituals of the map: 'make', 'put', 'size', 'key', 'value',
      'has', 'get' and 'drop'. Two of them are named 'key' and 'value',
      which is why the two classes above are not.

    Returns
    -------

    type
      The class of the specialization, which 'QMap[keyClass, valueClass]'
      gives.
    """
    kinds = cls._getSpecializations()
    keyName = cls._findSideName(keyClass)
    valueName = cls._findSideName(valueClass)
    if keyName is None or valueName is None:
      infoSpec = """A map of '%s' to '%s' cannot be made."""
      raise TypeError(infoSpec % (keyClass, valueClass))
    if keyCrossing is None:
      keyCrossing = cls._findSideCrossing(keyClass, keyName)
    if keyCrossing is None:
      infoSpec = """A map of '%s' to '%s' needs to be told how its keys
      cross: 'value' or 'address'."""
      raise TypeError(' '.join((infoSpec % (keyName, valueName)).split()))
    try:
      kind = kinds[keyName, valueName]
    except KeyError:
      kind = cls._createNamedSpecialization(keyName, valueName)
      kinds[keyName, valueName] = kind
    type.__setattr__(kind, '__key_class__',
                     cls._findSideClass(keyClass, keyName))
    type.__setattr__(kind, '__key_crossing__', keyCrossing)
    type.__setattr__(kind, '__value_class__',
                     cls._findSideClass(valueClass, valueName))
    type.__setattr__(kind, '__value_crossing__', crossing)
    type.__setattr__(kind, '__map_rituals__', rituals)
    type.__setattr__(kind, '__delete_ritual__', rituals['drop'])
    if name is not None:
      type.__setattr__(kind, '__name__', name)
      type.__setattr__(kind, '__qualname__', name)
    return kind

  @classmethod
  def _getPartName(cls) -> Optional[str]:
    """
    Gives the part of Qt the rituals of the specialization are run from:
    the part of the class that writes them, as 'MapExpert' of the dev
    tooling chooses it: that of its values where they are of a class
    or an enum, else that of its keys; QtCore for text and numbers
    alone, written by hand there. Of a root, QtCore.
    """
    if cls.__value_name__ is None:
      return super()._getPartName()
    kind = cls._getMadeSpecialization()
    for held, crossing in ((kind.__value_class__, kind.__value_crossing__),
                           (kind.__key_class__, kind.__key_crossing__)):
      if crossing not in (None, 'text', 'number'):
        return CuteMixin._findPartOf(held)
    return 'QtCore'

  @classmethod
  def _cuteOwning(cls, address: int) -> Any:
    """Gives a new map around a C++ map a ritual made for Python, as
    'CuteMixin._cuteOwning' does, completing the specialization first if need
    be."""
    cls._getMadeSpecialization()
    return super()._cuteOwning(address)

  @overload()
  def __init__(self) -> None:
    """Makes an empty map. The C++ map is made at the first use."""
    kind = self._getMadeSpecialization()
    make = kind.__map_rituals__['make']
    self._noteCreation(
        kind, lambda: Rituals.callFrom(kind._getPartName(), make))

  @overload(dict)
  def __init__(self, pairs: dict) -> None:
    """
    Makes a map of the keys and values of a dict of Python. Each is
    checked here, and the C++ map is made here, on the line that makes
    the map; see '_makeOf'.

    Raises
    ------

    TypeError
      A key or a value is not of what the specialization holds.

    OverflowError
      A whole number does not fit in its type of C++.
    """
    self._makeOf([*pairs.items()])

  @overload(object)
  @overload(list)
  @overload(tuple)
  def __init__(self, pairs: Any) -> None:
    """
    Makes a map of a list or tuple of pairs, or of anything else Python goes
    through that gives pairs, each a key and its value, in that order, for a
    key a dict of Python cannot hold, as a QByteArray, and for the values a
    QMultiMap or a QMultiHash holds at one key. Another map of Qt is copied
    so.

      QHash[QByteArray, QByteArray]([(QByteArray(b'k'), QByteArray(b'v'))])

    Each is checked here, and the C++ map is made here, on the line that
    makes the map; see '_makeOf'.

    Raises
    ------

    TypeError
      An entry is no pair, or a key or a value is not of what the
      specialization holds.

    OverflowError
      A whole number does not fit in its type of C++.
    """
    if isinstance(pairs, CuteMap):
      return self._makeOf(pairs._itemsToPut())
    pairs = self._elementsOf(pairs)
    for pair in pairs:
      if not isinstance(pair, (list, tuple)) or len(pair) != 2:
        infoSpec = """A map is made of pairs, each a key and its value,
        and '%r' is no pair."""
        raise TypeError(' '.join((infoSpec % (pair,)).split()))
    self._makeOf([(key, value) for key, value in pairs])

  def _copyToKeep(self) -> Any:
    """Gives a map of the specialization made of the keys and values of
    this one; see 'CuteMixin._copyToKeep'."""
    return type(self)(self._itemsToPut())

  def _itemsToPut(self) -> List[Tuple[Any, Any]]:
    """Gives each key with its value in the order in which they are put into
    another map for it to hold them as this one does: where a key has more
    than one, the last put in comes first."""
    return self.items() if self._holdsOnce() else self.items()[::-1]

  def _makeOf(self, pairs: list) -> None:
    """
    Makes the C++ map of the pairs, each checked here. Qt copies each
    key and value crossing as a value when it is put in, so the C++ map
    is made on this line, of each as it is now: a QByteArray changed
    after is not changed in the map, as in C++. A map of no pairs is
    made at its first use.

    A gap, as a part of Qt this machine does not have, fails where the
    map is first used, as every gap does, not here: the making raises
    'NotImplementedError' at each use from then on.
    """
    kind = self._getMadeSpecialization()
    rituals = kind.__map_rituals__
    #  A side that is a QByteArray takes Python's bytes; what is made of
    #  them is kept with the pairs.
    pairs = [(self._fitSide('key', key), self._fitSide('value', value))
             for key, value in pairs]
    handed = [
        (self._handKey(key), self._handValue(value))
        for key, value in pairs
    ]

    def create() -> int:
      """Makes the C++ map and puts each pair in."""
      partName = kind._getPartName()
      address = Rituals.callFrom(partName, rituals['make'])
      for key, value in handed:
        Rituals.callFrom(partName, rituals['put'], address, key, value)
      self.__kept_pairs__ = None
      return address

    self._noteCreation(kind, create)
    if not handed:
      return
    #  What was handed over for a key or a value may be the address of
    #  its C++ object, so the pairs are kept until the C++ map is made.
    self.__kept_pairs__ = pairs
    try:
      self._getUglySide()
    except NotImplementedError:
      #  A gap: the making is still noted, and raises the same at each
      #  use of the map; see above.
      return

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _fitSide(self, side: str, given: Any) -> Any:
    """Gives the QByteArray Python's bytes stand for as a key or a value,
    as 'side' says, where the map holds those there, a plain value as a
    QVariant where it holds QVariant, what C++ makes of anything else by
    itself, and else what was given; see '_fitPlain' and '_convertItem'.
    The caller keeps it until Qt has copied it."""
    kind = self._getMadeSpecialization()
    wanted = getattr(kind, '__%s_class__' % side)
    return self._convertItem(getattr(kind, '__%s_crossing__' % side),
                             wanted, self._fitPlain(wanted, given))

  def _handSide(self, side: str, given: Any, kept: bool = True) -> Any:
    """
    Turns a key or a value, as 'side' says ('key' or 'value'), into
    what the rituals of the map take in its place, and refuses one the
    specialization does not hold.

    Parameters
    ----------

    side : str
      'key' or 'value'.

    given : Any
      The key or the value.

    kept : bool
      Whether Qt keeps what it is handed, as 'insert' does. Qt keeps
      nothing of a key it only looks up, so one crossing by its address
      then stays Python's; see 'CuteMixin._addressOf'.

    Raises
    ------

    TypeError
      It is not of what the specialization holds. A 'bool' is no 'int' here.

    OverflowError
      It is a whole number its type of C++ cannot hold, which C++ would
      cut down.
    """
    kind = self._getMadeSpecialization()
    wanted = getattr(kind, '__%s_class__' % side)
    crossing = getattr(kind, '__%s_crossing__' % side)
    if wanted is float and isinstance(given, int) and not isinstance(
        given, bool):
      given = float(given)
    fits = isinstance(given, wanted)
    if wanted is not bool and isinstance(given, bool):
      fits = False
    if not fits:
      infoSpec = """A '%s' holds '%s' for its %ss and nothing else, but
      was handed '%s'."""
      info = infoSpec % (kind.__name__, wanted.__name__, side,
                         type(given).__name__)
      raise TypeError(' '.join(info.split()))
    if crossing == 'number':
      whole = CuteMap.__whole_types__.get(
          getattr(kind, '__%s_name__' % side), None)
      if whole is not None:
        CuteMixin._checkWhole(
            whole, given, "A '%s' was handed for a %s" % (
                kind.__name__, side))
    if crossing == 'value':
      return CuteMixin._valueOf(given)
    if crossing == 'address':
      return self._partOf(given, wanted, kept)
    if crossing == 'enum':
      return given.value
    return given

  def _handKey(self, key: Any, kept: bool = True) -> Any:
    """Gives a key as the rituals of the map take it; see
    '_handSide'."""
    return self._handSide('key', key, kept)

  def _handValue(self, value: Any) -> Any:
    """Gives a value as the rituals of the map take it; see
    '_handSide'."""
    return self._handSide('value', value)

  def _takeValue(self, given: Any) -> Any:
    """Gives the value a ritual of the map gave; see
    'CuteContainer._takeOf'."""
    return self._takeOf('value', given)

  def _call(self, role: str, *args: Any) -> Any:
    """Runs one ritual of the map on the C++ map."""
    ritual = self._getMadeSpecialization().__map_rituals__[role]
    return self.uglySide.call(ritual, *args)

  def _removeKey(self, key: Any) -> int:
    """Calls Qt's 'remove(const Key &key)', and gives how many values stood
    at the key. The key stays whose it is, as Qt keeps nothing of it."""
    key = self._fitSide('key', key)
    cell, kept = self._cellOf('key', self._handKey(key, kept=False))
    before = self.size()
    Rituals.callFrom(
        'QtCore', 'ritual_ZNK16QMetaAssociation9removeKeyEPvPKv',
        self._findMeta(), int(self.uglySide.getAddress()), cell)
    return before - self.size()

  def _blankOf(self, side: str) -> Any:
    """Gives a key or a value made from nothing, as C++ makes one: 0, an
    empty text, a 'QUrl()', or None for an object held by its address."""
    kind = self._getMadeSpecialization()
    crossing = getattr(kind, '__%s_crossing__' % side)
    if crossing == 'address':
      return None
    wanted = getattr(kind, '__%s_class__' % side)
    return wanted(0) if crossing == 'enum' else wanted()

  def _everyOf(self, side: str) -> List[Any]:
    """Gives every key or every value, as 'side' says, in the order Qt keeps
    them: from each to the next, or, for a map C++ has no QMetaAssociation
    of, as 'QMap[int, QEventPoint]', each counted from the first."""
    try:
      self._findMeta()
    except NotImplementedError:
      return [self._takeOf(side, self._call(side, place))
              for place in range(self.size())]
    return self._walk(side)

  def _endOf(self, side: str, last: bool) -> Any:
    """
    Gives the first or the last key or value of a map in the order of its
    keys.

    Raises
    ------

    KeyError
      The map is empty.
    """
    size = self.size()
    if not size:
      raise KeyError("This '%s' is empty." % type(self).__name__)
    return self._takeOf(side, self._call(side, size - 1 if last else 0))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def size(self) -> int:
    """Calls Qt's 'size() const': how many keys the map has."""
    return self._call('size')

  @overload(object)
  def contains(self, key: Any) -> bool:
    """
    Calls Qt's 'contains(const Key &key) const'. A key crossing by its
    address stays Python's, as Qt keeps nothing of it.

    Raises
    ------

    TypeError
      The key is not of the class of the keys.

    OverflowError
      The key is a whole number its type of C++ cannot hold.
    """
    key = self._fitSide('key', key)
    return self._call('has', self._handKey(key, kept=False))

  @overload(object)
  def value(self, key: Any) -> Any:
    """
    Calls Qt's 'value(const Key &key) const'. For a key the map does
    not have, Qt gives a value made from nothing; '[key]' raises
    'KeyError' there. A key crossing by its address stays Python's, as
    Qt keeps nothing of it.

    Raises
    ------

    TypeError
      The key is not of the class of the keys.

    OverflowError
      The key is a whole number its type of C++ cannot hold.
    """
    key = self._fitSide('key', key)
    given = self._call('get', self._handKey(key, kept=False))
    return self._takeValue(given)

  @overload(object, object)
  def value(self, key: Any, defaultValue: Any) -> Any:
    """Gives the value at a key, as Qt's 'T value(const Key &key, const T
    &defaultValue) const', and 'defaultValue' as it is for a key the map does
    not have. Refuses a key as the form above."""
    return self.value(key) if self.contains(key) else defaultValue

  @overload(object, object)
  def insert(self, key: Any, value: Any) -> None:
    """
    Calls Qt's 'insert(const Key &key, const T &value)': puts a value
    at a key, in the place of the one that was there; in a QMultiMap
    and a QMultiHash, beside it.

    Raises
    ------

    TypeError
      The key or the value is not of what the specialization holds.

    OverflowError
      The key or the value is a whole number its type of C++ cannot
      hold.
    """
    key = self._fitSide('key', key)
    value = self._fitSide('value', value)
    self._call('put', self._handKey(key), self._handValue(value))

  @overload(object)
  def insert(self, pairs: Any) -> None:
    """Puts every key and value of another map, of a dict or of a list of
    pairs in, as Qt's 'void insert(const QMap<Key, T> &map)'. Refuses what
    the form above refuses, before one is put in."""
    given = self._getSpecialization()(pairs)
    for key, value in given._itemsToPut():
      self.insert(key, value)

  @overload(object)
  def remove(self, key: Any) -> int:
    """Takes a key out, with every value at it, and gives how many there
    were, as Qt's 'size_type remove(const Key &key)'. TypeError and
    OverflowError for a key the map cannot hold."""
    return self._removeKey(key)

  def removeIf(self, pred: Callable) -> int:
    """Takes out every key and value for which a function gives true, and
    gives how many there were, as Qt's 'template <typename Predicate>
    size_type removeIf(Predicate pred)'. The function is called once with
    each key and its value, before the first is taken out."""
    gone = [key for key, value in self.items() if pred(key, value)]
    return sum(self._removeKey(key) for key in gone)

  def take(self, key: Any) -> Any:
    """Takes a key out and gives the value that stood at it, as Qt's 'T
    take(const Key &key)': for a key the map does not have one made from
    nothing, as 'value' does."""
    given = self.value(key)
    self._removeKey(key)
    return given

  @overload()
  def keys(self) -> List[Any]:
    """Gives the keys as a list of Python, in the order Qt keeps
    them."""
    return self._everyOf('key')

  @overload(object)
  def keys(self, value: Any) -> List[Any]:
    """Gives the keys at which a value stands, as Qt's 'QList<Key> keys(const
    T &value) const'. Values are compared by '==' as Python has it."""
    value = self._fitSide('value', value)
    return [key for key, held in self.items() if held == value]

  @overload(object)
  def key(self, value: Any) -> Any:
    """Gives the first key at which a value stands, as Qt's 'Key key(const T
    &value) const': one made from nothing, as 0 or an empty text, where it
    stands at none."""
    for key in self.keys(value):
      return key
    return self._blankOf('key')

  @overload(object, object)
  def key(self, value: Any, defaultKey: Any) -> Any:
    """Gives the first key at which a value stands, as Qt's 'Key key(const T
    &value, const Key &defaultKey) const', and 'defaultKey' as it is where it
    stands at none."""
    for key in self.keys(value):
      return key
    return defaultKey

  @overload()
  def values(self) -> List[Any]:
    """Gives the values as a list of Python, in the order of 'keys'."""
    return self._everyOf('value')

  def items(self) -> List[Tuple[Any, Any]]:
    """Gives each key with its value, in the order of 'keys'."""
    return [*zip(self.keys(), self.values())]

  @overload()
  def count(self) -> int:
    """Gives what 'size' gives, as Qt's 'size_type count() const'."""
    return self.size()

  @overload(object)
  def count(self, key: Any) -> int:
    """Gives how many values stand at a key, as Qt's 'size_type count(const
    Key &key) const'."""
    return 1 if self.contains(key) else 0

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What a dict of Python has and Qt's maps have under another name or not
  #  at all, by hand on 2026-12-23 (the ledger's P230).
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def get(self, key: Any, default: Any = None) -> Any:
    """Gives the value at a key, or 'default' as it is where the map has no
    such key, as a dict of Python."""
    return self[key] if key in self else default

  def pop(self, key: Any, *default: Any) -> Any:
    """Takes a key out and gives its value, as a dict of Python. For a key
    the map does not have it gives 'default', and raises KeyError with
    none."""
    if len(default) > 1:
      raise TypeError('pop() takes a key and at most one default')
    if key not in self:
      if default:
        return default[0]
      raise KeyError(key)
    return self.take(key)

  def setdefault(self, key: Any, default: Any) -> Any:
    """Gives the value at a key, once 'default' was put there if the map did
    not have the key, as a dict of Python."""
    if key not in self:
      self[key] = default
    return self[key]

  def update(self, pairs: Any = (), **more: Any) -> None:
    """Puts each value of another map, of a dict or of some pairs at its key,
    as a dict of Python."""
    for key in (*(pairs if hasattr(pairs, 'keys') else ()),):
      self[key] = pairs[key]
    if not hasattr(pairs, 'keys'):
      for key, value in pairs:
        self[key] = value
    for key, value in more.items():
      self[key] = value

  def copy(self) -> Any:
    """Gives a new map of the same keys and values, as a dict of Python."""
    return self._copyToKeep()
