"""
QMultiMap stands for Qt's QMultiMap.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMultiMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class QMultiMap(CuteMultiMap):
  """
  Qt's QMultiMap: one or more values at each of its keys, kept in the
  order of the keys. Qt has one class of QMultiMap for each type of key
  and value, and 'QMultiMap[QByteArray, QByteArray]' is one such
  specialization, which C++ writes 'QMultiMap<QByteArray, QByteArray>'.

    headers = QMultiMap[int, str]({1: 'a'})
    headers.insert(1, 'b')
    headers.items()                # [(1, 'b'), (1, 'a')]

  This file is written by hand: Qt's QMultiMap is a pattern for classes
  and no class the dev tooling reads. What it does is in
  'cutienator.cute.CuteMap', which it shares with 'QMap', 'QHash' and
  'QMultiHash', and in 'CuteMultiMap', which it shares with 'QMultiHash'. As
  in Qt, a QMultiMap is no QMap.

  What to expect
  --------------

  - 'insert' puts a value beside those at the key, as Qt's does; '[key] =
    value' and 'replace' put it in the place of the one put in last.
  - 'take' takes the one put in last out, 'remove' and 'del' all of them.
  - 'keys', 'values' and 'items' give each key once for each value at
    it, as Qt goes through them; '[key]' and 'value' give the one Qt's
    'value(key)' gives, the one put in last.

  Where the specializations come from
  ------------------------------------

  A specialization is completed at the end of the file of the class whose
  rituals it has, by 'QMultiMap.createSpecialization', as for 'QMap'. The
  template class of numbers and text alone, 'QMultiMap[int, str]', is
  completed here, its rituals being QtCore's by hand
  ('q_map_of_numbers_and_text.cpp').
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for, which makes it a root; see
  #  'CuteMap'.
  __map_pattern__ = 'QMultiMap'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def firstKey(self) -> Any:
    """Gives the smallest key, as Qt's 'const Key &QMultiMap::firstKey()
    const'. KeyError where the map is empty."""
    return self._endOf('key', False)

  def lastKey(self) -> Any:
    """Gives the largest key, as Qt's 'const Key &QMultiMap::lastKey()
    const'. KeyError where the map is empty."""
    return self._endOf('key', True)

  def first(self) -> Any:
    """Gives the first value, that of the smallest key, as Qt's 'const T
    &QMultiMap::first() const'. KeyError where the map is empty."""
    return self._endOf('value', False)

  def last(self) -> Any:
    """Gives the last value, that of the largest key, as Qt's 'const T
    &QMultiMap::last() const'. KeyError where the map is empty."""
    return self._endOf('value', True)


#  Qt's 'QMultiMap<int, QString>', whose rituals QtCore has by hand.
QMultiMap.createSpecialization(
    int, str, 'text',
    make='ritual_map_make_QMultiMap_int_QString',
    put='ritual_map_put_QMultiMap_int_QString',
    size='ritual_map_size_QMultiMap_int_QString',
    key='ritual_map_key_QMultiMap_int_QString',
    value='ritual_map_value_QMultiMap_int_QString',
    has='ritual_map_has_QMultiMap_int_QString',
    get='ritual_map_get_QMultiMap_int_QString',
    drop='ritual_map_drop_QMultiMap_int_QString',
)
