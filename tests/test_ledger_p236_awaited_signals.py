"""
Ledger P236: 'await button.clicked' in a coroutine waits until the signal is
emitted next, and gives what it hands over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import asyncio
import inspect
import os
import sys
import threading
import time
import warnings
from typing import Any
from unittest import TestCase, mock

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.cute import Signal  # NOQA
from cutienator.native import CuteLoop, NativeTasks  # NOQA
from cutienator.QtCore import QObject, QProcess, QStringListModel  # NOQA
from cutienator.QtCore import QThread, QTimer  # NOQA
from cutienator.QtGui import QStandardItemModel  # NOQA
from cutienator.QtWidgets import QApplication, QComboBox, QDialog  # NOQA
from cutienator.QtWidgets import QLineEdit, QPushButton, QWidget  # NOQA


class Teller(QObject):
  """Signals of a program."""
  nothing = Signal()
  one = Signal(int)
  two = Signal(int, str)
  anything = Signal(object)


def later(function: Any, *args: Any, after: int = 5) -> None:
  """Has Qt's loop call a function."""
  QTimer.singleShot(after, lambda: function(*args))


def countOf(signal: Any) -> int:
  """How many functions are connected to a signal of an object."""
  sender = signal._getTiedObject()
  place = (sender._addressAs('QObject'), signal.getFieldName())
  return len(Signal.__sender_records__.get(place, {}))


