"""
TypeCompletenessForMetaType is the enumerating class of
'QtMocHelpers::detail::TypeCompletenessForMetaType' of Qt, which Qt writes in
the namespace 'QtMocHelpers::detail'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ....cute import CuteNum


class TypeCompletenessForMetaType(CuteNum, inside='QtMocHelpers::detail'):
  """
  The enum 'QtMocHelpers::detail::TypeCompletenessForMetaType' of Qt, with
  the 2 names Qt gives in it.
  """

  TypeMayBeIncomplete = Kee[int](0)
  TypeMustBeComplete = Kee[int](1)
