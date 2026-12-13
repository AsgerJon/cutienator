"""
EventNotifierBit is the enumerating class of 'QOpcUa::EventNotifierBit' of
Qt, which Qt writes in the namespace 'QOpcUa'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class EventNotifierBit(
    CuteFlags, number='unsigned char', scoped=True, inside='QOpcUa'):
  """
  The flags enum 'QOpcUa::EventNotifierBit' of Qt, with the 4 names Qt gives
  in it. Qt names the type of its combinations 'QOpcUa::EventNotifier'. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  NULL = 0x0
  SubscribeToEvents = 0x1
  HistoryRead = 0x4
  HistoryWrite = 0x8


#  The name Qt has for the combinations of EventNotifierBit,
#  'QOpcUa::EventNotifier'.
EventNotifier = EventNotifierBit
