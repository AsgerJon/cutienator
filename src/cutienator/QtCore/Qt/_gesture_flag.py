"""
GestureFlag is the enumerating class of 'Qt::GestureFlag' of Qt, which Qt
writes in the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class GestureFlag(CuteFlags, inside='Qt'):
  """
  The flags enum 'Qt::GestureFlag' of Qt, with the 3 names Qt gives in it. Qt
  names the type of its combinations 'Qt::GestureFlags'.
  """

  DontStartGestureOnChildren = 0x1
  ReceivePartialGestures = 0x2
  IgnoredGesturesPropagateToParent = 0x4


#  The name Qt has for the combinations of GestureFlag, 'Qt::GestureFlags'.
GestureFlags = GestureFlag
