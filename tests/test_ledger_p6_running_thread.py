"""
The ledger's P6 (his word of 2026-12-13, "Yes, build it that way"): a
thread that runs holds its QThread, as a thread of Python that runs holds
its 'threading.Thread'.

1. While its thread runs, cutienator keeps the QThread alive, whoever
   else refers to it.
2. When the thread has finished, cutienator drops its reference and the
   object goes like any other.
3. At the end of the program, cutienator calls 'quit' on each thread
   still running, which stops its event loop, and waits for it. A thread
   whose own 'run' never returns holds the program open, exactly as a
   Python thread does.

Before, a program that dropped its last reference to a QThread whose
thread ran ended with exit code 134: Qt's "QThread: Destroyed while
thread is still running". See 'QThread.start'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import signal
import subprocess
import sys
import time
import weakref
from typing import TYPE_CHECKING
from unittest import TestCase, main, skipIf

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List


def _makeApp() -> Any:
  """Gives the application of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _childEnv() -> Dict[str, str]:
  """Gives the environment of a program of Python run in a process of
  its own: offscreen, with this cutienator found first."""
  import cutienator
  found = os.path.dirname(os.path.dirname(os.path.abspath(
      cutienator.__file__)))
  paths = [found] + [
      os.path.abspath(each)
      for each in os.environ.get('PYTHONPATH', '').split(os.pathsep)
      if each]
  env = dict(os.environ, PYTHONPATH=os.pathsep.join(paths))
  env.setdefault('QT_QPA_PLATFORM', 'offscreen')
  return env


def _runChild(code: str) -> Any:
  """Runs a program of Python in a process of its own, and gives what
  'subprocess.run' gives, its output and errors together in 'stdout'."""
  return subprocess.run(
      [sys.executable, '-B', '-c', code], env=_childEnv(),
      stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
      universal_newlines=True, timeout=600)


#  A QThread is started and the one reference to it dropped, while its
#  thread runs its loop of events: nothing ever asks it to quit.
DROPPED_CHILD = '''
import gc
import sys
from cutienator.QtCore import QCoreApplication, QThread

app = QCoreApplication(sys.argv[:1])
thread = QThread()
thread.start()
print('running', thread.isRunning(), flush=True)
del thread
gc.collect()
print('end of script', flush=True)
'''

#  The same with no application at all.
NO_APPLICATION_CHILD = '''
import gc
from cutienator.QtCore import QThread

QThread().start()
gc.collect()
print('end of script', flush=True)
'''

#  A function of Python runs in a thread nothing refers to, and takes
#  longer than the program.
CREATE_CHILD = '''
import sys
import time
from cutienator.QtCore import QCoreApplication, QThread

app = QCoreApplication(sys.argv[:1])


def work():
  time.sleep(0.5)
  print('work done', flush=True)


QThread.create(work).start()
print('end of script', flush=True)
'''

#  A class of a program writes 'run' anew, and nothing refers to its
#  object.
SUBCLASS_CHILD = '''
import sys
import time
from cutienator.QtCore import QCoreApplication, QThread

app = QCoreApplication(sys.argv[:1])


class Worker(QThread):

  def run(self):
    time.sleep(0.5)
    print('run done', flush=True)


Worker().start()
print('end of script', flush=True)
'''

#  A thread started by a thread, each by a function nothing refers to.
NESTED_CHILD = '''
import sys
import time
from cutienator.QtCore import QCoreApplication, QThread

app = QCoreApplication(sys.argv[:1])


def inner():
  time.sleep(0.3)
  print('inner done', flush=True)


def outer():
  QThread.create(inner).start()
  print('outer done', flush=True)


QThread.create(outer).start()
print('end of script', flush=True)
'''

#  The function of one thread raises after the program has ended, and
#  another thread takes longer still.
RAISING_CHILD = '''
import sys
import time
from cutienator.QtCore import QCoreApplication, QThread

app = QCoreApplication(sys.argv[:1])


def work():
  time.sleep(0.3)
  raise ValueError('raised in the thread')


def other():
  time.sleep(0.8)
  print('other done', flush=True)


QThread.create(work).start()
QThread.create(other).start()
print('end of script', flush=True)
'''

#  The 'run' of a thread never returns.
FOREVER_CHILD = '''
import sys
import time
from cutienator.QtCore import QCoreApplication, QThread

app = QCoreApplication(sys.argv[:1])


class Worker(QThread):

  def run(self):
    while True:
      time.sleep(0.05)


Worker().start()
print('end of script', flush=True)
'''


