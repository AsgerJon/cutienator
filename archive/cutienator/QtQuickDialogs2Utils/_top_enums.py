"""
The 1 enums Qt writes at the top of QtQuickDialogs2Utils, inside no class and
no namespace, each a class here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QQuickDialogType(CuteNum, scoped=True):
  """
  The enum 'QQuickDialogType' of Qt, with the 5 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  FileDialog = Kee[int](0)
  ColorDialog = Kee[int](1)
  FontDialog = Kee[int](2)
  MessageDialog = Kee[int](3)
  FolderDialog = Kee[int](4)
