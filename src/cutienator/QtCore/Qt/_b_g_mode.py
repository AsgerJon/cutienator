"""
BGMode is the enumerating class of 'Qt::BGMode' of Qt, which Qt writes in the
namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class BGMode(CuteNum, inside='Qt'):
  """The enum 'Qt::BGMode' of Qt, with the 2 names Qt gives in it."""

  TransparentMode = Kee[int](0)
  OpaqueMode = Kee[int](1)
