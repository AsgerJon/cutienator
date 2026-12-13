"""
WorkflowPolicy is the enumerating class of 'QtTaskTree::WorkflowPolicy' of
Qt, which Qt writes in the namespace 'QtTaskTree'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class WorkflowPolicy(CuteNum, scoped=True, inside='QtTaskTree'):
  """
  The enum 'QtTaskTree::WorkflowPolicy' of Qt, with the 7 names Qt gives in
  it. C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  StopOnError = Kee[int](0)
  ContinueOnError = Kee[int](1)
  StopOnSuccess = Kee[int](2)
  ContinueOnSuccess = Kee[int](3)
  StopOnSuccessOrError = Kee[int](4)
  FinishAllAndSuccess = Kee[int](5)
  FinishAllAndError = Kee[int](6)
