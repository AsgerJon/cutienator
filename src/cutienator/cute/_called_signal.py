"""
CalledSignal is the signal of one object that has a function of the same
name, as 'socket.error'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-25, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

from typing import TYPE_CHECKING

from ._tied_signal import TiedSignal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class CalledSignal(TiedSignal):
  """
  A 'TiedSignal' that is called too. Two classes of Qt, QWebSocket and
  QAudioDecoder, have a function 'error' that says what went wrong, and an
  older signal 'error' beside it:

    socket.error()                # QAbstractSocket.SocketError...
    socket.error.connect(told)

  A class file names such signals in '__called_signals__'. Any other signal
  is not callable, so that 'button.clicked()' for 'button.clicked.emit()' is
  refused at once.

  Written by hand on 2026-12-25 (the ledger's P327).
  """

  def __call__(self, *args: Any) -> Any:
    """Calls the function of the object that has the name of the signal."""
    held = self.__tied_object__
    return self.getEmitFunction().__get__(held, type(held))(*args)
