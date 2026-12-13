"""
DrawingHint is the enumerating class of 'QDrawBorderPixmap::DrawingHint' of
Qt, which Qt writes in the namespace 'QDrawBorderPixmap'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class DrawingHint(CuteFlags, inside='QDrawBorderPixmap'):
  """
  The flags enum 'QDrawBorderPixmap::DrawingHint' of Qt, with the 13 names Qt
  gives in it. Qt names the type of its combinations
  'QDrawBorderPixmap::DrawingHints'.
  """

  OpaqueTopLeft = 0x1
  OpaqueTop = 0x2
  OpaqueTopRight = 0x4
  OpaqueLeft = 0x8
  OpaqueCenter = 0x10
  OpaqueRight = 0x20
  OpaqueBottomLeft = 0x40
  OpaqueBottom = 0x80
  OpaqueBottomRight = 0x100
  OpaqueCorners = 0x145
  OpaqueEdges = 0xaa
  OpaqueFrame = 0x1ef
  OpaqueAll = 0x1ff


#  The name Qt has for the combinations of DrawingHint,
#  'QDrawBorderPixmap::DrawingHints'.
DrawingHints = DrawingHint
