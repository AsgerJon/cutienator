"""
An eldritch class (his word of 2026-12-13, the ledger's P4): a class of
Qt's public API that a program may use and may not make, since Qt alone
makes its objects and hands them out. Calling one raises 'EldritchError',
whatever the call says; an object Qt hands out is made without calling
the class, and is never refused. An eldritch signal, one Qt alone can emit
in C++, is used as any signal: connected to and emitted.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import unittest
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.meta import IllegalInstantiation

from cutienator.cute import CuteMixin, EldritchError, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


class QtUnholy(CuteMixin, metaclass=MetaCute):
  """An eldritch class of the test's own, of no class of Qt."""

  __eldritch_class__ = True

  #  What each '__init__' was handed, for the tests to read.
  __handed__ = []  # type: List[Any]

  def __init__(self, *args, **kwargs) -> None:
    type(self).__handed__.append((args, kwargs))


class QtPlain(CuteMixin, metaclass=MetaCute):
  """A class of the test's own that is not eldritch."""

  __handed__ = []  # type: List[Any]

  def __init__(self, *args, **kwargs) -> None:
    type(self).__handed__.append((args, kwargs))


class TestCuteEldritch(unittest.TestCase):
  """The refusal, its override, and the classes of Qt that have it."""

  def setUp(self) -> None:
    """Forgets what the classes of the test were handed."""
    del QtUnholy.__handed__[:]
    del QtPlain.__handed__[:]

  def test_an_eldritch_class_is_not_made(self) -> None:
    """Calling an eldritch class raises 'EldritchError', which is an
    'IllegalInstantiation' of worktoy and a 'TypeError', and says the
    class and the way around; '__init__' does not run."""
    self.assertTrue(QtUnholy.isEldritch())
    with self.assertRaises(EldritchError) as caught:
      QtUnholy()
    self.assertIsInstance(caught.exception, IllegalInstantiation)
    self.assertIsInstance(caught.exception, TypeError)
    self.assertIs(caught.exception.cls, QtUnholy)
    said = str(caught.exception)
    for word in ("'QtUnholy'", 'eldritch'):
      with self.subTest(word=word):
        self.assertIn(word, said)
    self.assertNotIn('_root', said)
    with self.assertRaises(EldritchError):
      QtUnholy(1, name='x')
    self.assertEqual(QtUnholy.__handed__, [])

  def test_no_keyword_overrides_the_refusal(self) -> None:
    """'_root=True' does not make one (his word of 2026-12-13: no
    override), nor does any other keyword; '__init__' does not run."""
    for keywords in (dict(_root=True), dict(_root=False), dict(force=1)):
      with self.subTest(keywords=keywords):
        with self.assertRaises(EldritchError):
          QtUnholy(**keywords)
    self.assertEqual(QtUnholy.__handed__, [])

  def test_an_object_handed_out_is_not_refused(self) -> None:
    """The cute object of one Qt hands out is made by '__new__', which
    calls no class: no refusal, and '__init__' does not run."""
    made = QtUnholy.__new__(QtUnholy)
    self.assertIsInstance(made, QtUnholy)
    self.assertEqual(QtUnholy.__handed__, [])

  def test_a_class_built_on_an_eldritch_class_is_one(self) -> None:
    """A class built on an eldritch class is eldritch too, unless its
    own body says otherwise."""

    class QtChild(QtUnholy):
      pass

    class QtFreed(QtUnholy):
      __eldritch_class__ = False

    self.assertTrue(QtChild.isEldritch())
    with self.assertRaises(EldritchError):
      QtChild()
    self.assertFalse(QtFreed.isEldritch())
    self.assertIsInstance(QtFreed(), QtFreed)

  def test_any_other_class_is_made_as_ever(self) -> None:
    """A class that is not eldritch is made as before, and '_root' is a
    keyword as any other there."""
    self.assertFalse(QtPlain.isEldritch())
    QtPlain(1, _root=True)
    self.assertEqual(QtPlain.__handed__, [((1,), dict(_root=True))])

  def test_eldritch_must_be_a_bool(self) -> None:
    """Anything but a bool at '__eldritch_class__' is refused."""

    class QtWrong(CuteMixin, metaclass=MetaCute):
      __eldritch_class__ = 'yes'

    with self.assertRaises(TypeException):
      QtWrong.isEldritch()

  def test_the_eldritch_classes_of_qt(self) -> None:
    """'QPaintEngineState' and 'QTextItem' are eldritch: QPainter alone
    makes them. 'QPoint' is not."""
    from cutienator.QtCore import QPoint
    from cutienator.QtGui import QPaintEngineState, QTextItem
    for cls in (QPaintEngineState, QTextItem):
      with self.subTest(cls=cls.__name__):
        self.assertTrue(cls.isEldritch())
        with self.assertRaises(EldritchError):
          cls()
    self.assertFalse(QPoint.isEldritch())
    self.assertEqual(QPoint(1, 2).x(), 1)

  def test_an_eldritch_signal_is_used_as_any_signal(self) -> None:
    """A signal Qt alone can emit in C++, as 'QObject.objectNameChanged'
    and 'QTimer.timeout', is an eldritch signal (his word of
    2026-12-13): a program uses it, which is connecting to it and
    emitting it. Qt's own emission and the program's both reach the
    function connected."""
    from cutienator.QtCore import QCoreApplication, QObject, QProcess
    from cutienator.QtCore import QTimer
    kept = QCoreApplication.instance() or QCoreApplication([])
    self.assertIsNotNone(kept)
    watched = QObject()
    seen = []  # type: List[Any]
    watched.objectNameChanged.connect(seen.append)
    watched.setObjectName('hej')
    watched.objectNameChanged.emit('x')
    self.assertEqual(seen, ['hej', 'x'])
    timer = QTimer()
    ticks = []  # type: List[Any]
    timer.timeout.connect(lambda: ticks.append(1))
    timer.timeout.emit()
    self.assertEqual(ticks, [1])
    process = QProcess()
    states = []  # type: List[Any]
    process.stateChanged.connect(states.append)
    process.stateChanged.emit(QProcess.ProcessState.Running)
    self.assertEqual(states, [QProcess.ProcessState.Running])
    with self.assertRaises(TypeError):
      watched.objectNameChanged.emit(1, 2)


if __name__ == '__main__':
  unittest.main()
