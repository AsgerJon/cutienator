"""
QSSGRenderablesId is the enumerating class of 'QSSGRenderablesId' of Qt.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGRenderablesId in
#  'ssg/qssgrenderhelpers.h', a folder of headers EnumGenerator
#  writes no file for.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QSSGRenderablesId(CuteNum, scoped=True, passing=True):
  """
  The id of the models 'QSSGRenderHelpers.createRenderables' has made ready
  for an extension to draw. 'QSSGModelHelpers' changes them by it.

  Qt names one number, 'Invalid', which stands for nothing. Every other is
  a member without a name, good for the frame it was given in. It is kept
  only for as long as the program has it, as Qt gives new ones at every
  frame.
  """

  Invalid = Kee[int](0)
