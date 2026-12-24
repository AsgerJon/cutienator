"""
MakingGuard has a class that is being made come out whole when Python's
collector runs in the middle of it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-24 (the ledger's P256); see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import gc
import threading
from typing import TYPE_CHECKING

from worktoy.mcls.space_hooks import _space_desc

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict


class _Making(threading.local):
  """What was noted of the class being made, for each thread apart."""

  #  None while the collector does not run in the thread.
  noted = None  # type: Any


_MAKING = _Making()


class MakingGuard:
  """
  Python may run its collector at any moment, also between two steps of a
  class statement. What the collector sets off may make another class: a
  widget goes, cutienator looks up what holds it now, and that is the first
  QStackedWidget the program has anything to do with. The hooks of worktoy
  that make a class are the same ones for all, and each knows only the class
  it was given last, so the first class was finished with parts of the
  second: 'QRect(QPoint(0, 0), QSize(1, 1))' was refused with the signatures
  of QStackedWidget, once, in one program.

  So the classes the hooks are at are noted as the collector begins and given
  back to them as it ends. Python calls '_around' for both, before anything
  else of cutienator that it calls then. You never use this class.

  Written by hand on 2026-12-24 (the ledger's P256).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _around(phase: str, info: Dict[str, Any]) -> None:
    """Notes the class each hook is at as the collector starts in a thread,
    and gives it back as the collector stops; one of 'gc.callbacks'."""
    bound = _space_desc._THREAD.bound
    if phase == 'start':
      _MAKING.noted = dict(bound)
    elif _MAKING.noted is not None:
      noted, _MAKING.noted = _MAKING.noted, None
      bound.clear()
      bound.update(noted)

  @staticmethod
  def begin() -> None:
    """Has Python call '_around' from now on; called once, as the package is
    imported."""
    if MakingGuard._around not in gc.callbacks:
      gc.callbacks.insert(0, MakingGuard._around)
