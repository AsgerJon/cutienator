"""
PayloadFormatIndicator is the enumerating class of
'QMqtt::PayloadFormatIndicator' of Qt, which Qt writes in the namespace
'QMqtt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class PayloadFormatIndicator(CuteNum, scoped=True, inside='QMqtt'):
  """
  The enum 'QMqtt::PayloadFormatIndicator' of Qt, with the 2 names Qt gives
  in it. C++ keeps these names inside the enum, so the class that holds the
  enum does not have them.
  """

  Unspecified = Kee[int](0)
  UTF8Encoded = Kee[int](1)
