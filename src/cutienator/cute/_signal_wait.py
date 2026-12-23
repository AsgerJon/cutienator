"""
SignalWait has a coroutine wait until a signal is emitted next.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import asyncio
import sys
import threading
import warnings
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Generator, Tuple

  from . import Signal


class SignalWait:
  """
  What stands behind 'await' on a signal of an object:

    async def main():
      button.show()
      await button.clicked
      label.setText('Pressed')

    asyncio.run(main(), loop_factory=CuteLoop)

  Written by hand on 2026-12-23, his word "await" (the ledger's P236).

  What it gives
  -------------

  What the signal hands over: None for nothing, the value for one, and a
  tuple for several.

    checked = await button.clicked
    code, status = await process.finished

  With asyncio's own functions
  ----------------------------

    text = await asyncio.wait_for(edit.textChanged, 10)
    await asyncio.gather(first.finished, second.finished)

  'asyncio.wait' takes tasks alone, as ever. Whichever of two comes first:

    waits = [asyncio.ensure_future(one) for one in (
        dialog.accepted, dialog.rejected)]
    done, left = await asyncio.wait(
        waits, return_when=asyncio.FIRST_COMPLETED)
    for one in left:
      one.cancel()

  What to expect
  --------------

  - It waits for the next time from here on, once. What is emitted before the
    coroutine awaits, or before it comes to await again in a loop, is not
    heard: where none may be missed, connect 'queue.put_nowait' of an
    'asyncio.Queue' and await 'queue.get()'.
  - So a signal that a call of yours emits at once is not awaited after that
    call: 'process.start()' and then 'await process.finished' is right, as
    Qt's loop has to run in between. Another thread needs no loop of yours,
    and may emit before the coroutine awaits. Have Qt start it a moment later
    then:

      QTimer.singleShot(0, thread.start)
      result = await worker.done

    'await thread.finished' alone is right in any case: where the QThread has
    ended already, it gives None at once.
  - As the program quits, 'await app.aboutToQuit' goes on, and the coroutine
    is cancelled at its next 'await'. A 'finally' around it all may await;
    see 'CuteLoop'.
  - An index is that of its row as the coroutine goes on, and is not valid
    where the row went meanwhile.
  - The form of a signal with several is named in brackets, as in 'connect':
    'await completer.activated[QModelIndex]'. Else it is the first one.
  - RuntimeError is raised where Qt removes the object meanwhile, as with its
    window: its signal never comes.
  - A coroutine that is cancelled, as by 'wait_for' or as the program quits,
    listens no more.
  - What Qt lends for the call of a function alone, as the event of a signal,
    is gone as the coroutine goes on, and raises RuntimeError. A signal that
    wants an answer, as 'page.newWindowRequested', is connected to.
  - Qt's loop has to run for a signal of Qt to come. 'CuteLoop' is Qt's loop;
    under 'asyncio.run(main())' without it none runs, and a RuntimeWarning
    says so, as the coroutine may wait for ever.
  - The object may live in another thread than the coroutine.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Private Variables
  #  The signal, tied to its object.
  __awaited_signal__ = None  # type: Any

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __await__(self) -> Generator:
    """Connects as the coroutine comes here, and not before."""
    return self._wait().__await__()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, signal: Signal) -> None:
    self.__awaited_signal__ = signal

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  async def _wait(self) -> Any:
    """Waits, and gives what the signal hands over; see the class."""
    from ..QtCore import QModelIndex, QPersistentModelIndex
    signal, loop = self.__awaited_signal__, asyncio.get_running_loop()
    sender, name = signal._getTiedObject(), signal.getFieldName()
    future, thread = loop.create_future(), threading.get_ident()
    rows = dict()  # type: Dict[int, Any]

    def settle(values: Tuple, isGone: bool) -> None:
      """The signal came, or never will."""
      if future.done() or loop.is_closed():
        return
      if not isGone:
        future.set_result(values)
        return
      infoSpec = """Qt has removed the %s whose signal '%s' a coroutine
      waited for: it never comes."""
      info = infoSpec % (type(sender).__name__, name)
      future.set_exception(RuntimeError(' '.join(info.split())))

    def tell(values: Tuple, isGone: bool) -> None:
      """Has that done in the thread of the coroutine."""
      if threading.get_ident() == thread:
        settle(values, isGone)
      elif not loop.is_closed():
        loop.call_soon_threadsafe(settle, values, isGone)

    def hear(*values: Any) -> None:
      """The signal is emitted. A row may go before the coroutine goes on:
      its index is one that follows it until then."""
      if not future.done() and not rows:
        for place, value in enumerate(values):
          if type(value) is QModelIndex:
            rows[place] = QPersistentModelIndex(value)
      tell(values, False)

    heard = signal.connect(hear)
    goes = None
    try:
      if name != 'destroyed':
        goes = sender.destroyed.connect(lambda *_: tell((), True))
      self._warnUnheard(loop, sender)
      if self._hasEnded(signal, sender) and not future.done():
        return None
      values = [*await future]
    finally:
      self._endHearing(signal, sender, heard, goes)
    for place, row in rows.items():
      values[place] = QModelIndex(row)
    if len(values) > 1:
      return (*values,)
    return values[0] if values else None

  @staticmethod
  def _hasEnded(signal: Any, sender: Any) -> bool:
    """Says whether a QThread whose own 'finished' is awaited has ended: it
    does so by itself, and may have before the coroutine came here."""
    from ..QtCore import QThread
    if signal.getFieldName() != 'finished' or not signal.isDeclaredByQt():
      return False
    return isinstance(sender, QThread) and QThread.isFinished(sender)

  @staticmethod
  def _endHearing(signal: Any, sender: Any, heard: Any, goes: Any) -> None:
    """Ends both connections, but where Qt has removed the object, and those
    with it, which another thread may do at any time."""
    try:
      if not sender.uglySide.isGone():
        signal.disconnect(heard)
        if goes is not None:
          sender.destroyed.disconnect(goes)
    except RuntimeError:
      if not sender.uglySide.isGone():
        raise

  @staticmethod
  def _warnUnheard(loop: Any, sender: Any) -> None:
    """Warns where the coroutine keeps the thread of the object, and no loop
    of Qt runs there; see the class."""
    module = sys.modules.get('cutienator.native._cute_loop', None)
    if module is not None and isinstance(loop, module.CuteLoop):
      return
    from ..QtCore import QObject, QThread
    here = QThread.currentThread()
    if here.loopLevel() or QObject.thread(sender) is not here:
      return
    infoSpec = """A coroutine awaits a signal, and no loop of Qt runs in this
    thread, so that Qt cannot emit any: run it by 'asyncio.run(main(),
    loop_factory=CuteLoop)', with CuteLoop from 'cutienator.native'."""
    warnings.warn(' '.join(infoSpec.split()), RuntimeWarning, 3)
