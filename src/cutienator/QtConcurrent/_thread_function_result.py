"""
ThreadFunctionResult is the enumerating class of
'QtConcurrent::ThreadFunctionResult' of Qt, which Qt writes in the namespace
'QtConcurrent'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class ThreadFunctionResult(CuteNum, inside='QtConcurrent'):
  """
  The enum 'QtConcurrent::ThreadFunctionResult' of Qt, with the 2 names Qt
  gives in it.
  """

  ThrottleThread = Kee[int](0)
  ThreadFinished = Kee[int](1)
