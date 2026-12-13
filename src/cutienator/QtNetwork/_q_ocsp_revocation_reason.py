"""
QOcspRevocationReason is the enumerating class of 'QOcspRevocationReason' of
Qt, which Qt writes at the top of QtNetwork, in no class and no namespace.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QOcspRevocationReason(CuteNum, scoped=True):
  """
  The enum 'QOcspRevocationReason' of Qt, with the 9 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  NULL = Kee[int](-1)
  Unspecified = Kee[int](0)
  KeyCompromise = Kee[int](1)
  CACompromise = Kee[int](2)
  AffiliationChanged = Kee[int](3)
  Superseded = Kee[int](4)
  CessationOfOperation = Kee[int](5)
  CertificateHold = Kee[int](6)
  RemoveFromCRL = Kee[int](7)
