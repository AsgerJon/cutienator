"""
MulticastGroup is the enumerating class of 'QtCoap::MulticastGroup' of Qt,
which Qt writes in the namespace 'QtCoap'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class MulticastGroup(CuteNum, scoped=True, inside='QtCoap'):
  """
  The enum 'QtCoap::MulticastGroup' of Qt, with the 3 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  AllCoapNodesIPv4 = Kee[int](0)
  AllCoapNodesIPv6LinkLocal = Kee[int](1)
  AllCoapNodesIPv6SiteLocal = Kee[int](2)