class TestLedgerP6RunningThread(TestCase):
  """A thread that runs holds its QThread."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, whose loop of events hands 'finished' on."""
    cls.app = _makeApp()

  @staticmethod
  def _isHeld(address: int) -> bool:
    """Says whether cutienator holds the QThread at an address."""
    from cutienator.QtCore import QThread
    return address in QThread.__running_threads__

  def test_held_while_its_thread_runs(self) -> None:
    """Point 1: a QThread started and dropped stays alive while its
    thread runs."""
    from cutienator.QtCore import QThread
    thread = QThread()
    thread.start()
    address = thread.uglySide.getAddress()
    found = weakref.ref(thread)
    del thread
    gc.collect()
    self.assertIsNotNone(found())
    self.assertTrue(found().isRunning())
    self.assertTrue(self._isHeld(address))
    found().quit()
    self.assertTrue(found().wait())

  def test_dropped_when_qt_tells_it_has_finished(self) -> None:
    """Point 2: once the thread has finished and the loop of events has
    handed 'finished' on, the QThread goes as any other object."""
    from cutienator.QtCore import QThread
    thread = QThread()
    thread.start()
    address = thread.uglySide.getAddress()
    found = weakref.ref(thread)
    del thread
    found().quit()
    self.assertTrue(found().wait())
    #  Qt has not handed 'finished' on yet: still held.
    self.assertTrue(self._isHeld(address))
    self.app.processEvents()
    gc.collect()
    self.assertFalse(self._isHeld(address))
    self.assertIsNone(found())

  def test_dropped_at_the_next_start_without_a_loop(self) -> None:
    """Point 2 in a program that runs no loop of events: the next
    'start' of any QThread drops the one whose thread has finished."""
    from cutienator.QtCore import QThread
    first = QThread()
    first.start()
    address = first.uglySide.getAddress()
    found = weakref.ref(first)
    first.quit()
    self.assertTrue(first.wait())
    del first
    gc.collect()
    self.assertIsNotNone(found())
    second = QThread()
    second.start()
    gc.collect()
    self.assertFalse(self._isHeld(address))
    self.assertIsNone(found())
    second.quit()
    self.assertTrue(second.wait())

  def test_started_again_stays_held(self) -> None:
    """A QThread started again before Qt handed the 'finished' of its
    first run on is not dropped by that: its thread runs."""
    from cutienator.QtCore import QThread
    thread = QThread()
    thread.start()
    address = thread.uglySide.getAddress()
    thread.quit()
    self.assertTrue(thread.wait())
    thread.start()
    self.assertTrue(thread.isRunning())
    #  The 'finished' of the first run arrives now.
    self.app.processEvents()
    self.assertTrue(thread.isRunning())
    self.assertTrue(self._isHeld(address))
    thread.quit()
    self.assertTrue(thread.wait())
    self.app.processEvents()
    self.assertFalse(self._isHeld(address))

  def test_never_started_is_not_held(self) -> None:
    """A QThread never started goes when the program drops it."""
    from cutienator.QtCore import QThread
    thread = QThread()
    address = thread.uglySide.getAddress()
    found = weakref.ref(thread)
    self.assertFalse(self._isHeld(address))
    del thread
    gc.collect()
    self.assertIsNone(found())

  def test_the_thread_of_qt_is_not_held(self) -> None:
    """The QThread of a thread Python did not start, as the one this
    test runs in, is not held."""
    from cutienator.QtCore import QThread
    current = QThread.currentThread()
    self.assertFalse(self._isHeld(current.uglySide.getAddress()))

  def test_delete_later_on_finished(self) -> None:
    """Qt's own way, 'finished' connected to 'deleteLater', works as in
    C++: Qt removes the C++ QThread once its thread has finished."""
    from cutienator.QtCore import QThread
    thread = QThread()
    thread.finished.connect(thread.deleteLater)
    thread.start()
    address = thread.uglySide.getAddress()
    thread.quit()
    self.assertTrue(thread.wait())
    self.app.processEvents()
    self.app.processEvents()
    self.assertFalse(self._isHeld(address))
    self.assertTrue(thread.uglySide.isGone())

  def test_exec_and_run_are_refused_outside_the_thread(self) -> None:
    """'exec' and Qt's own 'run' of a QThread called from another
    thread are refused in Python: Qt would end the program when two
    such QThreads are removed, in C++ as well."""
    from cutienator.QtCore import QThread
    for name in ('exec', 'run'):
      for _ in range(2):
        thread = QThread()
        with self.assertRaises(RuntimeError) as caught:
          getattr(thread, name)()
        self.assertIn("'%s' of a QThread" % name, str(caught.exception))

  def test_exec_and_run_work_in_the_thread(self) -> None:
    """In the thread of its QThread, from a 'run' written anew, 'exec'
    runs the loop of events and gives the code 'exit' was given, and
    'super().run()' runs Qt's own 'run'."""
    from cutienator.QtCore import QThread
    codes = []  # type: List[Any]

    class Looping(QThread):
      """Runs its loop of events itself."""

      def run(self) -> None:
        """'exit' before 'exec' has 'exec' come back at once."""
        self.exit(7)
        codes.append(self.exec())

    class Handing(QThread):
      """Hands on to Qt's own 'run'."""

      def run(self) -> None:
        """Qt's own 'run' calls 'exec', which comes back at once."""
        self.exit(0)
        super().run()
        codes.append('handed on')

    for cls in (Looping, Handing):
      thread = cls()
      thread.start()
      self.assertTrue(thread.wait())
    self.assertEqual(codes, [7, 'handed on'])

  def test_started_and_dropped_ends_well(self) -> None:
    """Point 3: a program that started a QThread, dropped it and never
    asked it to quit ends with exit code 0. Before, Qt ended it with
    134."""
    done = _runChild(DROPPED_CHILD)
    self.assertEqual(done.returncode, 0, done.stdout[-4000:])
    lines = done.stdout.splitlines()
    self.assertIn('running True', lines, done.stdout[-4000:])
    self.assertIn('end of script', lines, done.stdout[-4000:])

  def test_ends_well_with_no_application(self) -> None:
    """Point 3 holds where a program made no application."""
    done = _runChild(NO_APPLICATION_CHILD)
    self.assertEqual(done.returncode, 0, done.stdout[-4000:])
    self.assertIn('end of script', done.stdout.splitlines())

  def test_the_program_waits_for_a_function(self) -> None:
    """Point 3: the program waits for the function of a thread nothing
    refers to, which ends after the last line of the program."""
    done = _runChild(CREATE_CHILD)
    self.assertEqual(done.returncode, 0, done.stdout[-4000:])
    lines = done.stdout.splitlines()
    self.assertEqual(
        lines[-2:], ['end of script', 'work done'], done.stdout[-4000:])

  def test_the_program_waits_for_a_run_written_anew(self) -> None:
    """Point 3 for a class of a program that writes 'run' anew."""
    done = _runChild(SUBCLASS_CHILD)
    self.assertEqual(done.returncode, 0, done.stdout[-4000:])
    lines = done.stdout.splitlines()
    self.assertEqual(
        lines[-2:], ['end of script', 'run done'], done.stdout[-4000:])

  def test_the_program_waits_for_a_thread_of_a_thread(self) -> None:
    """Point 3 for a thread started by a thread."""
    done = _runChild(NESTED_CHILD)
    self.assertEqual(done.returncode, 0, done.stdout[-4000:])
    lines = done.stdout.splitlines()
    self.assertIn('outer done', lines, done.stdout[-4000:])
    self.assertEqual(lines[-1], 'inner done', done.stdout[-4000:])

  def test_what_a_thread_raises_stops_no_wait(self) -> None:
    """What the function of one thread raises as Python ends is told
    once, and the other threads are waited for all the same."""
    done = _runChild(RAISING_CHILD)
    self.assertEqual(done.returncode, 0, done.stdout[-4000:])
    lines = done.stdout.splitlines()
    self.assertIn('other done', lines, done.stdout[-4000:])
    told = [line for line in lines
            if line == 'ValueError: raised in the thread']
    self.assertEqual(len(told), 1, done.stdout[-4000:])

  @skipIf(sys.platform == 'win32', 'Ctrl+C is sent as a signal of POSIX.')
  def test_a_run_that_never_returns_holds_the_program_open(self) -> None:
    """Point 3: a thread whose 'run' never returns holds the program
    open, as a thread of Python does, and Ctrl+C ends the wait: the
    program then ends with exit code 0, its QThread never removed under
    the thread."""
    child = subprocess.Popen(
        [sys.executable, '-B', '-c', FOREVER_CHILD], env=_childEnv(),
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        universal_newlines=True,
        preexec_fn=lambda: signal.signal(
            signal.SIGINT, signal.default_int_handler))
    lines = []  # type: List[str]
    try:
      lines.append(child.stdout.readline().strip())
      self.assertEqual(lines, ['end of script'])
      time.sleep(1)
      self.assertIsNone(child.poll())
      child.send_signal(signal.SIGINT)
      rest, _ = child.communicate(timeout=60)
    finally:
      if child.poll() is None:
        child.kill()
        child.communicate()
    self.assertEqual(child.returncode, 0, rest[-4000:])
    self.assertIn('KeyboardInterrupt', rest, rest[-4000:])
    self.assertIn('_finishRunning', rest, rest[-4000:])


if __name__ == '__main__':
  main()
