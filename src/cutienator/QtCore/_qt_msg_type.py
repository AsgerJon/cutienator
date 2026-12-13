"""
QtMsgType is the enumerating class of 'QtMsgType' of Qt, which Qt writes at
the top of QtCore, in no class and no namespace.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QtMsgType(CuteNum):
  """The enum 'QtMsgType' of Qt, with the 6 names Qt gives in it."""

  QtDebugMsg = Kee[int](0)
  QtWarningMsg = Kee[int](1)
  QtCriticalMsg = Kee[int](2)
  QtFatalMsg = Kee[int](3)
  QtInfoMsg = Kee[int](4)
  QtSystemMsg = Kee[int](2)
