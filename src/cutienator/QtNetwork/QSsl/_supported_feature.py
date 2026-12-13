"""
SupportedFeature is the enumerating class of 'QSsl::SupportedFeature' of Qt,
which Qt writes in the namespace 'QSsl'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class SupportedFeature(CuteNum, scoped=True, inside='QSsl'):
  """
  The enum 'QSsl::SupportedFeature' of Qt, with the 7 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  CertificateVerification = Kee[int](0)
  ClientSideAlpn = Kee[int](1)
  ServerSideAlpn = Kee[int](2)
  Ocsp = Kee[int](3)
  Psk = Kee[int](4)
  SessionTicket = Kee[int](5)
  Alerts = Kee[int](6)
