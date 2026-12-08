"""
The 3 enums Qt writes at the top of QtCanvasPainter, inside no class and no
namespace, each a class here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QCCommand(CuteNum):
  """The enum 'QCCommand' of Qt, with the 6 names Qt gives in it."""

  MoveTo = Kee[int](0)
  LineTo = Kee[int](1)
  BezierTo = Kee[int](2)
  Close = Kee[int](3)
  WindingCW = Kee[int](4)
  WindingCCW = Kee[int](5)


class QCTextureFormat(CuteNum):
  """The enum 'QCTextureFormat' of Qt, with the 2 names Qt gives in it."""

  TextureFormatAlpha = Kee[int](0)
  TextureFormatRGBA = Kee[int](1)


class QCanvasBrushType(CuteNum):
  """The enum 'QCanvasBrushType' of Qt, with the 9 names Qt gives in it."""

  BrushColor = Kee[int](0)
  BrushLinearGradient = Kee[int](1)
  BrushRadialGradient = Kee[int](2)
  BrushConicalGradient = Kee[int](3)
  BrushBoxGradient = Kee[int](4)
  BrushBoxShadow = Kee[int](5)
  BrushImage = Kee[int](6)
  BrushGrid = Kee[int](7)
  BrushRadialGradientExtended = Kee[int](8)
