"""
Modifier is the enumerating class of 'Qt::Modifier' of Qt, which Qt writes in
the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class Modifier(CuteFlags, number='unsigned int', inside='Qt'):
  """
  The flags enum 'Qt::Modifier' of Qt, with the 5 names Qt gives in it. Qt
  names the type of its combinations 'Qt::Modifiers'.
  """

  META = 0x10000000
  SHIFT = 0x2000000
  CTRL = 0x4000000
  ALT = 0x8000000
  MODIFIER_MASK = 0xfe000000


#  The name Qt has for the combinations of Modifier, 'Qt::Modifiers'.
Modifiers = Modifier
