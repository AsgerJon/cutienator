"""
AlternativeNameEntryType is the enumerating class of
'QSsl::AlternativeNameEntryType' of Qt, which Qt writes in the namespace
'QSsl'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class AlternativeNameEntryType(CuteNum, inside='QSsl'):
  """
  The enum 'QSsl::AlternativeNameEntryType' of Qt, with the 3 names Qt gives
  in it.
  """

  EmailEntry = Kee[int](0)
  DnsEntry = Kee[int](1)
  IpAddressEntry = Kee[int](2)
