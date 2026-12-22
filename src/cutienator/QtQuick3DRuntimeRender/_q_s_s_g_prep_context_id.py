"""
QSSGPrepContextId is the enumerating class of 'QSSGPrepContextId' of Qt.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGPrepContextId in
#  'ssg/qssgrenderhelpers.h', a folder of headers EnumGenerator
#  writes no file for.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QSSGPrepContextId(CuteNum, scoped=True, passing=True):
  """
  The id of a preparation 'QSSGRenderHelpers.prepareForRender' has begun:
  what an extension draws its models by, with one camera.

  Qt names one number, 'Invalid', which stands for nothing. Every other is
  a member without a name, good for the frame it was given in. It is kept
  only for as long as the program has it, as Qt gives new ones at every
  frame.
  """

  Invalid = Kee[int](0)
