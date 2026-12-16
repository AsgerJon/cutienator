"""
PostRoutines holds the functions that run as the application goes.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import atexit
import ctypes
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


class PostRoutines:
  """
  PostRoutines holds what 'qAddPostRoutine' was handed. You never use it:
  'qAddPostRoutine' and 'qRemovePostRoutine' do.

  Qt runs its post routines as the application is removed, the last one
  added first, each once. Most programs leave the application to the end,
  where Qt removes it after Python is gone: the functions still there then
  run as Python ends.
  """

  #  The functions of the program, in the order they were added.
  __routines__ = []  # type: List[Callable]
  #  What C++ calls, made as the first function is added.
  __call_function__ = None  # type: Any

  @classmethod
  def add(cls, routine: Callable) -> None:
    """
    Adds a function.

    Raises
    ------

    TypeException
      'routine' can not be called.
    """
    if not callable(routine):
      raise TypeException('p', routine, type(len))
    if cls.__call_function__ is None:
      cls.__call_function__ = ctypes.CFUNCTYPE(None)(cls._hear)
      atexit.register(cls._finish)
    cls.__routines__.append(routine)
    Rituals.callFrom(
        'QtCore', 'ritual_cute_q_add_post_routine',
        ctypes.cast(cls.__call_function__, ctypes.c_void_p).value)

  @classmethod
  def remove(cls, routine: Callable) -> None:
    """Takes a function away again; one that is not there is let be."""
    cls.__routines__[:] = [
        one for one in cls.__routines__ if one != routine]

  @classmethod
  def _hear(cls) -> None:
    """What C++ calls as the application is removed. What a function raises
    is kept for where Python next comes back from Qt, and the others still
    run."""
    while cls.__routines__:
      routine = cls.__routines__.pop()
      try:
        routine()
      except BaseException as exception:
        Rituals.keepException(exception)

  @classmethod
  def _finish(cls) -> None:
    """Python ends: runs what is left, and has C++ call nothing more."""
    Rituals.callFrom('QtCore', 'ritual_cute_q_add_post_routine', None)
    cls._hear()
