"""
TiedSignal is the signal of one object, as 'button.clicked'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

from typing import TYPE_CHECKING

from . import Signal
from ._signal_wait import SignalWait

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Generator


class TiedSignal(Signal):
  """
  A 'Signal' read through an object, which is tied to that: it connects, it
  emits, and a coroutine awaits it.

    checked = await button.clicked

  The declaration, read through the class as 'QPushButton.clicked', is a
  plain 'Signal' and cannot be awaited, as no object emits it. So Python's
  'inspect.isawaitable' says of each what it is: 'unittest.mock' makes
  another kind of stand-in for what can be awaited, one whose 'emit' does
  nothing.

  Written by hand on 2026-12-23 (the ledger's P236).
  """

  def __await__(self) -> Generator:
    """Has a coroutine wait until the signal is emitted next, and gives what
    it hands over; see 'SignalWait'."""
    return SignalWait(self).__await__()
