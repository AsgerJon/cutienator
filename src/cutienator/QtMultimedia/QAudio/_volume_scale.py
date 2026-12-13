"""
VolumeScale is the enumerating class of 'QAudio::VolumeScale' of Qt, which Qt
writes in the namespace 'QAudio'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class VolumeScale(CuteNum, inside='QAudio'):
  """
  The enum 'QAudio::VolumeScale' of Qt, with the 4 names Qt gives in it.
  """

  LinearVolumeScale = Kee[int](0)
  CubicVolumeScale = Kee[int](1)
  LogarithmicVolumeScale = Kee[int](2)
  DecibelVolumeScale = Kee[int](3)
