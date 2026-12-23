"""
Ledger P224: coroutines of asyncio on Qt's own loop, where they work with
windows: 'asyncio.run(main(), loop_factory=CuteLoop)'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import asyncio
import gc
import os
import resource
import signal
import subprocess
import sys
import threading
import time
import weakref
from typing import Any, List
from unittest import TestCase, skipIf

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QObject, QThread, QTimer  # NOQA
from cutienator.QtWidgets import QApplication, QDialog, QLabel  # NOQA
from cutienator.QtWidgets import QPushButton, QWidget  # NOQA
from cutienator.native import CuteLoop  # NOQA


def run(coroutine: Any) -> Any:
  """Runs one, as 'asyncio.run(..., loop_factory=CuteLoop)' of Python 3.12
  and later does."""
  loop = CuteLoop()
  try:
    return loop.run_until_complete(coroutine)
  finally:
    tasks = asyncio.all_tasks(loop)
    for task in tasks:
      task.cancel()
    loop.run_until_complete(asyncio.gather(
        *tasks, return_exceptions=True) if tasks else asyncio.sleep(0))
    loop.run_until_complete(loop.shutdown_asyncgens())
    loop.close()


class TestCuteLoop(TestCase):
  """Coroutines on Qt's loop."""

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the application."""
    cls.app = QApplication.instance() or QApplication([])

  def setUp(self) -> None:
    """Counts how often the program is told that it quits."""
    self.quits = []  # type: List[int]
    self.app.aboutToQuit.connect(self._noteQuit)

  def tearDown(self) -> None:
    """Counts no more."""
    self.app.aboutToQuit.disconnect(self._noteQuit)

  def _noteQuit(self) -> None:
    """The program is told that it quits."""
    self.quits.append(1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What it runs   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_coroutine_works_with_a_window(self) -> None:
    """In Qt's thread, while Qt runs, and gives what it returns."""
    async def main() -> Any:
      label, ticks, timer = QLabel('wait'), [], QTimer()
      timer.timeout.connect(lambda: ticks.append(1))
      timer.start(5)
      label.show()
      await asyncio.sleep(0.1)
      label.setText('done')
      return label.text(), len(ticks) > 5, QThread.currentThread() is (
          self.app.thread())

    self.assertEqual(run(main()), ('done', True, True))
    self.assertEqual(self.quits, [])

  @skipIf(sys.version_info < (3, 12), "'loop_factory' is of Python 3.12")
  def test_asyncio_run(self) -> None:
    """As it is meant to be written."""
    async def main(value: int) -> int:
      await asyncio.sleep(0)
      return value

    for value in range(3):
      self.assertEqual(
          asyncio.run(main(value), loop_factory=CuteLoop), value)

  def test_tasks_from_a_signal(self) -> None:
    """A function connected to a signal starts a task, at once."""
    async def main() -> List[str]:
      seen, button, done = [], QPushButton('go'), asyncio.Event()

      async def work() -> None:
        seen.append('work')
        await asyncio.sleep(0.01)
        seen.append('worked')
        done.set()

      button.clicked.connect(lambda: asyncio.ensure_future(work()))
      QTimer.singleShot(10, button.click)
      await asyncio.wait_for(done.wait(), 20)
      return seen

    self.assertEqual(run(main()), ['work', 'worked'])

  def test_callbacks_from_a_function_of_qt(self) -> None:
    """'call_soon', 'call_later' and a result set while nothing of asyncio
    runs wake the loop."""
    async def main() -> Any:
      loop, seen = asyncio.get_running_loop(), []
      future = loop.create_future()

      def told() -> None:
        loop.call_soon(seen.append, 'soon')
        loop.call_later(0.02, seen.append, 'later')
        loop.call_later(0.05, future.set_result, 'result')

      QTimer.singleShot(10, told)
      before = time.monotonic()
      result = await asyncio.wait_for(future, 20)
      return result, seen, time.monotonic() - before < 5

    self.assertEqual(run(main()), ('result', ['soon', 'later'], True))

  def test_the_order_and_the_time(self) -> None:
    """Timers run in their order, and not before their time."""
    async def main() -> Any:
      loop, seen = asyncio.get_running_loop(), []
      start = loop.time()
      for wait in (0.05, 0.01, 0.03, 0.02, 0.04):
        loop.call_later(wait, lambda wait=wait: seen.append(
            (wait, loop.time() - start >= wait - 0.001)))
      await asyncio.sleep(0.08)
      return seen

    self.assertEqual(run(main()), [
        (one / 100, True) for one in range(1, 6)])

  def test_sockets(self) -> None:
    """A server and a client, small pieces and much at once."""
    async def main() -> Any:
      async def serve(reader: Any, writer: Any) -> None:
        while True:
          data = await reader.read(100000)
          if not data:
            break
          writer.write(data.upper())
          await writer.drain()
        writer.close()

      server = await asyncio.start_server(serve, '127.0.0.1', 0)
      reader, writer = await asyncio.open_connection(
          *server.sockets[0].getsockname())
      for place in range(50):
        writer.write(b'word%02d' % place)
        self.assertEqual(await reader.readexactly(6), b'WORD%02d' % place)
      whole = b'x' * 3000000
      writer.write(whole)
      back = await reader.readexactly(len(whole))
      writer.close()
      server.close()
      return back == whole.upper()

    self.assertTrue(run(main()))

  def test_no_connection(self) -> None:
    """One that is refused raises, and is not waited for."""
    async def main() -> None:
      server = await asyncio.start_server(print, '127.0.0.1', 0)
      where = server.sockets[0].getsockname()
      server.close()
      await server.wait_closed()
      await asyncio.open_connection(*where)

    with self.assertRaises(ConnectionRefusedError):
      run(main())

  @skipIf(sys.platform == 'win32', 'asyncio has them on another loop alone')
  def test_a_process(self) -> None:
    """Its input, its output and its end."""
    async def main() -> Any:
      process = await asyncio.create_subprocess_exec(
          sys.executable, '-c', 'print(input()[::-1]); raise SystemExit(4)',
          stdin=subprocess.PIPE, stdout=subprocess.PIPE)
      out, _ = await process.communicate(b'olleh\n')
      return out.split(), process.returncode

    self.assertEqual(run(main()), ([b'hello'], 4))

  def test_another_thread(self) -> None:
    """'run_in_executor', and a call from a thread."""
    async def main() -> Any:
      loop, future = asyncio.get_running_loop(), None
      future = loop.create_future()
      threading.Timer(0.02, lambda: loop.call_soon_threadsafe(
          future.set_result, 5)).start()
      return await loop.run_in_executor(None, threading.get_ident) != (
          threading.get_ident()), await asyncio.wait_for(future, 20)

    self.assertEqual(run(main()), (True, 5))

  def test_in_a_thread_of_its_own(self) -> None:
    """The loop made and run outside Qt's thread."""
    out = []

    async def main() -> int:
      await asyncio.sleep(0.02)
      return await asyncio.get_running_loop().run_in_executor(None, int, '7')

    thread = threading.Thread(target=lambda: out.append(run(main())))
    thread.start()
    thread.join(20)
    self.assertEqual(out, [7])

  def test_an_asynchronous_generator_is_closed(self) -> None:
    """One left in the middle, as the loop ends."""
    seen = []

    async def count() -> Any:
      try:
        yield 1
        yield 2
      finally:
        await asyncio.sleep(0)
        seen.append('closed')

    async def main() -> None:
      self.held = count()
      async for _ in self.held:
        break

    run(main())
    self.assertEqual(seen, ['closed'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Loops of Qt inside it  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_dialog_in_a_coroutine(self) -> None:
    """The others go on, and costs nothing while it is open."""
    async def main() -> Any:
      names, dialog = set(), QDialog()

      async def tick() -> None:
        while True:
          names.add(asyncio.current_task() is other)
          await asyncio.sleep(0.05)

      other, mine = asyncio.ensure_future(tick()), asyncio.current_task()
      QTimer.singleShot(1000, dialog.accept)
      before = resource.getrusage(resource.RUSAGE_SELF).ru_utime
      code = dialog.exec()
      spent = resource.getrusage(resource.RUSAGE_SELF).ru_utime - before
      same = asyncio.current_task() is mine
      other.cancel()
      return code, names, same, spent < 0.5

    self.assertEqual(run(main()), (1, {True}, True, True))

  def test_callbacks_left_by_a_turn_with_a_dialog(self) -> None:
    """Each runs once, those that waited behind the dialog inside it."""
    async def main() -> Any:
      loop, seen = asyncio.get_running_loop(), []
      window = QWidget()
      window.show()
      dialog = QDialog(window)

      def opens() -> None:
        QTimer.singleShot(100, dialog.accept)
        seen.append('open')
        dialog.exec()
        seen.append('shut')

      loop.call_soon(opens)
      for number in range(5):
        loop.call_soon(seen.append, number)
      await asyncio.sleep(0.2)
      return seen

    self.assertEqual(run(main()), ['open', 0, 1, 2, 3, 4, 'shut'])

  def test_a_dialog_of_a_slot(self) -> None:
    """The coroutine goes on beside it, and its end leaves the dialog to the
    user."""
    async def main() -> Any:
      dialog = QDialog()

      def opens() -> None:
        QTimer.singleShot(300, dialog.accept)
        self.code = dialog.exec()

      QTimer.singleShot(0, opens)
      for _ in range(5):
        await asyncio.sleep(0.01)
      return dialog.isVisible()

    self.assertTrue(run(main()))
    self.assertEqual(self.code, 1)

  def test_inside_a_running_loop_of_qt(self) -> None:
    """A slot of 'app.exec()' runs a coroutine, and waits for it."""
    out = []

    async def main() -> int:
      await asyncio.sleep(0.02)
      return 6

    def slot() -> None:
      out.append(run(main()))
      self.app.exit(3)

    QTimer.singleShot(0, slot)
    self.assertEqual((self.app.exec(), out), (3, [6]))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  How it ends  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_last_window_closed(self) -> None:
    """The coroutine is cancelled, may await in its 'finally', and None comes
    back."""
    seen = []

    async def main() -> str:
      window = QWidget()
      window.show()
      QTimer.singleShot(20, window.close)
      try:
        await asyncio.Event().wait()
      except asyncio.CancelledError:
        await asyncio.sleep(0.02)
        seen.append('saved')
        raise
      return 'never'

    self.assertIsNone(run(main()))
    self.assertEqual((seen, self.quits), (['saved'], [1]))

  def test_quit(self) -> None:
    """'app.quit()', and a coroutine that catches the cancelling."""
    async def main() -> str:
      QTimer.singleShot(10, self.app.quit)
      try:
        await asyncio.sleep(20)
      except asyncio.CancelledError:
        return 'caught'
      return 'never'

    self.assertEqual(run(main()), 'caught')

  def test_its_own_last_window(self) -> None:
    """A coroutine that closes the last window goes on, more than once; then
    'app.quit()' is heard."""
    async def main() -> Any:
      for _ in range(2):
        window = QWidget()
        window.show()
        await asyncio.sleep(0.02)
        window.close()
        await asyncio.sleep(0.02)
      seen.append('went on')
      QTimer.singleShot(0, self.app.quit)
      await asyncio.sleep(20)

    seen = []
    self.assertIsNone(run(main()))
    self.assertEqual((seen, self.quits), (['went on'], [1]))

  def test_quit_inside_a_running_loop_of_qt(self) -> None:
    """Qt starts no loop any more then, and the coroutine still ends well."""
    seen = []

    async def main() -> None:
      try:
        await asyncio.sleep(20)
      finally:
        await asyncio.sleep(0.05)
        seen.append('saved')

    QTimer.singleShot(0, lambda: seen.append(run(main())))
    QTimer.singleShot(50, self.app.quit)
    self.app.exec()
    self.assertEqual(seen, ['saved', None])

  def test_what_it_raises(self) -> None:
    """Of the coroutine, of a function Qt calls, and 'sys.exit'."""
    async def fails() -> None:
      await asyncio.sleep(0)
      raise ValueError('mine')

    async def slot() -> None:
      QTimer.singleShot(0, lambda: 1 / 0)
      await asyncio.sleep(20)

    async def exits() -> None:
      await asyncio.sleep(0)
      sys.exit(3)

    for main, kind in ((fails, ValueError), (slot, ZeroDivisionError),
                       (exits, SystemExit)):
      with self.assertRaises(kind):
        run(main())

  @skipIf(sys.platform == 'win32', 'no way to send it to oneself alone')
  @skipIf(sys.version_info < (3, 12), "'loop_factory' is of Python 3.12")
  def test_ctrl_c(self) -> None:
    """Heard at once, while the coroutine sleeps, and more than once in a
    program; also after a signal of its own was let go of."""
    seen = []

    async def main(own: bool) -> None:
      if own:
        loop = asyncio.get_running_loop()
        loop.add_signal_handler(signal.SIGUSR1, print)
        loop.remove_signal_handler(signal.SIGUSR1)
      threading.Timer(
          0.05, lambda: os.kill(os.getpid(), signal.SIGINT)).start()
      try:
        await asyncio.sleep(20)
      finally:
        seen.append('finally')

    #  A program started in the background by a shell has it ignored.
    heard = signal.signal(signal.SIGINT, signal.default_int_handler)
    self.addCleanup(signal.signal, signal.SIGINT, heard)
    before, start = signal.set_wakeup_fd(-1), time.monotonic()
    for own in (False, True):
      with self.assertRaises(KeyboardInterrupt):
        asyncio.run(main(own), loop_factory=CuteLoop)
    self.assertEqual(seen, ['finally', 'finally'])
    self.assertLess(time.monotonic() - start, 10)
    self.assertEqual(signal.set_wakeup_fd(before), -1)

  @staticmethod
  def _press(*waits: float) -> None:
    """Sends Ctrl+C to this program, once after each time."""
    for wait in waits:
      threading.Timer(
          wait, lambda: os.kill(os.getpid(), signal.SIGINT)).start()

  @skipIf(sys.platform == 'win32', 'no way to send it to oneself alone')
  @skipIf(sys.version_info < (3, 8), "'sys.unraisablehook' is of Python 3.8")
  def test_ctrl_c_raised_as_a_function_is_entered(self) -> None:
    """Python raises KeyboardInterrupt before the first line of the function
    Qt called: it comes out all the same, of 'run_forever',
    'run_until_complete' and 'app.exec()', each time."""
    heard = signal.signal(signal.SIGINT, signal.default_int_handler)
    self.addCleanup(signal.signal, signal.SIGINT, heard)

    async def main() -> None:
      await asyncio.sleep(20)

    def forever() -> None:
      loop = CuteLoop()
      try:
        loop.run_forever()
      finally:
        loop.close()

    def plain() -> None:
      timer = QTimer()
      timer.timeout.connect(lambda: None)
      timer.start(1)
      self.app.exec()

    start = time.monotonic()
    for way in (forever, lambda: run(main()), plain):
      for _ in range(5):
        self._press(0.03)
        with self.assertRaises(KeyboardInterrupt):
          way()
    self.assertLess(time.monotonic() - start, 15)

  @skipIf(sys.platform == 'win32', 'no way to send it to oneself alone')
  @skipIf(sys.version_info < (3, 12), "'loop_factory' is of Python 3.12")
  def test_a_second_ctrl_c(self) -> None:
    """It ends a coroutine that takes long to end after the first."""
    heard = signal.signal(signal.SIGINT, signal.default_int_handler)
    self.addCleanup(signal.signal, signal.SIGINT, heard)

    async def main() -> None:
      try:
        await asyncio.sleep(20)
      finally:
        await asyncio.sleep(20)

    start = time.monotonic()
    self._press(0.05, 0.3)
    with self.assertRaises(KeyboardInterrupt):
      asyncio.run(main(), loop_factory=CuteLoop)
    self.assertLess(time.monotonic() - start, 10)

  @skipIf(sys.version_info < (3, 12), "'loop_factory' is of Python 3.12")
  def test_what_is_left_over_ends_well(self) -> None:
    """A task left over that closes the last window as it ends, and one
    there when the program quits, in a loop of Qt that runs already."""
    seen = []

    async def left(window: Any = None) -> None:
      try:
        await asyncio.sleep(20)
      finally:
        if window is not None:
          window.close()
        await asyncio.sleep(0.03)
        seen.append('saved')

    async def main() -> int:
      window = QWidget()
      window.show()
      self.task = asyncio.ensure_future(left(window))
      await asyncio.sleep(0.02)
      return 5

    async def waits() -> None:
      self.task = asyncio.ensure_future(left())
      await asyncio.sleep(20)

    async def fails() -> None:
      self.task = asyncio.ensure_future(left())
      QTimer.singleShot(10, lambda: 1 / 0)
      await asyncio.sleep(20)

    self.assertEqual(asyncio.run(main(), loop_factory=CuteLoop), 5)
    self.assertEqual(seen, ['saved'])
    QTimer.singleShot(0, lambda: seen.append(
        asyncio.run(waits(), loop_factory=CuteLoop)))
    QTimer.singleShot(50, self.app.quit)
    self.app.exec()
    self.assertEqual(seen, ['saved', 'saved', None])
    QTimer.singleShot(0, lambda: asyncio.run(
        fails(), loop_factory=CuteLoop))
    with self.assertRaises(ZeroDivisionError):
      self.app.exec()
    self.assertEqual(seen[3:], ['saved'])

  def test_quit_with_a_gather(self) -> None:
    """None comes back, as of a coroutine."""
    async def one() -> None:
      await asyncio.sleep(20)

    loop = CuteLoop()

    async def both() -> None:
      await asyncio.gather(one(), one())

    QTimer.singleShot(20, self.app.quit)
    self.assertIsNone(loop.run_until_complete(both()))
    tasks = [loop.create_task(one()) for _ in range(2)]
    QTimer.singleShot(20, self.app.quit)
    self.assertIsNone(loop.run_until_complete(asyncio.gather(*tasks)))
    loop.close()

  def test_asked_again_inside_a_running_loop_of_qt(self) -> None:
    """A coroutine that goes on is asked at the next 'quit' too."""
    seen = []

    async def main() -> None:
      for _ in range(2):
        try:
          await asyncio.sleep(20)
        except asyncio.CancelledError:
          seen.append('asked')
          QTimer.singleShot(20, self.app.quit)

    QTimer.singleShot(0, lambda: run(main()))
    QTimer.singleShot(20, self.app.quit)
    self.app.exec()
    self.assertEqual(seen, ['asked', 'asked'])

  def test_its_own_last_window_and_the_events_after(self) -> None:
    """A splash screen: Qt is asked for its events in the same step."""
    async def main() -> str:
      splash = QWidget()
      splash.show()
      await asyncio.sleep(0.01)
      splash.close()
      self.app.processEvents()
      await asyncio.sleep(0.02)
      return 'went on'

    self.assertEqual(run(main()), 'went on')
    self.assertTrue(self.app.isQuitLockEnabled())

  def test_a_dialog_that_outlives_the_coroutine(self) -> None:
    """Inside a loop of Qt that runs already: tasks go on until it is shut,
    and the machine is not kept busy."""
    ticks = []

    async def tick() -> None:
      while True:
        ticks.append(1)
        await asyncio.sleep(0.01)

    async def main() -> None:
      dialog = QDialog()
      QTimer.singleShot(500, dialog.accept)
      QTimer.singleShot(0, dialog.exec)
      self.task = asyncio.ensure_future(tick())
      await asyncio.sleep(0.05)

    window = QWidget()
    window.show()
    QTimer.singleShot(0, lambda: (run(main()), self.app.quit()))
    before = resource.getrusage(resource.RUSAGE_SELF).ru_utime
    self.app.exec()
    window.close()
    spent = resource.getrusage(resource.RUSAGE_SELF).ru_utime - before
    self.assertGreater(len(ticks), 20)
    self.assertLess(spent, 0.4)

  @skipIf(sys.version_info < (3, 12), 'eager tasks are of Python 3.12')
  def test_an_eager_task_with_a_dialog(self) -> None:
    """It runs in the slot itself, and others go on inside its dialog."""
    async def main() -> Any:
      loop, seen = asyncio.get_running_loop(), []
      loop.set_task_factory(asyncio.eager_task_factory)
      window = QWidget()
      window.show()

      async def opens() -> None:
        dialog = QDialog(window)
        QTimer.singleShot(200, dialog.accept)
        dialog.exec()
        seen.append('shut')

      QTimer.singleShot(0, lambda: asyncio.ensure_future(opens()))
      for _ in range(5):
        await asyncio.sleep(0.02)
        seen.append('on')
      await asyncio.sleep(0.2)
      return seen

    self.assertEqual(run(main()), ['on'] * 5 + ['shut'])

  def test_debug_mode_names_the_line_of_the_program(self) -> None:
    """As asyncio's own loop."""
    loop = CuteLoop()
    loop.set_debug(True)
    soon, later = loop.call_soon(print), loop.call_later(20, print)
    self.assertIn('test_ledger_p224', repr(soon).split('created at')[1])
    self.assertIn('test_ledger_p224',
                  repr(loop.call_at(5, print)).split('created at')[1])
    soon.cancel()
    later.cancel()
    loop.close()

  def test_run_forever(self) -> None:
    """In the place of 'app.exec()': until the program quits, or 'stop'."""
    seen, loop = [], CuteLoop()

    async def work() -> None:
      await asyncio.sleep(0.01)
      seen.append('worked')

    QTimer.singleShot(0, lambda: asyncio.ensure_future(work()))
    QTimer.singleShot(100, self.app.quit)
    loop.run_forever()
    self.assertEqual((seen, self.quits), (['worked'], [1]))
    QTimer.singleShot(10, loop.stop)
    loop.run_forever()
    loop.stop()
    loop.run_forever()
    self.assertEqual(self.quits, [1])
    loop.close()

  def test_no_application(self) -> None:
    """Said at once, and in words."""
    text = """
import asyncio
from cutienator.native import CuteLoop
async def main(): pass
try:
  CuteLoop()
except RuntimeError as error:
  print('QApplication' in str(error))
"""
    done = subprocess.run([sys.executable, '-c', text], timeout=120,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    self.assertEqual(done.stdout.split(), [b'True'])

  def test_nothing_is_held(self) -> None:
    """The loop goes after its end, and what its coroutine had."""
    class Told(QObject):
      """An object of the program."""

    held = []

    async def main() -> None:
      told = Told()
      held.append(weakref.ref(told))
      held.append(weakref.ref(asyncio.get_running_loop()))
      await asyncio.sleep(0.01)

    run(main())
    gc.collect()
    self.assertEqual([one() for one in held], [None, None])
