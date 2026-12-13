"""
AttAccessConstraint is the enumerating class of
'QBluetooth::AttAccessConstraint' of Qt, which Qt writes in the namespace
'QBluetooth'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class AttAccessConstraint(CuteFlags, scoped=True, inside='QBluetooth'):
  """
  The flags enum 'QBluetooth::AttAccessConstraint' of Qt, with the 3 names Qt
  gives in it. Qt names the type of its combinations
  'QBluetooth::AttAccessConstraints'. C++ keeps these names inside the enum,
  so the class that holds the enum does not have them.
  """

  AttAuthorizationRequired = 0x1
  AttAuthenticationRequired = 0x2
  AttEncryptionRequired = 0x4


#  The name Qt has for the combinations of AttAccessConstraint,
#  'QBluetooth::AttAccessConstraints'.
AttAccessConstraints = AttAccessConstraint
