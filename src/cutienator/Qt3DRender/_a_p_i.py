"""
API is the enumerating class of 'Qt3DRender::API' of Qt, which Qt writes in
the namespace 'Qt3DRender'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class API(CuteNum, scoped=True, inside='Qt3DRender'):
  """
  The enum 'Qt3DRender::API' of Qt, with the 6 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  OpenGL = Kee[int](0)
  Vulkan = Kee[int](1)
  DirectX = Kee[int](2)
  Metal = Kee[int](3)
  RHI = Kee[int](4)
  Null = Kee[int](5)