class TestAwaitedSignals(TestCase):
  """What a coroutine gets of 'await' on a signal."""

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the application."""
    cls.app = QApplication.instance() or QApplication([])
    cls.app.setQuitOnLastWindowClosed(False)

  def _run(self, coroutine: Any, limit: float = 10) -> Any:
    """Runs a coroutine on Qt's loop, for so long at most."""
    loop = CuteLoop()
    try:
      return loop.run_until_complete(asyncio.wait_for(coroutine, limit))
    finally:
      loop.close()

  def test_a_button(self) -> None:
    """The example: a press, and then the next line."""
    button, said = QPushButton('Press'), []

    async def main() -> Any:
      later(button.click)
      said.append('waits')
      checked = await button.clicked
      said.append('pressed')
      return checked

    self.assertIs(self._run(main()), False)
    self.assertEqual(said, ['waits', 'pressed'])
    self.assertEqual(countOf(button.clicked), 0)
    self.assertEqual(countOf(button.destroyed), 0)

  def test_what_it_gives(self) -> None:
    """None for nothing, the value for one, a tuple for several."""
    teller, thing = Teller(), object()

    async def main() -> list:
      later(teller.nothing.emit)
      found = [await teller.nothing]
      later(teller.one.emit, 7)
      found.append(await teller.one)
      later(teller.two.emit, 7, 'seven')
      found.append(await teller.two)
      later(teller.anything.emit, thing)
      found.append(await teller.anything)
      return found

    self.assertEqual(self._run(main()), [None, 7, (7, 'seven'), thing])

  def test_again_and_again(self) -> None:
    """In a loop, each time for the next one."""
    edit = QLineEdit()

    async def main() -> list:
      texts = []
      while len(texts) < 5:
        later(edit.setText, 'a' * (len(texts) + 1), after=0)
        texts.append(await edit.textChanged)
      return texts

    self.assertEqual(self._run(main()), ['a', 'aa', 'aaa', 'aaaa', 'aaaaa'])
    self.assertEqual(countOf(edit.textChanged), 0)

  def test_the_first_of_two_at_once(self) -> None:
    """Emitted twice before the coroutine goes on: it gets the first."""
    teller = Teller()

    def twice() -> None:
      teller.one.emit(1)
      teller.one.emit(2)

    async def main() -> Any:
      later(twice)
      return await teller.one

    self.assertEqual(self._run(main()), 1)

  def test_with_the_functions_of_asyncio(self) -> None:
    """'wait_for' that runs out, and 'gather'."""
    one, two = Teller(), Teller()

    async def main() -> Any:
      with self.assertRaises(asyncio.TimeoutError):
        await asyncio.wait_for(one.one, 0.05)
      self.assertEqual(countOf(one.one), 0)
      later(one.one.emit, 1, after=20)
      later(two.one.emit, 2)
      return await asyncio.gather(one.one, two.one)

    self.assertEqual(self._run(main()), [1, 2])

  def test_cancelled(self) -> None:
    """A task that is cancelled listens no more."""
    teller = Teller()

    async def wait() -> None:
      await teller.nothing

    async def main() -> None:
      task = asyncio.ensure_future(wait())
      await asyncio.sleep(0.01)
      self.assertEqual(countOf(teller.nothing), 1)
      task.cancel()
      with self.assertRaises(asyncio.CancelledError):
        await task
      self.assertEqual(countOf(teller.nothing), 0)
      teller.nothing.emit()

    self._run(main())

  def test_an_object_qt_removes(self) -> None:
    """The window goes with its button: nobody will press it."""
    window = QWidget()
    button = QPushButton('Press', window)

    async def main() -> None:
      later(window.deleteLater)
      with self.assertRaises(RuntimeError) as caught:
        await button.clicked
      self.assertIn("QPushButton whose signal 'clicked'",
                    str(caught.exception))
      with self.assertRaises(RuntimeError):
        await button.clicked

    self._run(main())

  def test_the_end_of_an_object(self) -> None:
    """'destroyed' itself is awaited."""
    held = QObject()

    async def main() -> str:
      later(held.deleteLater)
      await held.destroyed
      return 'gone'

    self.assertEqual(self._run(main()), 'gone')

  def test_a_form_in_brackets(self) -> None:
    """One form of a signal with several, and the first without."""
    model = QStringListModel(['a', 'b'])
    box = QComboBox()
    box.setModel(model)

    class Both(QObject):
      """A signal with two forms, as connected methods name them."""
      told = Signal(int)

    both = Both()

    async def main() -> tuple:
      later(both.told[int].emit, 5)
      number = await both.told[int]
      later(box.setCurrentIndex, 1)
      return number, await box.currentTextChanged

    self.assertEqual(self._run(main()), (5, 'b'))

  def test_from_another_thread(self) -> None:
    """Emitted in a thread of Python, and by a QThread that ends."""
    teller, here = Teller(), threading.get_ident()

    class Worker(QThread):
      """Does next to nothing."""

      def run(self) -> None:
        """Runs in its own thread."""
        self.msleep(5)

    async def main() -> Any:
      thread = threading.Timer(0.02, lambda: teller.one.emit(3))
      thread.start()
      number = await teller.one
      self.assertEqual(threading.get_ident(), here)
      thread.join()
      worker = Worker()
      worker.start()
      await worker.finished
      self.assertTrue(worker.wait(1000))
      return number

    self.assertEqual(self._run(main()), 3)

  def test_a_process(self) -> None:
    """Two values: how it ended, and with what number."""

    async def main() -> Any:
      process = QProcess()
      process.start(sys.executable, ['-c', 'raise SystemExit(3)'])
      return await process.finished

    code, status = self._run(main())
    self.assertEqual(code, 3)
    self.assertEqual(status, QProcess.ExitStatus.NormalExit)

  def test_while_a_dialog_is_open(self) -> None:
    """The coroutine goes on inside a dialog a function opened."""
    dialog, button = QDialog(), QPushButton('Press')

    async def main() -> Any:
      later(dialog.exec)
      later(button.click, after=40)
      await button.clicked
      self.assertTrue(dialog.isVisible())
      dialog.accept()
      return await asyncio.sleep(0, 'done')

    self.assertEqual(self._run(main()), 'done')

  def test_beside_qts_loop(self) -> None:
    """'NativeTasks' awaits in a thread of its own."""
    teller, found = Teller(), []

    async def main() -> Any:
      return await teller.one

    def end(number: int) -> None:
      found.append(number)
      self.app.quit()

    NativeTasks.later(main(), end)
    later(teller.one.emit, 4, after=100)
    later(self.app.quit, after=5000)
    self.app.exec()
    self.assertEqual(found, [4])

  def test_no_loop_of_qt(self) -> None:
    """Under asyncio's own loop a warning says that Qt cannot run; what
    Python emits is heard."""
    teller = Teller()

    async def main() -> Any:
      asyncio.get_running_loop().call_later(0.01, teller.one.emit, 6)
      return await teller.one

    with warnings.catch_warnings(record=True) as caught:
      warnings.simplefilter('always')
      loop = asyncio.new_event_loop()
      try:
        self.assertEqual(loop.run_until_complete(main()), 6)
      finally:
        loop.close()
    self.assertEqual([one.category for one in caught], [RuntimeWarning])
    self.assertIn('loop_factory=CuteLoop', str(caught[0].message))
    self.assertEqual(caught[0].filename, __file__)

  def test_the_signal_of_a_class(self) -> None:
    """It is the declaration, and no object emits it."""

    async def main() -> None:
      with self.assertRaises(TypeError):
        await QPushButton.clicked

    self._run(main())
    self.assertFalse(inspect.isawaitable(QPushButton.clicked))
    self.assertTrue(inspect.isawaitable(QPushButton('a').clicked))

  def test_a_stand_in_for_a_signal(self) -> None:
    """'mock.patch.object' of a class's signal gives one that emits."""
    with mock.patch.object(Teller, 'one') as one:
      Teller().one.emit(3)
      one.emit.assert_called_once_with(3)
    self.assertIsInstance(Teller.one, Signal)

  def test_two_at_once_after_some_work(self) -> None:
    """What Qt has ready as the coroutine comes to 'gather' is heard by both
    tasks it makes."""

    async def main() -> list:
      one, two = Teller(), Teller()
      QTimer.singleShot(0, lambda: (one.one.emit(1), two.one.emit(2)))
      time.sleep(0.01)
      return await asyncio.gather(one.one, two.one)

    for _ in range(5):
      self.assertEqual(self._run(main(), 3), [1, 2])

  def test_whichever_comes_first(self) -> None:
    """By 'asyncio.wait', as the docstring has it."""
    dialog = QDialog()

    async def main() -> Any:
      dialog.open()
      later(dialog.accept)
      waits = [asyncio.ensure_future(one) for one in (
          dialog.accepted, dialog.rejected)]
      done, left = await asyncio.wait(
          waits, return_when=asyncio.FIRST_COMPLETED)
      for one in left:
        one.cancel()
      await asyncio.sleep(0)
      return waits[0] in done, waits[1] in left

    self.assertEqual(self._run(main()), (True, True))
    self.assertEqual(countOf(dialog.rejected), 0)

  def test_a_thread_that_ended_already(self) -> None:
    """'finished' of a QThread that was quicker, and of one that quits."""

    async def main() -> str:
      quick = QThread()
      quick.start()
      quick.quit()
      self.assertTrue(quick.wait(3000))
      await quick.finished
      slow = QThread()
      slow.start()
      later(slow.quit)
      await slow.finished
      return 'both'

    self.assertEqual(self._run(main()), 'both')

  def test_a_worker_that_goes_at_once(self) -> None:
    """It tells its result in a thread of its own, and removes itself."""

    class Worker(QObject):
      """Tells one number."""
      done = Signal(int)

      def work(self) -> None:
        """Runs in the other thread."""
        self.done.emit(7)

    async def one(thread: QThread) -> Any:
      worker = Worker()
      worker.moveToThread(thread)
      worker.done.connect(worker.deleteLater)
      QTimer.singleShot(0, worker.work)
      return await worker.done

    async def main() -> list:
      thread = QThread()
      thread.start()
      found = [await one(thread) for _ in range(100)]
      thread.quit()
      await thread.finished
      return found

    self.assertEqual(self._run(main(), 30), [7] * 100)

  def test_a_row_that_goes_meanwhile(self) -> None:
    """The index is that of the row as the coroutine goes on."""
    model = QStandardItemModel(3, 1)
    model.setData(model.index(2, 0), 'last')

    def change(ends: bool) -> None:
      model.setData(model.index(2, 0), 'new')
      if ends:
        model.clear()
      else:
        model.removeRow(0)

    async def main() -> Any:
      later(change, False)
      first, last, roles = await model.dataChanged
      self.assertEqual(first.row(), 1)
      self.assertEqual(first.data().value(), 'new')
      model.insertRow(0)
      later(change, True)
      first, last, roles = await model.dataChanged
      self.assertFalse(first.isValid())
      self.assertIsNone(first.data().value())

    self._run(main())

  def test_a_name_of_the_program(self) -> None:
    """'self.thread', as many programs have it, beside Qt's loop."""

    class Worker(QObject):
      """Has its thread at the name of Qt's function."""
      done = Signal(int)

      def __init__(self) -> None:
        super().__init__()
        self.thread = 'mine'

    worker, found = Worker(), []

    async def main() -> Any:
      return await worker.done

    NativeTasks.later(main(), lambda one: (
        found.append(one), self.app.quit()))
    later(worker.done.emit, 4, after=100)
    later(self.app.quit, after=5000)
    self.app.exec()
    self.assertEqual(found, [4])

  def test_as_the_program_quits(self) -> None:
    """What stands after 'await app.aboutToQuit' is done, up to the next
    'await'."""
    said = []

    async def main() -> None:
      later(self.app.quit)
      await self.app.aboutToQuit
      said.append('saved')
      try:
        await asyncio.sleep(5)
        said.append('slept')
      finally:
        said.append('ended')

    loop = CuteLoop()
    try:
      self.assertIsNone(loop.run_until_complete(main()))
    finally:
      loop.close()
    self.assertEqual(said, ['saved', 'ended'])

  def test_a_loop_that_is_closed(self) -> None:
    """A task left over on it hears nothing, and nothing is raised."""
    button = QPushButton('a')

    async def wait() -> None:
      await button.clicked

    async def main() -> Any:
      task = asyncio.ensure_future(wait())
      await asyncio.sleep(0.01)
      return task

    loop = CuteLoop()
    task = loop.run_until_complete(main())
    loop.close()
    button.click()
    self.assertFalse(task.done())
    task.get_coro().close()
    task._log_destroy_pending = False
    self.assertEqual(countOf(button.clicked), 0)
