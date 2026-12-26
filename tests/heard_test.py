"""
HeardTest is what tests are built on that emit the signals of a class and
hear what comes: as many values as were sent, and the same.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import Any, List, Optional

from cutienator.QtCore import QObject

from tests.kept_test import KeptTest


class HeardTest(KeptTest):
  """A test with a function for a signal, and one that listens."""

  def listen(self, signal: Any) -> List[tuple]:
    """Gives a list that each emission of the signal is noted in."""
    heard = []  # type: List[tuple]

    def hear(*args: Any) -> None:
      """Notes what it came with."""
      heard.append(args)

    signal.connect(hear)
    self.addCleanup(signal.disconnect, hear)
    return heard

  def putBackLater(self, *names: str) -> None:
    """Has variables of the environment put back when the test is over, as
    some of Qt's windows write there what they draw with."""

    def putBack(name: str, value: Optional[str]) -> None:
      """Puts one back, also where Python did not see it change."""
      os.environ[name] = value or ''
      if value is None:
        del os.environ[name]

    for each in names:
      self.addCleanup(putBack, each, os.environ.get(each))

  def assertHeard(self, one: Any, name: str, *given: Any) -> None:
    """
    Emits a signal with each of the values in turn, and asserts that each
    comes once, the same.

    Parameters
    ----------

    one : Any
      The object that has it.

    name : str
      The signal.

    *given : Any
      The values, each a tuple of what the signal is emitted with, or the
      one value there is.
    """
    heard = []  # type: List[tuple]

    def hear(*args: Any) -> None:
      """Notes what it came with."""
      heard.append(args)

    signal = getattr(one, name)
    signal.connect(hear)
    try:
      for each in given:
        sent = each if isinstance(each, tuple) else (each,)
        with self.subTest(signal=name, sent=sent):
          del heard[:]
          signal.emit(*sent)
          self.assertEqual(len(heard), 1)
          self.assertEqual(len(heard[0]), len(sent))
          for got, value in zip(heard[0], sent):
            if value is None or isinstance(value, QObject):
              self.assertIs(got, value)
            else:
              self.assertEqual(got, value)
    finally:
      signal.disconnect(hear)
