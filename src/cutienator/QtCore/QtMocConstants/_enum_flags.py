"""
EnumFlags is the enumerating class of 'QtMocConstants::EnumFlags' of Qt,
which Qt writes in the namespace 'QtMocConstants'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class EnumFlags(CuteNum, inside='QtMocConstants'):
  """
  The enum 'QtMocConstants::EnumFlags' of Qt, with the 3 names Qt gives in
  it.
  """

  EnumIsFlag = Kee[int](1)
  EnumIsScoped = Kee[int](2)
  EnumIs64Bit = Kee[int](64)
