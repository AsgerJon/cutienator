"""
Edge is the enumerating class of 'Qt::Edge' of Qt, which Qt writes in the
namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class Edge(CuteFlags, inside='Qt'):
  """
  The flags enum 'Qt::Edge' of Qt, with the 4 names Qt gives in it. Qt names
  the type of its combinations 'Qt::Edges'.
  """

  TopEdge = 0x1
  LeftEdge = 0x2
  RightEdge = 0x4
  BottomEdge = 0x8


#  The name Qt has for the combinations of Edge, 'Qt::Edges'.
Edges = Edge
