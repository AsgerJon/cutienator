"""
RpcType is the enumerating class of 'QtGrpc::RpcType' of Qt, which Qt writes
in the namespace 'QtGrpc'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class RpcType(CuteNum, scoped=True, inside='QtGrpc'):
  """
  The enum 'QtGrpc::RpcType' of Qt, with the 4 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  UnaryCall = Kee[int](0)
  ServerStreaming = Kee[int](1)
  ClientStreaming = Kee[int](2)
  BidiStreaming = Kee[int](3)
