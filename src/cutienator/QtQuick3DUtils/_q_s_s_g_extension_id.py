"""
QSSGExtensionId is the enumerating class of 'QSSGExtensionId' of Qt.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGExtensionId in
#  'ssg/qssgrenderbasetypes.h', a folder of headers EnumGenerator
#  writes no file for.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QSSGExtensionId(CuteNum, scoped=True, passing=True):
  """
  The id of an extension of a 3D scene of Qt Quick 3D.
  'QQuick3DExtensionHelpers.getExtensionId' gives the one of a
  QQuick3DRenderExtension of the program.

  Qt names one number, 'Invalid', which stands for no object. Every other
  is a member without a name. It is kept only for as long as the program
  has it, as Qt gives a new number for each new object.
  """

  Invalid = Kee[int](0)
