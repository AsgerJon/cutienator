"""
QHash stands for Qt's QHash.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class QHash(CuteMap):
  """
  Qt's QHash: a value at each of its keys, kept in no order. Qt
  has one class of QHash for each type of key and value, and
  'QHash[int, QByteArray]' is one such specialization, which C++
  writes 'QHash<int, QByteArray>'.

    found = QHash[int, QByteArray]({1: QByteArray(b'a')})
    len(found), found[1], 1 in found

  This file is written by hand: Qt's QHash is a pattern for classes
  and no class the dev tooling reads. Everything it does is in
  'cutienator.cute.CuteMap', which it shares with 'QMap'. The two
  are apart, as in Qt: a QHash is no QMap.

  Where the specializations come from
  ------------------------------------

  A specialization is completed at the end of the file of the class of its
  values, by 'QHash.createSpecialization': the file of QByteArray ends with
  the making of 'QHash[int, QByteArray]'. Qt has a name of its own for one
  template class: 'QVariantHash' is 'QHash[str, QVariant]'. The
  specializations of numbers and text alone, 'QHash[int, int]', 'QHash[int,
  str]' and "QHash['qsizetype', 'qsizetype']", are completed here, their
  rituals being QtCore's by hand ('q_map_of_numbers_and_text.cpp').
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for, which makes it a root; see
  #  'CuteMap'.
  __map_pattern__ = 'QHash'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(object)
  def remove(self, key: Any) -> bool:
    """Takes a key out and says whether it was there, as Qt's 'bool
    QHash::remove(const Key &key)'. TypeError and OverflowError for a key the
    map cannot hold."""
    return self._removeKey(key) > 0


#  Qt's 'QHash<int, int>', whose rituals QtCore has by hand.
QHash.createSpecialization(
    int, int, 'number',
    make='ritual_map_make_QHash_int_int',
    put='ritual_map_put_QHash_int_int',
    size='ritual_map_size_QHash_int_int',
    key='ritual_map_key_QHash_int_int',
    value='ritual_map_value_QHash_int_int',
    has='ritual_map_has_QHash_int_int',
    get='ritual_map_get_QHash_int_int',
    drop='ritual_map_drop_QHash_int_int',
)


#  Qt's 'QHash<int, QString>', whose rituals QtCore has by hand.
QHash.createSpecialization(
    int, str, 'text',
    make='ritual_map_make_QHash_int_QString',
    put='ritual_map_put_QHash_int_QString',
    size='ritual_map_size_QHash_int_QString',
    key='ritual_map_key_QHash_int_QString',
    value='ritual_map_value_QHash_int_QString',
    has='ritual_map_has_QHash_int_QString',
    get='ritual_map_get_QHash_int_QString',
    drop='ritual_map_drop_QHash_int_QString',
)


#  Qt's 'QHash<qsizetype, qsizetype>', whose rituals QtCore has by hand.
QHash.createSpecialization(
    'qsizetype', 'qsizetype', 'number',
    make='ritual_map_make_QHash_qsizetype_qsizetype',
    put='ritual_map_put_QHash_qsizetype_qsizetype',
    size='ritual_map_size_QHash_qsizetype_qsizetype',
    key='ritual_map_key_QHash_qsizetype_qsizetype',
    value='ritual_map_value_QHash_qsizetype_qsizetype',
    has='ritual_map_has_QHash_qsizetype_qsizetype',
    get='ritual_map_get_QHash_qsizetype_qsizetype',
    drop='ritual_map_drop_QHash_qsizetype_qsizetype',
)
