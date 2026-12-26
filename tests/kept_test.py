"""
KeptTest is what tests of settings are built on: a setting is set, read back,
and its signal heard.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import time
from typing import Any, Callable

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QEventLoop


class KeptTest(BaseTest):
  """A test with a function for a setting, and one that waits."""

  def assertKept(self, one: Any, name: str, *values: Any,
                 ask: str = '', signal: str = '') -> None:
    """
    Sets a setting to each value in turn, and reads it back.

    Parameters
    ----------

    one : Any
      The object that has it.

    name : str
      The setting, as 'opacity' of 'setOpacity'.

    *values : Any
      The values, each other than the one before it.

    ask : str
      The function that gives it, where it is not the name alone, as
      'isModal'.

    signal : str
      The signal it tells of, where that is not the name and 'Changed'. One
      that is not there is not asked for.
    """
    asked = getattr(one, ask or name)
    told = getattr(one, signal or '%sChanged' % name, None)
    heard = []

    def hear(*args: Any) -> None:
      """Notes that the signal came, and with what."""
      heard.append(args)

    if told is not None:
      told.connect(hear)
    try:
      for value in values:
        with self.subTest(name=name, value=value):
          del heard[:]
          isSame = asked() == value
          getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))(value)
          self.assertEqual(asked(), value)
          if told is not None and not isSame:
            self.assertEqual(len(heard), 1)
            self.assertIn(heard[0], ((), (value,)))
    finally:
      if told is not None:
        told.disconnect(hear)

  def until(self, isDone: Callable[[], Any], seconds: float = 30.0) -> None:
    """Lets Qt work until something is so."""
    end = time.monotonic() + seconds
    while not isDone():
      self.assertLess(time.monotonic(), end, 'it took too long')
      QCoreApplication.processEvents(
          QEventLoop.ProcessEventsFlag.AllEvents, 10)
