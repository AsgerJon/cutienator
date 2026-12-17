"""
RunningCaptures stops what still captures a screen or a window as Python
ends.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import atexit
import weakref
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, Tuple


class RunningCaptures:
  """
  RunningCaptures knows each QScreenCapture and QWindowCapture a program
  started. You never use it: their 'start' and 'setActive' do.

  Qt may take the pictures on a thread of its own, and that thread goes on
  while the program is taken down after Python's end, where it drew with what
  was gone already: a program that ended without a 'stop' ended badly. So
  each is stopped as Python ends. It holds none of them: a capture the
  program lets go of is removed at once, as before.
  """

  #  The cute objects started, weakly, by their 'id', each with the function
  #  that stops it.
  __started__ = {}  # type: Dict[int, Tuple[Any, Callable]]
  #  Whether '_finish' is to run as Python ends.
  __end_noted__ = False

  @classmethod
  def note(cls, capture: Any, stop: Callable) -> None:
    """
    Notes a capture that was started, and forgets those that are gone.

    Parameters
    ----------

    capture : Any
      The cute object. It is held weakly.

    stop : Callable
      Takes the cute object, and stops it.
    """
    if not cls.__end_noted__:
      cls.__end_noted__ = True
      atexit.register(cls._finish)
    for key, (held, _) in [*cls.__started__.items()]:
      if held() is None:
        del cls.__started__[key]
    cls.__started__[id(capture)] = (weakref.ref(capture), stop)

  @classmethod
  def _finish(cls) -> None:
    """Python ends: stops each that is there still. One that is stopped
    already is let be by Qt."""
    while cls.__started__:
      _, (held, stop) = cls.__started__.popitem()
      capture = held()
      if capture is None or capture.uglySide.isGone():
        continue
      stop(capture)
