"""
SslProtocol is the enumerating class of 'QSsl::SslProtocol' of Qt, which Qt
writes in the namespace 'QSsl'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class SslProtocol(CuteNum, inside='QSsl'):
  """The enum 'QSsl::SslProtocol' of Qt, with the 15 names Qt gives in it."""

  TlsV1_0 = Kee[int](0)
  TlsV1_1 = Kee[int](1)
  TlsV1_2 = Kee[int](2)
  AnyProtocol = Kee[int](3)
  SecureProtocols = Kee[int](4)
  TlsV1_0OrLater = Kee[int](5)
  TlsV1_1OrLater = Kee[int](6)
  TlsV1_2OrLater = Kee[int](7)
  DtlsV1_0 = Kee[int](8)
  DtlsV1_0OrLater = Kee[int](9)
  DtlsV1_2 = Kee[int](10)
  DtlsV1_2OrLater = Kee[int](11)
  TlsV1_3 = Kee[int](12)
  TlsV1_3OrLater = Kee[int](13)
  UnknownProtocol = Kee[int](-1)
