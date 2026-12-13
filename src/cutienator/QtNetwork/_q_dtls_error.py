"""
QDtlsError is the enumerating class of 'QDtlsError' of Qt, which Qt writes at
the top of QtNetwork, in no class and no namespace.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QDtlsError(CuteNum, scoped=True):
  """
  The enum 'QDtlsError' of Qt, with the 9 names Qt gives in it. C++ keeps
  these names inside the enum, so the class that holds the enum does not have
  them.
  """

  NoError = Kee[int](0)
  InvalidInputParameters = Kee[int](1)
  InvalidOperation = Kee[int](2)
  UnderlyingSocketError = Kee[int](3)
  RemoteClosedConnectionError = Kee[int](4)
  PeerVerificationError = Kee[int](5)
  TlsInitializationError = Kee[int](6)
  TlsFatalError = Kee[int](7)
  TlsNonFatalError = Kee[int](8)
