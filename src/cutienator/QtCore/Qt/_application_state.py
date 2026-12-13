"""
ApplicationState is the enumerating class of 'Qt::ApplicationState' of Qt,
which Qt writes in the namespace 'Qt'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class ApplicationState(CuteFlags, inside='Qt'):
  """
  The flags enum 'Qt::ApplicationState' of Qt, with the 4 names Qt gives in
  it. Qt names the type of its combinations 'Qt::ApplicationStates'.
  """

  ApplicationSuspended = 0x0
  ApplicationHidden = 0x1
  ApplicationInactive = 0x2
  ApplicationActive = 0x4


#  The name Qt has for the combinations of ApplicationState,
#  'Qt::ApplicationStates'.
ApplicationStates = ApplicationState
