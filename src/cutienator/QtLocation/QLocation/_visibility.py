"""
Visibility is the enumerating class of 'QLocation::Visibility' of Qt, which
Qt writes in the namespace 'QLocation'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class Visibility(CuteFlags, inside='QLocation'):
  """
  The flags enum 'QLocation::Visibility' of Qt, with the 4 names Qt gives in
  it. Qt names the type of its combinations 'QLocation::VisibilityScope'.
  """

  UnspecifiedVisibility = 0x0
  DeviceVisibility = 0x1
  PrivateVisibility = 0x2
  PublicVisibility = 0x4


#  The name Qt has for the combinations of Visibility,
#  'QLocation::VisibilityScope'.
VisibilityScope = Visibility
