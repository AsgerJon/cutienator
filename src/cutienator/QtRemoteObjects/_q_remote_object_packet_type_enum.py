"""
QRemoteObjectPacketTypeEnum is the enumerating class of
'QtRemoteObjects::QRemoteObjectPacketTypeEnum' of Qt, which Qt writes in the
namespace 'QtRemoteObjects'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QRemoteObjectPacketTypeEnum(CuteNum, inside='QtRemoteObjects'):
  """
  The enum 'QtRemoteObjects::QRemoteObjectPacketTypeEnum' of Qt, with the 12
  names Qt gives in it.
  """

  Invalid = Kee[int](0)
  Handshake = Kee[int](1)
  InitPacket = Kee[int](2)
  InitDynamicPacket = Kee[int](3)
  AddObject = Kee[int](4)
  RemoveObject = Kee[int](5)
  InvokePacket = Kee[int](6)
  InvokeReplyPacket = Kee[int](7)
  PropertyChangePacket = Kee[int](8)
  ObjectList = Kee[int](9)
  Ping = Kee[int](10)
  Pong = Kee[int](11)
