"""
TestLedgerEldritchQuickCloseEvent tests what was written by hand on
2026-12-15 so that a window of Qt Quick can ask before it closes: the
eldritch class QQuickCloseEvent of QtQuick, and the signal 'closing' of
QQuickWindow, which hands one over. The windows are those of Qt's
'offscreen' platform, shown and closed for real.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import inspect
import json
import os
import re
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.cute import EldritchError, Signal, Slot
from cutienator.QtCore import QObject
from cutienator.QtQuick import QQuickCloseEvent, QQuickView, QQuickWindow

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

#  The rituals of this unit, by the stem of the ritual file they are in.
_RITUALS = {
    'q_quick_close_event': (
        'ritual_cute_quick_close_event_is_accepted',
        'ritual_cute_quick_close_event_set_accepted'),
    'q_quick_window': ('ritual_cute_quick_window_closing',),
}


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  from cutienator.QtGui import QGuiApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class _Asker(QObject):
  """An object of a program whose methods are connected to 'closing'."""

  @Slot(QQuickCloseEvent)
  def keep(self, close: QQuickCloseEvent) -> None:
    """Keeps the window open."""
    close.setAccepted(False)

  @Slot(QObject)
  def let(self, close: QObject) -> None:
    """Lets the window close, whatever was said before."""
    close.setAccepted(True)


class _Asking(QQuickWindow):
  """A window that asks in its own class; connected below."""

  asked = 0

  def onClosing(self, close: QQuickCloseEvent) -> None:
    """Keeps the window open the first time."""
    self.asked += 1
    close.setAccepted(self.asked > 1)


#  For every object of the class, and of no other.
_Asking.closing.connect(_Asking.onClosing)


class _Handling(QQuickWindow):
  """A window whose class takes 'closeEvent' over."""

  seen = ()

  def closeEvent(self, event: Any) -> None:
    """Notes what the QCloseEvent says before and after Qt's own."""
    before = event.isAccepted()
    super().closeEvent(event)
    self.seen = (*self.seen, (before, event.isAccepted()))


