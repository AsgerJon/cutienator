"""
SslOption is the enumerating class of 'QSsl::SslOption' of Qt, which Qt
writes in the namespace 'QSsl'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class SslOption(CuteFlags, inside='QSsl'):
  """
  The flags enum 'QSsl::SslOption' of Qt, with the 8 names Qt gives in it. Qt
  names the type of its combinations 'QSsl::SslOptions'.
  """

  SslOptionDisableEmptyFragments = 0x1
  SslOptionDisableSessionTickets = 0x2
  SslOptionDisableCompression = 0x4
  SslOptionDisableServerNameIndication = 0x8
  SslOptionDisableLegacyRenegotiation = 0x10
  SslOptionDisableSessionSharing = 0x20
  SslOptionDisableSessionPersistence = 0x40
  SslOptionDisableServerCipherPreference = 0x80


#  The name Qt has for the combinations of SslOption, 'QSsl::SslOptions'.
SslOptions = SslOption
