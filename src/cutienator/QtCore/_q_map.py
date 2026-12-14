"""
QMap stands for Qt's QMap.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from ..cute import CuteMap


class QMap(CuteMap):
  """
  Qt's QMap: a value at each of its keys, kept in the order of the keys. Qt
  has one class of QMap for each type of key and value, and
  'QMap[int, QVariant]' is one such specialization, which C++
  writes 'QMap<int, QVariant>'.

    found = QMap[int, QVariant]({1: QVariant('a')})
    len(found), found[1], 1 in found

  This file is written by hand: Qt's QMap is a pattern for classes
  and no class the dev tooling reads. Everything it does is in
  'cutienator.cute.CuteMap', which it shares with 'QHash'. The two
  are apart, as in Qt: a QMap is no QHash.

  Where the specializations come from
  ------------------------------------

  A specialization is completed at the end of the file of the class
  of its values, by 'QMap.createSpecialization': the file of QVariant ends
  with the making of 'QMap[int, QVariant]'.
  Qt has a name of its own for one specialization: 'QVariantMap' is
  'QMap[str, QVariant]'.
  The specialization of text alone, 'QMap[str, str]', is completed here, its
  rituals being QtCore's by hand ('q_map_of_numbers_and_text.cpp'), and
  so is that of numbers alone, 'QMap[int, int]', which
  'QShader.NativeShaderInfo' of QtGui holds.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for, which makes it a root; see
  #  'CuteMap'.
  __map_pattern__ = 'QMap'


#  Qt's 'QMap<QString, QString>', whose rituals QtCore has by hand
#  ('q_map_of_numbers_and_text.cpp'): neither side is a class.
QMap.createSpecialization(
    str, str, 'text',
    make='ritual_map_make_QMap_QString_QString',
    put='ritual_map_put_QMap_QString_QString',
    size='ritual_map_size_QMap_QString_QString',
    key='ritual_map_key_QMap_QString_QString',
    value='ritual_map_value_QMap_QString_QString',
    has='ritual_map_has_QMap_QString_QString',
    get='ritual_map_get_QMap_QString_QString',
    drop='ritual_map_drop_QMap_QString_QString',
)


#  Qt's 'QMap<int, int>', whose rituals QtCore has by hand (added
#  2026-12-14): neither side is a class. Qt holds one in the struct
#  'QShader::NativeShaderInfo' of QtGui.
QMap.createSpecialization(
    int, int, 'number',
    make='ritual_map_make_QMap_int_int',
    put='ritual_map_put_QMap_int_int',
    size='ritual_map_size_QMap_int_int',
    key='ritual_map_key_QMap_int_int',
    value='ritual_map_value_QMap_int_int',
    has='ritual_map_has_QMap_int_int',
    get='ritual_map_get_QMap_int_int',
    drop='ritual_map_drop_QMap_int_int',
)
