"""
QMultiHash stands for Qt's QMultiHash.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from ..cute import CuteMultiMap


class QMultiHash(CuteMultiMap):
  """
  Qt's QMultiHash: one or more values at each of its keys, in no order
  of the keys. Qt has one class of QMultiHash for each type of key and
  value, and 'QMultiHash[QByteArray, QByteArray]' is one such
  specialization, which C++ writes 'QMultiHash<QByteArray, QByteArray>', as
  'QHttpHeaders.toMultiHash' gives.

  This file is written by hand: Qt's QMultiHash is a pattern for
  classes and no class the dev tooling reads. What it does is in
  'cutienator.cute.CuteMap', which it shares with 'QMap', 'QHash' and
  'QMultiMap', and in 'CuteMultiMap', which it shares with 'QMultiMap'. As in
  Qt, a QMultiHash is no QHash.

  What to expect
  --------------

  - 'insert' puts a value beside those at the key, as Qt's does; '[key] =
    value' and 'replace' put it in the place of the one put in last.
  - 'take' takes the one put in last out, 'remove' and 'del' all of them.
  - 'keys', 'values' and 'items' give each key once for each value at
    it, as Qt goes through them; '[key]' and 'value' give the one Qt's
    'value(key)' gives.

  Where the specializations come from
  ------------------------------------

  A specialization is completed at the end of the file of the class
  whose rituals it has, by 'QMultiHash.createSpecialization', as for 'QHash'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for, which makes it a root; see
  #  'CuteMap'.
  __map_pattern__ = 'QMultiHash'
