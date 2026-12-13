"""
Orientation is the enumerating class of 'Qt::Orientation' of Qt, which Qt
writes in the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class Orientation(CuteFlags, inside='Qt'):
  """
  The flags enum 'Qt::Orientation' of Qt, with the 2 names Qt gives in it. Qt
  names the type of its combinations 'Qt::Orientations'.
  """

  Horizontal = 0x1
  Vertical = 0x2


#  The name Qt has for the combinations of Orientation, 'Qt::Orientations'.
Orientations = Orientation
