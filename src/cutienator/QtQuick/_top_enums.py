"""
The 2 enums Qt writes at the top of QtQuick, inside no class and no
namespace, each a class here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QSGCustomEvents(CuteNum):
  """The enum 'QSGCustomEvents' of Qt, with the 7 names Qt gives in it."""

  WM_Obscure = Kee[int](1001)
  WM_RequestSync = Kee[int](1002)
  WM_Exposed = Kee[int](1003)
  WM_TryRelease = Kee[int](1004)
  WM_Grab = Kee[int](1005)
  WM_PostJob = Kee[int](1006)
  WM_ReleaseSwapchain = Kee[int](1007)


class QSGRenderLoopType(CuteNum):
  """The enum 'QSGRenderLoopType' of Qt, with the 2 names Qt gives in it."""

  BasicRenderLoop = Kee[int](0)
  ThreadedRenderLoop = Kee[int](1)
