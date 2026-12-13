"""
State is the enumerating class of 'QAudio::State' of Qt, which Qt writes in
the namespace 'QAudio'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class State(CuteNum, inside='QAudio'):
  """The enum 'QAudio::State' of Qt, with the 4 names Qt gives in it."""

  ActiveState = Kee[int](0)
  SuspendedState = Kee[int](1)
  StoppedState = Kee[int](2)
  IdleState = Kee[int](3)
