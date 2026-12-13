"""
Security is the enumerating class of 'QBluetooth::Security' of Qt, which Qt
writes in the namespace 'QBluetooth'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class Security(CuteFlags, scoped=True, inside='QBluetooth'):
  """
  The flags enum 'QBluetooth::Security' of Qt, with the 5 names Qt gives in
  it. Qt names the type of its combinations 'QBluetooth::SecurityFlags'. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  NoSecurity = 0x0
  Authorization = 0x1
  Authentication = 0x2
  Encryption = 0x4
  Secure = 0x8


#  The name Qt has for the combinations of Security,
#  'QBluetooth::SecurityFlags'.
SecurityFlags = Security
