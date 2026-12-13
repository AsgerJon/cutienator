"""
Option is the enumerating class of 'QtSvg::Option' of Qt, which Qt writes in
the namespace 'QtSvg'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ..cute import CuteFlags


class Option(CuteFlags, number='unsigned int', inside='QtSvg'):
  """
  The flags enum 'QtSvg::Option' of Qt, with the 6 names Qt gives in it. Qt
  names the type of its combinations 'QtSvg::Options'.
  """

  NoOption = 0x0
  Tiny12FeaturesOnly = 0x1
  AssumeTrustedSource = 0x2
  DisableSMILAnimations = 0x10
  DisableCSSAnimations = 0x20
  DisableAnimations = 0xf0


#  The name Qt has for the combinations of Option, 'QtSvg::Options'.
Options = Option
