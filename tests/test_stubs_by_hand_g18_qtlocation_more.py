"""
TestStubsByHandG18QtLocationMore tests the stubs written by hand on
2026-12-06 in QAudioInput, QAudioOutput, QAudioSink and QAudioSource:
'setDisconnectFunction', whose 'std::function' is a function of Python
Qt keeps, and 'startABIImpl', whose variant of functors moved in is made
of a function of Python. They run against the real target files. Where
a check stands on a ritual the target files here do not have yet (one
written by hand on 2026-12-06), it is skipped, saying so: the four
horsemen build them.

The two stubs of QGeoRoute in the group, 'd' and 'const_d', give Qt's
pointer to the inner data of the class, and stay stubs: the test says
so.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class _Noted:
  """A function of Python taking nothing, which notes each call under
  its name. A class of its own, so that a weak reference finds when
  Python has let go of it."""

  def __init__(self, name: str, calls: List[str]) -> None:
    """Notes the name and the list of calls."""
    self.name = name
    self.calls = calls

  def __call__(self) -> None:
    """Notes the call."""
    self.calls.append(self.name)


class TestStubsByHandG18QtLocationMore(BaseTest):
  """The functions of QtMultimedia written by hand for group g18."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  @staticmethod
  def _classes() -> tuple:
    """Gives QAudioInput and QAudioOutput."""
    from cutienator.QtMultimedia import QAudioInput, QAudioOutput
    return QAudioInput, QAudioOutput

  @staticmethod
  def _remove(box: Any) -> None:
    """Has Qt remove a QObject, by 'deleteLater', now."""
    from cutienator.QtCore import QCoreApplication, QEvent
    box.deleteLater()
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)
    QCoreApplication.processEvents()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  setDisconnectFunction   # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_disconnect_function_refused(self) -> None:
    """What cannot be called with nothing never reaches Qt."""
    for cls in self._classes():
      held = cls._getDisconnectHold()[2]
      before = len(held)
      box = cls()
      for function in (5, 'text', b'bytes', 0.5):
        with self.assertRaises(TypeError):
          box.setDisconnectFunction(function)
      for function in (lambda one: None, lambda one, two=2: None,
                       lambda *, name: None):
        with self.assertRaises(TypeError) as caught:
          box.setDisconnectFunction(function)
        self.assertIn("'%s::setDisconnectFunction'" % cls.__name__,
                      str(caught.exception))
      with self.assertRaises(TypeError):
        box.setDisconnectFunction()
      with self.assertRaises(TypeError):
        box.setDisconnectFunction(lambda: None, lambda: None)
      self.assertEqual(len(held), before)

  def test_disconnect_function_called_once(self) -> None:
    """Qt calls the function it holds once, as it is handed the next one
    or None, and Python lets go of it then; a function Python cannot
    read the parameters of is taken; a function with defaults is
    taken."""
    for cls in self._classes():
      held = cls._getDisconnectHold()[2]
      before = len(held)
      box = cls()
      calls = []
      first = _Noted('first', calls)
      self._orSkip(lambda: box.setDisconnectFunction(first))
      self.assertEqual(calls, [])
      self.assertEqual(len(held), before + 1)
      gone = weakref.ref(first)
      del first
      gc.collect()
      self.assertIsNotNone(gone())
      box.setDisconnectFunction(_Noted('second', calls))
      self.assertEqual(calls, ['first'])
      gc.collect()
      self.assertIsNone(gone())
      self.assertEqual(len(held), before + 1)
      box.setDisconnectFunction(None)
      self.assertEqual(calls, ['first', 'second'])
      self.assertEqual(len(held), before)
      box.setDisconnectFunction(None)
      self.assertEqual(calls, ['first', 'second'])
      box.setDisconnectFunction(list)
      box.setDisconnectFunction(lambda more=None: calls.append(more))
      self.assertEqual(calls, ['first', 'second'])
      box.setDisconnectFunction(None)
      self.assertEqual(calls, ['first', 'second', None])
      self.assertEqual(len(held), before)

  def test_disconnect_function_at_the_end(self) -> None:
    """Qt calls the function it holds as it removes the object, and
    Python lets go of it; afterwards the object refuses the call."""
    for cls in self._classes():
      held = cls._getDisconnectHold()[2]
      before = len(held)
      box = cls()
      calls = []
      self._orSkip(
          lambda: box.setDisconnectFunction(_Noted('last', calls)))
      self.assertEqual(len(held), before + 1)
      self._remove(box)
      self.assertTrue(box.uglySide.isGone())
      self.assertEqual(calls, ['last'])
      self.assertEqual(len(held), before)
      with self.assertRaises(RuntimeError):
        box.setDisconnectFunction(_Noted('never', calls))
      self.assertEqual(calls, ['last'])
      self.assertEqual(len(held), before)

  def test_disconnect_function_raising(self) -> None:
    """What the function raises is raised where Python comes back from
    Qt: from the call that has Qt call it, and from the removal."""
    for cls in self._classes():
      held = cls._getDisconnectHold()[2]
      before = len(held)
      box = cls()

      def fail() -> None:
        """Raises."""
        raise LookupError('disconnected')

      self._orSkip(lambda: box.setDisconnectFunction(fail))
      with self.assertRaises(LookupError) as caught:
        box.setDisconnectFunction(None)
      self.assertEqual(str(caught.exception), 'disconnected')
      self.assertEqual(len(held), before)
      box.setDisconnectFunction(fail)
      from cutienator.QtCore import QCoreApplication, QEvent
      box.deleteLater()
      with self.assertRaises(LookupError):
        QCoreApplication.sendPostedEvents(
            None, QEvent.Type.DeferredDelete.value)
      self.assertTrue(box.uglySide.isGone())
      self.assertEqual(len(held), before)

  def test_disconnect_function_while_one_is_kept(self) -> None:
    """While an exception is still to be raised, Qt's call of a function
    is let pass: removing a parent of two, the function of the first
    raises, the function of the second is not called, Python lets go of
    both as Qt does, and the first exception is raised."""
    from cutienator.QtCore import QCoreApplication, QEvent, QObject
    for cls in self._classes():
      held = cls._getDisconnectHold()[2]
      before = len(held)
      parent = QObject()
      first, second = cls(parent), cls(parent)
      calls = []

      def fail() -> None:
        """Notes the call and raises."""
        calls.append('first')
        raise LookupError('first')

      self._orSkip(lambda: first.setDisconnectFunction(fail))
      second.setDisconnectFunction(_Noted('second', calls))
      self.assertEqual(len(held), before + 2)
      parent.deleteLater()
      with self.assertRaises(LookupError) as caught:
        QCoreApplication.sendPostedEvents(
            None, QEvent.Type.DeferredDelete.value)
      self.assertEqual(str(caught.exception), 'first')
      self.assertTrue(first.uglySide.isGone())
      self.assertTrue(second.uglySide.isGone())
      self.assertEqual(calls, ['first'])
      self.assertEqual(len(held), before)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  startABIImpl  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _soundFormat() -> Any:
    """Gives a format of two channels of whole numbers of 16 bits."""
    from cutienator.QtMultimedia import QAudioFormat
    made = QAudioFormat()
    made.setSampleRate(48000)
    made.setChannelCount(2)
    made.setSampleFormat(QAudioFormat.SampleFormat.Int16)
    return made

  def test_start_abi_refused(self) -> None:
    """What cannot be called with the samples and nothing more never
    reaches Qt."""
    from cutienator.QtMultimedia import QAudioSink, QAudioSource
    for cls in (QAudioSink, QAudioSource):
      held = cls._getStartHold()[2]
      before = len(held)
      box = cls(self._soundFormat())
      for callback in (5, None, 'text', b'bytes'):
        with self.assertRaises(TypeError):
          box.startABIImpl(callback)
      for callback in (lambda: None, lambda one, two: None,
                       lambda samples, *, name: None):
        with self.assertRaises(TypeError) as caught:
          box.startABIImpl(callback)
        self.assertIn(
            "'%s::startABIImpl'" % cls.__name__, str(caught.exception))
      with self.assertRaises(TypeError):
        box.startABIImpl()
      with self.assertRaises(TypeError):
        box.startABIImpl(lambda samples: None, lambda samples: None)
      self.assertEqual(len(held), before)

  def test_start_abi(self) -> None:
    """The function reaches Qt's 'startABIImpl'. Without a sound
    device, as on the machines the tests run on, the sink and the
    source are null: Qt starts nothing, and lets go of the function
    before it returns. With one Qt starts or refuses, and is stopped at
    once."""
    from cutienator.QtMultimedia import QAudioSink, QAudioSource
    for cls in (QAudioSink, QAudioSource):
      held = cls._getStartHold()[2]
      before = len(held)
      box = cls(self._soundFormat())
      calls = []

      def take(samples: memoryview) -> None:
        """Notes the samples and, of a sink, writes silence."""
        calls.append((samples.format, len(samples)))
        if not samples.readonly:
          samples[:] = bytes(samples.nbytes)

      self._orSkip(lambda: box.startABIImpl(take))
      if box.isNull():
        self.assertEqual(calls, [])
        self.assertEqual(len(held), before)
        box.startABIImpl(lambda samples, more=None: None)
        self.assertEqual(len(held), before)
        continue
      #  A sound device is here.
      box.stop()
      for letter, count in calls:
        self.assertEqual(letter, 'h')
        self.assertEqual(count % 2, 0)

  def test_start_abi_of_a_removed_object(self) -> None:
    """A sink or source Qt removed refuses the call, and Python holds
    nothing for it."""
    from cutienator.QtCore import QObject
    from cutienator.QtMultimedia import QAudioSink, QAudioSource
    for cls in (QAudioSink, QAudioSource):
      held = cls._getStartHold()[2]
      before = len(held)
      parent = QObject()
      box = cls(self._soundFormat(), parent)
      self._orSkip(lambda: box.startABIImpl(lambda samples: None))
      self._remove(parent)
      self.assertTrue(box.uglySide.isGone())
      with self.assertRaises(RuntimeError):
        box.startABIImpl(lambda samples: None)
      self.assertEqual(len(held), before)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QGeoRoute.d, QGeoRoute.const_d   # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_inner_data_stays_a_stub(self) -> None:
    """Qt's pointer to the inner data of QGeoRoute is the inside of the
    class, which Python does not hand out: both stay stubs."""
    from cutienator.QtLocation import QGeoRoute
    route = QGeoRoute()
    for name in ('d', 'const_d'):
      with self.assertRaises(NotImplementedError):
        getattr(route, name)()
