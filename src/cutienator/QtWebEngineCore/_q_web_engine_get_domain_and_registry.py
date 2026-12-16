"""
Qt's function 'qWebEngineGetDomainAndRegistry', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QUrl


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QUrl)
  def qWebEngineGetDomainAndRegistry(url: QUrl) -> str:
    """
    Calls Qt's 'QString qWebEngineGetDomainAndRegistry(const QUrl &url)': the
    part of an address somebody owns: 'example.co.uk' of
    'https://www.example.co.uk/page'.

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    str
      The name, or an empty text where the address has none.
    """
    #  QString qWebEngineGetDomainAndRegistry(const QUrl &url)
    return Rituals.callFrom(
        'QtWebEngineCore',
        'ritual_cute_q_web_engine_get_domain_and_registry',
        CuteMixin._valueOf(url),
    )


qWebEngineGetDomainAndRegistry = _Function.qWebEngineGetDomainAndRegistry
