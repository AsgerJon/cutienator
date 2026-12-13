"""
CloseCode is the enumerating class of 'QWebSocketProtocol::CloseCode' of Qt,
which Qt writes in the namespace 'QWebSocketProtocol'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class CloseCode(CuteNum, inside='QWebSocketProtocol'):
  """
  The enum 'QWebSocketProtocol::CloseCode' of Qt, with the 13 names Qt gives
  in it.
  """

  CloseCodeNormal = Kee[int](1000)
  CloseCodeGoingAway = Kee[int](1001)
  CloseCodeProtocolError = Kee[int](1002)
  CloseCodeDatatypeNotSupported = Kee[int](1003)
  CloseCodeReserved1004 = Kee[int](1004)
  CloseCodeMissingStatusCode = Kee[int](1005)
  CloseCodeAbnormalDisconnection = Kee[int](1006)
  CloseCodeWrongDatatype = Kee[int](1007)
  CloseCodePolicyViolated = Kee[int](1008)
  CloseCodeTooMuchData = Kee[int](1009)
  CloseCodeMissingExtension = Kee[int](1010)
  CloseCodeBadOperation = Kee[int](1011)
  CloseCodeTlsHandshakeFailed = Kee[int](1015)
