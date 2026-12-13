"""
QOcspCertificateStatus is the enumerating class of 'QOcspCertificateStatus'
of Qt, which Qt writes at the top of QtNetwork, in no class and no namespace.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QOcspCertificateStatus(CuteNum, scoped=True):
  """
  The enum 'QOcspCertificateStatus' of Qt, with the 3 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  Good = Kee[int](0)
  Revoked = Kee[int](1)
  Unknown = Kee[int](2)
