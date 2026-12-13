"""
ReduceOption is the enumerating class of 'QtConcurrent::ReduceOption' of Qt,
which Qt writes in the namespace 'QtConcurrent'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ..cute import CuteFlags


class ReduceOption(CuteFlags, inside='QtConcurrent'):
  """
  The flags enum 'QtConcurrent::ReduceOption' of Qt, with the 3 names Qt
  gives in it. Qt names the type of its combinations
  'QtConcurrent::ReduceOptions'.
  """

  UnorderedReduce = 0x1
  OrderedReduce = 0x2
  SequentialReduce = 0x4


#  The name Qt has for the combinations of ReduceOption,
#  'QtConcurrent::ReduceOptions'.
ReduceOptions = ReduceOption
