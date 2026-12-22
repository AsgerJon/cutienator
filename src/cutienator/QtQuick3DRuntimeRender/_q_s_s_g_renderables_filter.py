"""
QSSGRenderablesFilter is the enumerating class of 'QSSGRenderablesFilter' of
Qt.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGRenderablesFilter in
#  'ssg/qssgrenderhelpers.h', a folder of headers EnumGenerator writes no
#  file for.
from __future__ import annotations

from ..cute import CuteFlags


class QSSGRenderablesFilter(CuteFlags, number='unsigned int', scoped=True):
  """
  The flags enum 'QSSGRenderablesFilter' of Qt, with the 3 names Qt gives in
  it: which models 'QSSGRenderHelpers.prepareRenderables' makes ready. Qt
  names the type of its combinations 'QSSGRenderablesFilters'.
  """

  Opaque = 0x1
  Transparent = 0x2
  All = 0x3


QSSGRenderablesFilters = QSSGRenderablesFilter
