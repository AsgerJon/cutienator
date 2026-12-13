"""
SerializationFormat is the enumerating class of 'QtGrpc::SerializationFormat'
of Qt, which Qt writes in the namespace 'QtGrpc'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class SerializationFormat(CuteNum, scoped=True, inside='QtGrpc'):
  """
  The enum 'QtGrpc::SerializationFormat' of Qt, with the 3 names Qt gives in
  it. C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  Default = Kee[int](0)
  Protobuf = Kee[int](1)
  Json = Kee[int](2)
