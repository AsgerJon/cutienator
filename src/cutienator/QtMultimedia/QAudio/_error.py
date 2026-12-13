"""
Error is the enumerating class of 'QAudio::Error' of Qt, which Qt writes in
the namespace 'QAudio'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class Error(CuteNum, inside='QAudio'):
  """The enum 'QAudio::Error' of Qt, with the 5 names Qt gives in it."""

  NoError = Kee[int](0)
  OpenError = Kee[int](1)
  IOError = Kee[int](2)
  UnderrunError = Kee[int](3)
  FatalError = Kee[int](4)
