"""
Qt's function 'qWebEngineVersion', which belongs to no class.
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
  def qWebEngineVersion() -> str:
    """
    Calls Qt's 'const char *qWebEngineVersion()': the version of Qt's web
    engine.

    Returns
    -------

    str
      What Qt gave back.
    """
    #  const char *qWebEngineVersion()
    return Rituals.callFrom(
        'QtWebEngineCore', 'ritual_cute_q_web_engine_version',
    )


qWebEngineVersion = _Function.qWebEngineVersion
