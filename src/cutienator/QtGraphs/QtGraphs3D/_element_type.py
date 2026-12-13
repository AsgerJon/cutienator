"""
ElementType is the enumerating class of 'QtGraphs3D::ElementType' of Qt,
which Qt writes in the namespace 'QtGraphs3D'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ...cute import CuteNum


class ElementType(CuteNum, scoped=True, inside='QtGraphs3D'):
  """
  The enum 'QtGraphs3D::ElementType' of Qt, with the 6 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  NULL = Kee[int](0)
  Series = Kee[int](1)
  AxisXLabel = Kee[int](2)
  AxisYLabel = Kee[int](3)
  AxisZLabel = Kee[int](4)
  CustomItem = Kee[int](5)
