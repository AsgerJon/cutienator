"""
CameraPreset is the enumerating class of 'QtGraphs3D::CameraPreset' of Qt,
which Qt writes in the namespace 'QtGraphs3D'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class CameraPreset(CuteNum, scoped=True, inside='QtGraphs3D'):
  """
  The enum 'QtGraphs3D::CameraPreset' of Qt, with the 25 names Qt gives in
  it. C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  NoPreset = Kee[int](0)
  FrontLow = Kee[int](1)
  Front = Kee[int](2)
  FrontHigh = Kee[int](3)
  LeftLow = Kee[int](4)
  Left = Kee[int](5)
  LeftHigh = Kee[int](6)
  RightLow = Kee[int](7)
  Right = Kee[int](8)
  RightHigh = Kee[int](9)
  BehindLow = Kee[int](10)
  Behind = Kee[int](11)
  BehindHigh = Kee[int](12)
  IsometricLeft = Kee[int](13)
  IsometricLeftHigh = Kee[int](14)
  IsometricRight = Kee[int](15)
  IsometricRightHigh = Kee[int](16)
  DirectlyAbove = Kee[int](17)
  DirectlyAboveCW45 = Kee[int](18)
  DirectlyAboveCCW45 = Kee[int](19)
  FrontBelow = Kee[int](20)
  LeftBelow = Kee[int](21)
  RightBelow = Kee[int](22)
  BehindBelow = Kee[int](23)
  DirectlyBelow = Kee[int](24)
