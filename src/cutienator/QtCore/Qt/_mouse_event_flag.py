"""
MouseEventFlag is the enumerating class of 'Qt::MouseEventFlag' of Qt, which
Qt writes in the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class MouseEventFlag(CuteFlags, inside='Qt'):
  """
  The flags enum 'Qt::MouseEventFlag' of Qt, with the 3 names Qt gives in it.
  Qt names the type of its combinations 'Qt::MouseEventFlags'.
  """

  NoMouseEventFlag = 0x0
  MouseEventCreatedDoubleClick = 0x1
  MouseEventFlagMask = 0xff


#  The name Qt has for the combinations of MouseEventFlag,
#  'Qt::MouseEventFlags'.
MouseEventFlags = MouseEventFlag
