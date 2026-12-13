"""
SecurityMode is the enumerating class of 'QtCoap::SecurityMode' of Qt, which
Qt writes in the namespace 'QtCoap'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class SecurityMode(CuteNum, scoped=True, inside='QtCoap'):
  """
  The enum 'QtCoap::SecurityMode' of Qt, with the 4 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  NoSecurity = Kee[int](0)
  PreSharedKey = Kee[int](1)
  RawPublicKey = Kee[int](2)
  Certificate = Kee[int](3)
