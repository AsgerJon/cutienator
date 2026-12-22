"""
QSSGCameraId is the enumerating class of 'QSSGCameraId' of Qt.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGCameraId in
#  'ssg/qssgrenderbasetypes.h', a folder of headers EnumGenerator
#  writes no file for.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QSSGCameraId(CuteNum, scoped=True, passing=True):
  """
  The id of a camera of a 3D scene of Qt Quick 3D.
  'QSSGFrameData.activeCamera' gives the one the scene is drawn with, and
  'QQuick3DExtensionHelpers.getCameraId' the one of an object of the program.

  Qt names one number, 'Invalid', which stands for no object. Every other
  is a member without a name. It is kept only for as long as the program
  has it, as Qt gives a new number for each new object.
  """

  Invalid = Kee[int](0)
