"""
MetaDataFlags is the enumerating class of 'QtMocConstants::MetaDataFlags' of
Qt, which Qt writes in the namespace 'QtMocConstants'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class MetaDataFlags(CuteNum, inside='QtMocConstants'):
  """
  The enum 'QtMocConstants::MetaDataFlags' of Qt, with the 3 names Qt gives
  in it.
  """

  IsUnresolvedType = Kee[int](2147483648)
  TypeNameIndexMask = Kee[int](2147483647)
  IsUnresolvedSignal = Kee[int](1879048192)
