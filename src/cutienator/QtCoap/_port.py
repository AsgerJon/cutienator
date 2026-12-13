"""
Port is the enumerating class of 'QtCoap::Port' of Qt, which Qt writes in the
namespace 'QtCoap'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class Port(CuteNum, inside='QtCoap'):
  """The enum 'QtCoap::Port' of Qt, with the 2 names Qt gives in it."""

  DefaultPort = Kee[int](5683)
  DefaultSecurePort = Kee[int](5684)