class TestLedgerEldritchQuickCloseEvent(BaseTest):
  """A window of Qt Quick asks before it closes."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and Qt Quick told to draw with no graphics card,
    before its first window."""
    cls.app = _app()
    QQuickWindow.setSceneGraphBackend('software')

  def _show(self, cls: type = QQuickWindow) -> Any:
    """Gives a shown window of a class."""
    window = cls()
    window.show()
    self.app.processEvents()
    self.assertTrue(window.isVisible())
    return window

  @staticmethod
  def _loadWindow(text: bytes) -> Any:
    """Gives the engine and the window a text of QML makes."""
    from cutienator.QtQml import QQmlApplicationEngine
    engine = QQmlApplicationEngine()
    engine.loadData(text)
    return engine, engine.rootObjects()[0]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The class  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_class_is_eldritch(self) -> None:
    """Qt hands one out, and a program cannot make one."""
    self.assertTrue(QQuickCloseEvent.isEldritch())
    self.assertTrue(issubclass(QQuickCloseEvent, QObject))
    with self.assertRaises(EldritchError):
      QQuickCloseEvent()

  def test_the_rituals_are_named_once_in_each_file(self) -> None:
    """Each ritual of the unit is in its ritual file and its sigil file,
    and a class file calls it."""
    import cutienator
    root = os.path.dirname(cutienator.__file__)
    folder = os.path.join(root, 'occult', 'rituals', 'QtQuickRituals')
    for stem, names in _RITUALS.items():
      with open(os.path.join(folder, '%s.cpp' % stem)) as file:
        rituals = file.read()
      with open(os.path.join(folder, '%s.json' % stem)) as file:
        sigils = json.load(file)['sigils']
      with open(os.path.join(root, 'QtQuick', '_%s.py' % stem)) as file:
        classFile = file.read()
      for name in names:
        with self.subTest(name=name):
          self.assertEqual(
              len(re.findall(r'\b%s\(' % name, rituals)), 1)
          self.assertIn(name, sigils)
          self.assertEqual(classFile.count("'%s'" % name), 1)

  def test_the_docstring_says_what_is_left_out(self) -> None:
    """The class says why it has no constructor."""
    words = inspect.cleandoc(QQuickCloseEvent.__doc__)
    self.assertIn('What is left out, and why', words)
    self.assertIn('The constructor', words)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The signal # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_closing_is_a_signal_of_every_window(self) -> None:
    """QQuickWindow and the classes built on it have it."""
    for cls in (QQuickWindow, QQuickView, _Asking, _Handling):
      with self.subTest(cls=cls.__name__):
        self.assertIsInstance(cls.closing, Signal)

  def test_a_function_keeps_the_window_open(self) -> None:
    """'setAccepted(False)' and the window stays."""
    for cls in (QQuickWindow, QQuickView):
      with self.subTest(cls=cls.__name__):
        window = self._show(cls)
        window.closing.connect(lambda close: close.setAccepted(False))
        self.assertFalse(window.close())
        self.assertTrue(window.isVisible())

  def test_a_function_that_says_nothing_lets_it_close(self) -> None:
    """The window closes, and the function saw what Qt hands over."""
    window = self._show()
    seen = []
    window.closing.connect(
        lambda close: seen.append((type(close), close.isAccepted())))
    self.assertTrue(window.close())
    self.assertFalse(window.isVisible())
    self.assertEqual(seen, [(QQuickCloseEvent, True)])

  def test_the_last_word_counts(self) -> None:
    """Of several functions the last one called decides, and one
    disconnected is asked no more."""
    window, asker = self._show(), _Asker()
    window.closing.connect(asker.keep)
    self.assertFalse(window.close())
    window.closing.connect(asker.let)
    self.assertTrue(window.close())
    window.show()
    self.assertTrue(window.closing.disconnect(asker.let))
    self.assertFalse(window.close())
    self.assertTrue(window.closing.disconnect(asker.keep))
    self.assertTrue(window.close())

  def test_a_function_taking_nothing_is_told_too(self) -> None:
    """A function need not take what the signal hands over."""
    window, told = self._show(), []
    window.closing.connect(lambda: told.append('closing'))
    self.assertTrue(window.close())
    self.assertEqual(told, ['closing'])

  def test_a_class_connects_its_own_method(self) -> None:
    """'_Asking.closing.connect(_Asking.onClosing)', said once, is for
    every window of that class and for no other."""
    other = self._show()
    self.assertTrue(other.close())
    window = self._show(_Asking)
    self.assertFalse(window.close())
    self.assertTrue(window.isVisible())
    self.assertTrue(window.close())
    self.assertEqual(window.asked, 2)

  def test_close_event_hears_the_answer(self) -> None:
    """A class that takes 'closeEvent' over and calls Qt's own finds in
    the QCloseEvent what the signal's function said."""
    window = self._show(_Handling)
    self.assertTrue(window.close())
    window.show()
    window.closing.connect(lambda close: close.setAccepted(False))
    self.assertFalse(window.close())
    self.assertEqual(window.seen, ((True, True), (True, False)))

  def test_a_window_of_qml_asks_python(self) -> None:
    """A Window written in QML, found by its engine."""
    engine, window = self._loadWindow(b"""import QtQuick
        Window { visible: true }""")
    window.closing.connect(lambda close: close.setAccepted(False))
    self.assertFalse(window.close())
    self.assertTrue(window.isVisible())
    self.assertIsNotNone(engine)

  def test_python_hears_what_qml_said(self) -> None:
    """The 'onClosing' of QML says no first: Python sees that, and may
    say otherwise."""
    engine, window = self._loadWindow(b"""import QtQuick
        Window { visible: true
          onClosing: (close) => { close.accepted = false; } }""")
    seen = []  # type: List[bool]
    window.closing.connect(lambda close: seen.append(close.isAccepted()))
    self.assertFalse(window.close())
    self.assertEqual(seen, [False])
    window.closing.connect(lambda close: close.setAccepted(True))
    self.assertTrue(window.close())
    self.assertIsNotNone(engine)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  What is handed over  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_it_is_gone_once_the_signal_returns(self) -> None:
    """One kept longer raises RuntimeError, whatever is asked of it."""
    window, kept = self._show(), []
    window.closing.connect(kept.append)
    self.assertTrue(window.close())
    close, = kept
    for what in (close.isAccepted, close.metaObject,
                 lambda: close.setAccepted(False),
                 lambda: window.closing.emit(close)):
      with self.assertRaises(RuntimeError):
        what()

  def test_it_is_a_whole_qobject(self) -> None:
    """Its meta object is that of the class itself, and 'accepted' is a
    property of it."""
    window, seen = self._show(), []

    def look(close: QQuickCloseEvent) -> None:
      """Reads and writes it by the functions of QObject."""
      seen.append(close.metaObject().className())
      seen.append(close.property('accepted'))
      close.setProperty('accepted', False)
      seen.append(close.isAccepted())

    window.closing.connect(look)
    self.assertFalse(window.close())
    self.assertEqual(seen[0], 'QQuickCloseEvent')
    self.assertEqual(bool(seen[1]), True)
    self.assertIs(seen[2], False)

  def test_wrong_arguments_are_refused(self) -> None:
    """Text and None are no answer, and the window goes by the last
    right one."""
    window, refused = self._show(), []

    def wrong(close: QQuickCloseEvent) -> None:
      """Says no, then nonsense."""
      close.setAccepted(False)
      for answer in ('yes', None):
        try:
          close.setAccepted(answer)
        except TypeError:
          refused.append(answer)

    window.closing.connect(wrong)
    self.assertFalse(window.close())
    self.assertEqual(refused, ['yes', None])

  def test_a_program_emits_what_it_was_given(self) -> None:
    """The signal is emitted with a QQuickCloseEvent and nothing else."""
    window, seen = self._show(), []

    def again(close: QQuickCloseEvent) -> None:
      """Emits the signal once more, the first time."""
      seen.append(close.isAccepted())
      if len(seen) == 1:
        close.setAccepted(False)
        window.closing.emit(close)

    window.closing.connect(again)
    self.assertFalse(window.close())
    self.assertEqual(seen, [True, False])
    for arguments in ((), (None,), (QObject(),)):
      with self.subTest(arguments=arguments):
        with self.assertRaises(TypeError):
          window.closing.emit(*arguments)

  def test_what_a_function_raises_comes_out_of_close(self) -> None:
    """An exception is raised where the program closed the window."""
    window = self._show()

    def wrong(close: QQuickCloseEvent) -> None:
      """Raises."""
      raise KeyError('mine')

    window.closing.connect(wrong)
    with self.assertRaises(KeyError):
      window.close()
