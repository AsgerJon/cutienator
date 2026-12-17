"""
WebRequest holds what a page of Qt Quick's web engine asks for, as long as
Python has it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. It stands for no class of Qt.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

from worktoy.mcls import BaseObject

from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QObject


class WebRequest(BaseObject):
  """
  Holds the C++ object of a request, as that of 'javaScriptDialogRequested',
  for as long as its cute object lives.

  Qt leaves such an object to the garbage collector of QML as it sends the
  signal: it goes the next time that runs, unless a variable of QML has it.
  A program that kept the cute object and answered later found it gone, and
  the page stood still for good. So a value of QML has it, which is what a
  variable of QML is, until Python lets go of the cute object.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def hold(request: QObject) -> None:
    """
    Holds the C++ object of a request until its cute object goes. One QML
    leaves alone, as it has a parent, is left as it is.

    Parameters
    ----------

    request : QObject
      The cute object, as it starts standing for the request.
    """
    held = Rituals.callFrom(
        'QtWebEngineQuick', 'ritual_cute_web_request_hold',
        request.uglySide.getAddress())
    if held is None:
      return
    letGo = weakref.finalize(
        request, Rituals.callFrom, 'QtWebEngineQuick',
        'ritual_cute_web_request_let_go', held)
    #  As the program ends, the engine of QML removes the request itself.
    letGo.atexit = False
