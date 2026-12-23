"""
CuteMultiMap is what the cute QMultiMap and the cute QMultiHash have in
common.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..occult import Rituals
from . import CuteMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Optional


class CuteMultiMap(CuteMap):
  """
  What QMultiMap and QMultiHash have in common, in which a key may have more
  than one value: the last put in comes first, and is the one '[key]' and
  'value' give. What they share with every map is in 'CuteMap'. You never use
  this class by name.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __setitem__(self, key: Any, value: Any) -> None:
    """Puts a value in the place of the one '[key]' gives, or at a key that
    has none; see 'replace'. Further values at the key stay."""
    self.replace(key, value)

  def __add__(self, other: Any) -> Any:
    """Gives a new map of what either of two holds, as Qt's 'operator+'."""
    if not isinstance(other, CuteMap):
      return NotImplemented
    return self._copyToKeep().unite(other)

  def __iadd__(self, other: Any) -> Any:
    """Puts what another map holds in, as Qt's 'operator+='."""
    return self.unite(other)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _putBack(self, key: Any, values: List[Any]) -> None:
    """Has a key stand with these values alone, the one put in last
    first."""
    self._removeKey(key)
    for value in reversed(values):
      #  An address of nothing may stand there as well.
      handed = None
      if value is not None:
        handed = self._handSide('value', value, False)
      self._call('put', self._handKey(key), handed)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(object)
  def values(self, key: Any) -> List[Any]:
    """Gives the values at a key as a list of Python, as Qt's 'QList<T>
    values(const Key &key) const': the one put in last first."""
    key = self._fitSide('key', key)
    if not self.contains(key):
      return []
    return [value for held, value in self.items() if held == key]

  def uniqueKeys(self) -> List[Any]:
    """Gives each key once, as a list of Python, as Qt's 'QList<Key>
    uniqueKeys() const'."""
    out = []
    for key in self.keys():
      #  The values of one key stand beside each other.
      if not out or out[-1] != key:
        out.append(key)
    return out

  @overload(object)
  def count(self, key: Any) -> int:
    """Gives how many values stand at a key, as Qt's 'size_type count(const
    Key &key) const'."""
    return len(self.values(key))

  @overload(object, object)
  def count(self, key: Any, value: Any) -> int:
    """Gives how many times a value stands at a key, as Qt's 'size_type
    count(const Key &key, const T &value) const'."""
    value = self._fitSide('value', value)
    return sum(1 for held in self.values(key) if held == value)

  @overload(object, object)
  def contains(self, key: Any, value: Any) -> bool:
    """Says whether a value stands at a key, as Qt's 'bool contains(const Key
    &key, const T &value) const'."""
    return self.count(key, value) > 0

  def replace(self, key: Any, value: Any) -> None:
    """Puts a value in the place of the one put in last at a key, as Qt's
    'iterator replace(const Key &key, const T &value)', or at a key that has
    none. Refuses what 'insert' refuses."""
    if not self.contains(key):
      return self.insert(key, value)
    key, value = self._fitSide('key', key), self._fitSide('value', value)
    at, keptKey = self._cellOf('key', self._handKey(key, kept=False))
    to, keptValue = self._cellOf('value', self._handValue(value))
    meta, address = self._findMeta(), int(self.uglySide.getAddress())
    spot = Rituals.callFrom(
        'QtCore', 'ritual_ZNK16QMetaAssociation19createIteratorAtKeyEPvPKv',
        meta, address, at)
    try:
      Rituals.callFrom(
          'QtCore',
          'ritual_ZNK16QMetaAssociation19setMappedAtIteratorEPKvS1_', meta,
          spot, to)
    finally:
      Rituals.callFrom(
          'QtCore', 'ritual_ZNK14QMetaContainer15destroyIteratorEPKv', meta,
          spot)

  @overload(object, object)
  def remove(self, key: Any, value: Any) -> int:
    """Takes a value out at a key, as many times as it stands there, and
    gives how many that were, as Qt's 'size_type remove(const Key &key, const
    T &value)'. Other values at the key stay."""
    value = self._fitSide('value', value)
    held = self.values(key)
    stay = [one for one in held if not one == value]
    if len(stay) < len(held):
      self._putBack(self._fitSide('key', key), stay)
    return len(held) - len(stay)

  def removeIf(self, pred: Callable) -> int:
    """Takes out every key and value for which a function gives true, and
    gives how many there were, as Qt's 'template <typename Predicate>
    size_type removeIf(Predicate pred)'. The function is called once with
    each key and its value, before the first is taken out."""
    stay, before = [], self.size()
    for key, value in self.items():
      if not stay or stay[-1][0] != key:
        stay.append((key, [], []))
      stay[-1][2 if pred(key, value) else 1].append(value)
    for key, kept, gone in stay:
      if gone:
        self._putBack(key, kept)
    return before - self.size()

  def take(self, key: Any) -> Any:
    """Takes the value put in last at a key out and gives it, as Qt's 'T
    take(const Key &key)': for a key the map does not have one made from
    nothing. Further values at the key stay."""
    held = self.values(key)
    if not held:
      return self._blankOf('value')
    self._putBack(self._fitSide('key', key), held[1:])
    return held[0]

  def unite(self, other: Any) -> Any:
    """Puts what another map holds in, beside what is there, and gives this
    one, as Qt's 'unite(const QMultiMap &other)'."""
    self.insert(other)
    return self
