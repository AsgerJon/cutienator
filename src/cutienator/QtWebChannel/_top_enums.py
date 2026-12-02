"""
The 1 enums Qt writes at the top of QtWebChannel, inside no class and no
namespace, each a class here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class MessageType(CuteNum):
  """The enum 'MessageType' of Qt, with the 13 names Qt gives in it."""

  TypeInvalid = Kee[int](0)
  TYPES_FIRST_VALUE = Kee[int](1)
  TypeSignal = Kee[int](1)
  TypePropertyUpdate = Kee[int](2)
  TypeInit = Kee[int](3)
  TypeIdle = Kee[int](4)
  TypeDebug = Kee[int](5)
  TypeInvokeMethod = Kee[int](6)
  TypeConnectToSignal = Kee[int](7)
  TypeDisconnectFromSignal = Kee[int](8)
  TypeSetProperty = Kee[int](9)
  TypeResponse = Kee[int](10)
  TYPES_LAST_VALUE = Kee[int](10)
