"""
Version is the enumerating class of 'QWebSocketProtocol::Version' of Qt,
which Qt writes in the namespace 'QWebSocketProtocol'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class Version(CuteNum, inside='QWebSocketProtocol'):
  """
  The enum 'QWebSocketProtocol::Version' of Qt, with the 9 names Qt gives in
  it.
  """

  VersionUnknown = Kee[int](-1)
  Version0 = Kee[int](0)
  Version4 = Kee[int](4)
  Version5 = Kee[int](5)
  Version6 = Kee[int](6)
  Version7 = Kee[int](7)
  Version8 = Kee[int](8)
  Version13 = Kee[int](13)
  VersionLatest = Kee[int](13)
