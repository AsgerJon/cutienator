"""
TestNative tests the rarer lines of 'cutienator.native': what a value of Qt
is to another library, the window of the system, and CuteLoop where a
callback, a thread or the end comes at an odd moment. The everyday use is in
'tests/test_native.py' and the tests of the ledger.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import asyncio
import signal
import socket
import sys
import threading
import time
from types import SimpleNamespace
from typing import TYPE_CHECKING
from unittest import SkipTest
from unittest.mock import patch

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, Qt
from cutienator.native import CuteLoop, NativeLibrary, NativeValue
from cutienator.native import NativeWindow
from cutienator.native._cute_selector import CuteSelector
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestNative(BaseTest):
  """Tests of 'cutienator.native'."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtWidgets is not installed here')
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('another test made another application')

  #@ VALUES AND WINDOWS

  def test_member_is_its_number(self) -> None:
    """A member, or a join of members, is a plain number to another
    library, also inside of a list."""
    both = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop
    for given, wanted in (
        (Qt.Key.Key_A, 65), (both, 33), (Qt.AlignmentFlag.AlignLeft, 1),
        ([Qt.Key.Key_A, 'a'], [65, 'a'])):
      with self.subTest(given=given):
        found = NativeValue.toNative(given)
        self.assertEqual(found, wanted)
        self.assertIs(type(found), type(wanted))

  def test_window_of_the_system(self) -> None:
    """The number of a window, and on macOS the NSView PyObjC makes of it;
    nothing else has one."""
    from cutienator.QtGui import QWindow
    from cutienator.QtWidgets import QWidget
    widget, window = QWidget(), QWindow()
    for one in (widget, window):
      self.assertEqual(NativeWindow.handleOf(one), one.winId())
    objc = SimpleNamespace(objc_object=lambda c_void_p: ('view', c_void_p))
    with patch.object(sys, 'platform', 'darwin'):
      with patch.object(NativeLibrary, 'load', return_value=objc) as load:
        self.assertEqual(
            NativeWindow.handleOf(widget), ('view', widget.winId()))
      self.assertEqual(load.call_args[0][:2], ('objc', 'pyobjc-core'))
    with self.assertRaises(TypeException):
      NativeWindow.handleOf(5)

  #@ CuteLoop

  def test_callbacks_of_several_times(self) -> None:
    """A callback for later leaves the timer where one comes before it, and
    each runs at its time."""
    heard = []

    async def main() -> None:
      """Adds the later one last."""
      loop = asyncio.get_running_loop()
      loop.call_later(0.01, heard.append, 'first')
      loop.call_later(0.05, heard.append, 'third')
      loop.call_later(0.03, heard.append, 'second')
      await asyncio.sleep(0.08)

    self._run(main())
    self.assertEqual(heard, ['first', 'second', 'third'])

  def test_callback_added_by_qt(self) -> None:
    """So it is where Qt has the program add them, between two turns."""
    from cutienator.QtCore import QTimer
    heard = []

    async def main() -> None:
      """Waits while Qt adds them."""
      loop = asyncio.get_running_loop()

      def add() -> None:
        """Adds one behind the time the loop wakes at, and one before."""
        loop.call_later(0.05, heard.append, 'second')
        loop.call_later(0.01, heard.append, 'first')

      QTimer.singleShot(5, add)
      await asyncio.sleep(0.03)
      heard.append('woken')
      await asyncio.sleep(0.05)

    self._run(main())
    self.assertEqual(heard, ['first', 'woken', 'second'])

  def test_callback_from_another_thread(self) -> None:
    """Another thread than the loop's sets no timer by 'call_soon': that is
    what 'call_soon_threadsafe' is for."""
    heard = []

    async def main() -> None:
      """Has a thread add both."""
      loop = asyncio.get_running_loop()
      await asyncio.sleep(0)
      done = asyncio.Event()

      def add() -> None:
        """Adds one the wrong way, while the loop waits in Qt, and one that
        wakes it."""
        time.sleep(0.02)
        loop.call_soon(heard.append, 'soon')
        loop.call_soon_threadsafe(done.set)

      loop.set_debug(False)
      other = threading.Thread(target=add)
      other.start()
      await done.wait()
      other.join()

    self._run(main())
    self.assertEqual(heard, ['soon'])

  def test_turn_after_the_end(self) -> None:
    """Qt may call the loop once more after it was told to go back: nothing
    runs then."""
    loop = CuteLoop()
    try:
      heard = []
      loop.call_soon(heard.append, 1)
      self.assertIsNone(loop._takeTurn())
      self.assertEqual(heard, [])
    finally:
      loop.close()

  def test_thread_asked_to_quit(self) -> None:
    """In a thread of its own the loop goes on once Qt asked the thread to
    quit, until the coroutine is done with its 'finally'."""
    from cutienator.QtCore import QThread
    heard = []

    async def main() -> None:
      """Has Qt ask, and tidies up."""
      QThread.currentThread().quit()
      try:
        await asyncio.sleep(10)
      finally:
        await asyncio.sleep(0.01)
        heard.append('tidied up')

    def work() -> None:
      """Runs it."""
      heard.append(self._run(main()))

    other = threading.Thread(target=work)
    other.start()
    other.join(20)
    self.assertEqual(heard, ['tidied up', None])

  def test_application_with_no_windows(self) -> None:
    """A QCoreApplication never tells of its last window."""
    app = self.app

    class Without:
      """Stands for one."""
      lastWindowClosed = None

      def __getattr__(self, name: str) -> Any:
        """The real one has the rest."""
        return getattr(app, name)

    async def main() -> str:
      """Waits a moment."""
      await asyncio.sleep(0.01)
      return 'done'

    with patch.object(CuteLoop, '_getApplication', return_value=Without()):
      with patch.object(CuteLoop, '_dropQuit'):
        self.assertEqual(self._run(main()), 'done')

  def test_broken_off_as_the_last_window_closes(self) -> None:
    """A coroutine that closes the last window and is broken off in the same
    turn leaves nothing behind: Qt is not asked to quit, and quits by itself
    again."""
    from cutienator.QtWidgets import QWidget
    before = QCoreApplication.isQuitLockEnabled()

    async def main() -> None:
      """Closes it, and is broken off as by 'Ctrl+C'."""
      window = QWidget()
      window.show()
      await asyncio.sleep(0.01)
      window.close()
      raise KeyboardInterrupt('stop')

    async def after() -> str:
      """Runs to its end."""
      await asyncio.sleep(0.02)
      return 'done'

    with self.assertRaises(KeyboardInterrupt):
      self._run(main())
    self.assertIs(QCoreApplication.isQuitLockEnabled(), before)
    self.assertEqual(self._run(after()), 'done')

  def test_loop_that_is_closed_or_runs(self) -> None:
    """'run_until_complete' of a loop that is closed raises as asyncio's
    own does."""
    loop = CuteLoop()
    loop.close()

    async def main() -> None:
      """Never runs."""

    waiting = main()
    with self.assertRaises(RuntimeError):
      loop.run_until_complete(waiting)
    waiting.close()

  def test_signal_handler_let_go_of(self) -> None:
    """A function at a signal of the system may be let go of while the loop
    runs and before."""
    if not hasattr(signal, 'SIGUSR1'):
      raise SkipTest('the system has no such signal')
    number = signal.SIGUSR1

    async def main() -> tuple:
      """Adds one and lets go of it."""
      loop = asyncio.get_running_loop()
      loop.add_signal_handler(number, print)
      return (loop.remove_signal_handler(number),
              loop.remove_signal_handler(number))

    self.assertEqual(self._run(main()), (True, False))
    loop = CuteLoop()
    try:
      self.assertIs(loop.remove_signal_handler(number), False)
    finally:
      loop.close()

  def test_selector_told_of_nothing(self) -> None:
    """A socket Qt found ready that another reader emptied first is no reason
    to run a turn, nor is one while nobody watches."""
    heard = []
    selector = CuteSelector()
    one, two = socket.socketpair()
    try:
      selector.register(one, 1)
      selector.startWatching(lambda: heard.append(1))
      selector._tell()
      self.assertEqual(heard, [])
      two.send(b'a')
      selector._tell()
      self.assertEqual(heard, [1])
      selector.stopWatching()
      selector._tell()
      self.assertEqual(heard, [1])
    finally:
      selector.close()
      one.close()
      two.close()

  @staticmethod
  def _run(main: Any) -> Any:
    """Runs a coroutine in a CuteLoop of its own."""
    loop = CuteLoop()
    try:
      return loop.run_until_complete(main)
    finally:
      loop.close()
