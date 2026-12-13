"""
EncodingFormat is the enumerating class of 'QSsl::EncodingFormat' of Qt,
which Qt writes in the namespace 'QSsl'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class EncodingFormat(CuteNum, inside='QSsl'):
  """
  The enum 'QSsl::EncodingFormat' of Qt, with the 2 names Qt gives in it.
  """

  Pem = Kee[int](0)
  Der = Kee[int](1)
