"""
CallMode is the enumerating class of 'QDBus::CallMode' of Qt, which Qt writes
in the namespace 'QDBus'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class CallMode(CuteNum, inside='QDBus'):
  """The enum 'QDBus::CallMode' of Qt, with the 4 names Qt gives in it."""

  NoBlock = Kee[int](0)
  Block = Kee[int](1)
  BlockWithGui = Kee[int](2)
  AutoDetect = Kee[int](3)
