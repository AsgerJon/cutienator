"""
DataValidation is the enumerating class of 'QBinaryJson::DataValidation' of
Qt, which Qt writes in the namespace 'QBinaryJson'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class DataValidation(CuteNum, inside='QBinaryJson'):
  """
  The enum 'QBinaryJson::DataValidation' of Qt, with the 2 names Qt gives in
  it.
  """

  Validate = Kee[int](0)
  BypassValidation = Kee[int](1)
