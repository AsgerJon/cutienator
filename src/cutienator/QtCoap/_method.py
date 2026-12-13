"""
Method is the enumerating class of 'QtCoap::Method' of Qt, which Qt writes in
the namespace 'QtCoap'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class Method(CuteNum, scoped=True, inside='QtCoap'):
  """
  The enum 'QtCoap::Method' of Qt, with the 6 names Qt gives in it. C++ keeps
  these names inside the enum, so the class that holds the enum does not have
  them.
  """

  Invalid = Kee[int](0)
  Get = Kee[int](1)
  Post = Kee[int](2)
  Put = Kee[int](3)
  Delete = Kee[int](4)
  Other = Kee[int](5)
