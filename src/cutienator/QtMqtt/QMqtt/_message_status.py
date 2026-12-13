"""
MessageStatus is the enumerating class of 'QMqtt::MessageStatus' of Qt, which
Qt writes in the namespace 'QMqtt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class MessageStatus(CuteNum, scoped=True, inside='QMqtt'):
  """
  The enum 'QMqtt::MessageStatus' of Qt, with the 6 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Unknown = Kee[int](0)
  Published = Kee[int](1)
  Acknowledged = Kee[int](2)
  Received = Kee[int](3)
  Released = Kee[int](4)
  Completed = Kee[int](5)
