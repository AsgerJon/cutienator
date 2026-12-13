"""
SelectionFlag is the enumerating class of 'QtGraphs3D::SelectionFlag' of Qt,
which Qt writes in the namespace 'QtGraphs3D'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class SelectionFlag(CuteFlags, scoped=True, inside='QtGraphs3D'):
  """
  The flags enum 'QtGraphs3D::SelectionFlag' of Qt, with the 10 names Qt
  gives in it. Qt names the type of its combinations
  'QtGraphs3D::SelectionFlags'. C++ keeps these names inside the enum, so the
  class that holds the enum does not have them.
  """

  NULL = 0x0
  Item = 0x1
  Row = 0x2
  ItemAndRow = 0x3
  Column = 0x4
  ItemAndColumn = 0x5
  RowAndColumn = 0x6
  ItemRowAndColumn = 0x7
  Slice = 0x8
  MultiSeries = 0x10


#  The name Qt has for the combinations of SelectionFlag,
#  'QtGraphs3D::SelectionFlags'.
SelectionFlags = SelectionFlag
