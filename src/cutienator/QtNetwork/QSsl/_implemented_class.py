"""
ImplementedClass is the enumerating class of 'QSsl::ImplementedClass' of Qt,
which Qt writes in the namespace 'QSsl'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class ImplementedClass(CuteNum, scoped=True, inside='QSsl'):
  """
  The enum 'QSsl::ImplementedClass' of Qt, with the 7 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  Key = Kee[int](0)
  Certificate = Kee[int](1)
  Socket = Kee[int](2)
  DiffieHellman = Kee[int](3)
  EllipticCurve = Kee[int](4)
  Dtls = Kee[int](5)
  DtlsCookie = Kee[int](6)
