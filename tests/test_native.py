"""
TestNative tests 'cutienator.native': calls run in the thread of Qt's
loop, awaiting beside it, plain values, and the system's own windows.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import asyncio
import sys
import threading
import time
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


def _makeApp() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _pumpUntil(done: Any, seconds: float = 5.0) -> None:
  """Runs Qt's loop until 'done()' or the seconds are gone."""
  from cutienator.QtCore import QCoreApplication
  began = time.time()
  while not done() and time.time() - began < seconds:
    QCoreApplication.processEvents()
    time.sleep(0.005)


class TestNative(BaseTest):
  """MainThread, NativeTasks, NativeValue and NativeWindow."""

  def test_main_thread(self) -> None:
    """A call from another thread runs in the thread of Qt's loop."""
    from cutienator.native import MainThread
    _makeApp()
    ran = []  # type: List[Any]

    def fromElsewhere() -> None:
      MainThread.call(lambda word: ran.append(
          (word, threading.current_thread() is threading.main_thread())),
                      'hello')

    worker = threading.Thread(target=fromElsewhere)
    worker.start()
    worker.join()
    self.assertEqual(ran, [])
    _pumpUntil(lambda: ran)
    self.assertEqual(ran, [('hello', True)])

  def test_move_to_thread(self) -> None:
    """The cute QObject.moveToThread, finished by hand: to another
    thread and back."""
    from cutienator.QtCore import QObject, QThread
    app = _makeApp()
    other = QThread()
    other.start()
    try:
      moved = QObject()
      self.assertTrue(moved.moveToThread(other))
      self.assertIs(moved.thread(), other)
      plain = QObject()
      self.assertTrue(plain.moveToThread(app.thread()))
      self.assertIs(plain.thread(), app.thread())
    finally:
      other.quit()
      other.wait()

  def test_tasks(self) -> None:
    """Awaiting beside Qt's loop: a result, an error, a timeout."""
    from cutienator.native import NativeTasks
    _makeApp()

    async def answer(value: int) -> int:
      await asyncio.sleep(0.01)
      return value * 2

    async def broken() -> None:
      raise ValueError('broken on purpose')

    self.assertEqual(NativeTasks.wait(answer(21)), 42)
    got, failed = [], []  # type: List[Any], List[Any]
    NativeTasks.later(answer(4), got.append)
    NativeTasks.later(broken(), got.append, failed.append)
    _pumpUntil(lambda: got and failed)
    self.assertEqual(got, [8])
    self.assertIsInstance(failed[0], ValueError)
    with self.assertRaises(TimeoutError):
      NativeTasks.wait(asyncio.sleep(1), timeout=0.05)

  def test_values(self) -> None:
    """Values of cutienator as the plain ones of Python."""
    from cutienator.cute import quint32
    from cutienator.native import NativeValue
    from cutienator.QtCore import (QByteArray, QList, QMap, QStringList,
                                   QUrl, QVariant)
    plain = NativeValue.toNative
    self.assertEqual(plain(QStringList(['a', 'b'])), ['a', 'b'])
    self.assertEqual(plain(QByteArray(b'xy')), b'xy')
    self.assertEqual(plain(QUrl('https://example.com')),
                     'https://example.com')
    self.assertEqual(plain(QVariant('text')), 'text')
    self.assertEqual(plain(quint32(5)), 5)
    self.assertIs(type(plain(quint32(5))), int)
    self.assertEqual(plain(QList[int]([1, 2])), [1, 2])
    self.assertEqual(plain(QMap[str, QVariant]({'k': QVariant(True)})),
                     {'k': True})
    self.assertEqual(plain({'a': (QByteArray(b'1'), None)}),
                     {'a': [b'1', None]})
    with self.assertRaises(TypeException):
      plain(object())

  def test_window_refused(self) -> None:
    """Only a QWidget or QWindow has a window of the system."""
    from cutienator.native import NativeWindow
    with self.assertRaises(TypeException):
      NativeWindow.handleOf('not a widget')

  def test_library_missing(self) -> None:
    """A library not installed fails only where it is used, naming the
    package to install."""
    from cutienator.native import NativeLibrary
    from cutienator.QtDBus._notifications_translator import (
        NotificationsTranslator)
    with self.assertRaises(NotImplementedError) as caught:
      NativeLibrary.load('cutienator_no_such_module', 'no-such-package',
                         'a test')
    self.assertIn('no-such-package', str(caught.exception))
    self.assertIs(NativeLibrary.load('json', 'json', 'a test').__name__,
                  'json')
    if sys.platform != 'win32':
      translator = NotificationsTranslator()
      with self.assertRaises(NotImplementedError) as caught:
        translator._showWindows(1, 'app', 'title', 'body', 0)
      self.assertIn('winrt-Windows.UI.Notifications',
                    str(caught.exception))

  def test_libraries_of_the_system(self) -> None:
    """On macOS PyObjC, on Windows PyWinRT, is there to be used."""
    if sys.platform == 'darwin':
      import objc
      text = objc.lookUpClass('NSString').stringWithString_('cutienator')
      self.assertEqual(str(text), 'cutienator')
      self.assertTrue(objc.__version__)
    elif sys.platform == 'win32':
      import winrt.runtime
      self.assertTrue(winrt.runtime)
    else:
      self.skipTest('Linux has D-Bus in cutienator itself')
