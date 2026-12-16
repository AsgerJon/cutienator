"""
Qt's function 'QtWebEngineQuick::initialize', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ..occult import Rituals


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload()
  def initialize() -> None:
    """
    Calls Qt's 'void QtWebEngineQuick::initialize()', which programs written
    for an older Qt call before they make their application. Qt deprecates it
    since Qt 6.12, where it does nothing.
    """
    #  void QtWebEngineQuick::initialize()
    Rituals.callFrom(
        'QtWebEngineQuick', 'ritual_cute_web_engine_quick_initialize',
    )


initialize = _Function.initialize
