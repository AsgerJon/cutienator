"""
TestLedgerP117Circles tests what becomes of a window the program lets go
of, where its children hold it, built by hand on 2026-12-19 (the ledger's
P117). The cute object of a child with a parent was held by a table of
cutienator until Qt removed the child, and a lambda connected to a button
by a table of Signal: a child naming its window, or a button calling a
lambda that names it, kept the window, and all in it, for as long as the
program ran. Now the cute object of a child is held by that of its parent,
and the lambda by the cute object of the button, so that Python's
collector sees the circle and takes the window once nothing else holds
it. What still has to work beside that is tested too: a child nobody
names answers as the program wrote it, one Qt moves to another window
keeps answering after the first went, and a lambda on 'destroyed' runs.
What each test expects was first seen with Qt 6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
from typing import Any, Callable, List

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QEvent, QObject, QTimer
from cutienator.QtWidgets import (
  QApplication, QDialog, QPushButton, QScrollArea, QTabWidget, QVBoxLayout,
  QWidget)


class Panel(QWidget):
  """A child that names its window."""

  def __init__(self, parent: QWidget, window: QWidget) -> None:
    """Makes it in 'parent', naming 'window'."""
    super().__init__(parent)
    self.owner = window


class Keeper(QObject):
  """A child that is no widget, naming its window."""

  def __init__(self, window: QObject) -> None:
    """Makes it in the window, naming it."""
    super().__init__(window)
    self.owner = window


class Counting(QPushButton):
  """A button counting the events of type User Qt hands it."""

  def event(self, event: QEvent) -> bool:
    """Counts the event, and has Qt handle it."""
    if event.type() == QEvent.Type.User:
      self.seen = getattr(self, 'seen', 0) + 1
    return super().event(event)


class TestLedgerP117Circles(BaseTest):
  """Windows held by their own children, and what children answer."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application."""
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _settle() -> None:
    """Has Python collect, and Qt remove what waits for it."""
    for _ in range(4):
      gc.collect()
      QCoreApplication.sendPostedEvents(
          None, QEvent.Type.DeferredDelete)
      QCoreApplication.processEvents()

  def _goes(self, use: Callable[[QWidget], Any]) -> bool:
    """Makes a window, has 'use' do something with it, lets go of it,
    and says whether Qt removed it."""
    removed = []  # type: List[int]
    window = QWidget()
    window.destroyed.connect(lambda *_: removed.append(1))
    use(window)
    del window
    self._settle()
    return True if removed else False

  def _answers(self, found: Any) -> Any:
    """What a button found again says: its class, the events of type
    User it counted, and what the program set on it."""
    QCoreApplication.sendEvent(found, QEvent(QEvent.Type.User))
    return (type(found), getattr(found, 'seen', 0),
            getattr(found, 'tag', None))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WINDOWS HELD BY THEIR CHILDREN # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_child_naming_its_window(self) -> None:
    """A child that names its window: the window goes."""
    self.assertIs(self._goes(lambda window: Panel(window, window)), True)

  def test_each_naming_the_other(self) -> None:
    """The window names the child and the child the window."""

    def use(window: QWidget) -> None:
      """Each names the other."""
      window.panel = Panel(window, window)

    self.assertIs(self._goes(use), True)

  def test_a_grandchild_naming_the_window(self) -> None:
    """A child of a child names the window."""

    def use(window: QWidget) -> None:
      """A frame with a panel in it."""
      Panel(QWidget(window), window)

    self.assertIs(self._goes(use), True)

  def test_a_child_that_is_no_widget(self) -> None:
    """A QObject child names the window."""
    self.assertIs(self._goes(lambda window: Keeper(window)), True)

  def test_a_lambda_of_a_button(self) -> None:
    """A button of the window calls a lambda that names the window."""

    def use(window: QWidget) -> None:
      """The button and its lambda."""
      button = QPushButton('x', window)
      button.clicked.connect(lambda *_: window.close())

    self.assertIs(self._goes(use), True)

  def test_a_lambda_of_a_timer(self) -> None:
    """A timer of the window calls a lambda that names the window."""

    def use(window: QWidget) -> None:
      """The timer and its lambda."""
      QTimer(window).timeout.connect(lambda: window.update())

    self.assertIs(self._goes(use), True)

  def test_a_lambda_given_before_the_button_had_a_parent(self) -> None:
    """The usual dialog: a button made alone calls a lambda naming the
    dialog, and goes into a layout the dialog is given after."""
    removed = []  # type: List[int]

    def make() -> None:
      """Makes the dialog, and lets go of it."""
      dialog = QDialog()
      dialog.destroyed.connect(lambda *_: removed.append(1))
      button = QPushButton('OK')
      button.clicked.connect(lambda *_: dialog.accept())
      layout = QVBoxLayout()
      layout.addWidget(button)
      dialog.setLayout(layout)

    make()
    self._settle()
    self.assertEqual(removed, [1])

  def test_a_child_of_a_widget_qt_made(self) -> None:
    """A child of the widget Qt makes inside a scroll area, and a page of
    a tab widget, which Qt puts in a widget of its own: the window
    goes."""

    def inArea(window: QWidget) -> None:
      """A panel in the area's viewport."""
      Panel(QScrollArea(window).viewport(), window)

    def inTabs(window: QWidget) -> None:
      """A page naming the window."""
      page = QWidget()
      page.owner = window
      QTabWidget(window).addTab(page, 'page')

    self.assertIs(self._goes(inArea), True)
    self.assertIs(self._goes(inTabs), True)

  def test_a_hundred_windows(self) -> None:
    """A hundred windows in circles, let go of at once."""
    removed = []  # type: List[int]
    windows = []  # type: List[QWidget]
    for _ in range(100):
      window = QWidget()
      window.destroyed.connect(lambda *_: removed.append(1))
      Panel(window, window)
      button = QPushButton('x', window)
      button.clicked.connect(lambda *_, held=window: held.close())
      windows.append(window)
    del windows, window, button
    self._settle()
    self.assertEqual(len(removed), 100)

  def test_a_window_whose_child_qt_calls(self) -> None:
    """A child written anew, shown, in a circle with its window: the
    window goes, and what Qt sends the child as it removes it is answered
    by Qt's own."""
    seen = []  # type: List[int]

    class Noting(QPushButton):
      """Notes each event."""

      def event(self, event: QEvent) -> bool:
        """Notes it."""
        seen.append(1)
        return super().event(event)

    def use(window: QWidget) -> None:
      """The child, and the window shown."""
      Noting('x', window).owner = window
      window.show()

    self.assertIs(self._goes(use), True)
    self.assertGreater(len(seen), 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT STILL ANSWERS # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_child_nobody_names(self) -> None:
    """A child the program names no more answers as the program wrote it,
    with what was set on it."""
    window = QWidget()
    button = Counting('x', window)
    button.tag = 'kept'
    del button
    self._settle()
    found = window.findChild(QPushButton)
    self.assertEqual(self._answers(found), (Counting, 1, 'kept'))

  def test_a_child_moved_to_another_window(self) -> None:
    """A child moved to another window, by 'setParent' and by a layout
    Qt gives it, answers after the window it left went."""

    def byParent(child: QWidget, other: QWidget) -> None:
      """Moves it by 'setParent'."""
      child.setParent(other)

    def byLayout(child: QWidget, other: QWidget) -> None:
      """Moves it by a layout set on the other window."""
      layout = QVBoxLayout()
      layout.addWidget(child)
      other.setLayout(layout)

    for move in (byParent, byLayout):
      first, other = QWidget(), QWidget()
      child = Counting('x', first)
      child.tag = 'kept'
      move(child, other)
      del child, first
      self._settle()
      found = other.findChild(QPushButton)
      self.assertEqual(self._answers(found), (Counting, 1, 'kept'))

  def test_a_child_moved_from_a_window_in_a_circle(self) -> None:
    """A layout moves a child to another window; the window it left is
    in a circle with another child: that window goes, and the child moved
    answers."""
    removed = []  # type: List[int]
    other, first = QWidget(), QWidget()
    first.destroyed.connect(lambda *_: removed.append(1))
    Panel(first, first)
    child = Counting('x', first)
    child.tag = 'kept'
    layout = QVBoxLayout()
    layout.addWidget(child)
    other.setLayout(layout)
    del child, first, layout
    self._settle()
    self.assertEqual(removed, [1])
    found = other.findChild(QPushButton)
    self.assertEqual(self._answers(found), (Counting, 1, 'kept'))

  def test_lambdas_on_destroyed_run(self) -> None:
    """A lambda on 'destroyed' of a window and of its child runs as the
    program lets go of the window."""
    told = []  # type: List[str]
    window = QWidget()
    button = QPushButton('x', window)
    window.destroyed.connect(lambda *_: told.append('window'))
    button.destroyed.connect(lambda *_: told.append('child'))
    del window, button
    self._settle()
    self.assertEqual(sorted(told), ['child', 'window'])

  def test_a_child_the_program_holds(self) -> None:
    """The program holds a child of a window in a circle: the window goes,
    and the child with it, as Qt removes it."""
    removed = []  # type: List[int]
    window = QWidget()
    window.destroyed.connect(lambda *_: removed.append(1))
    Panel(window, window)
    child = QPushButton('x', window)
    del window
    self._settle()
    self.assertEqual(removed, [1])
    with self.assertRaises(RuntimeError):
      child.text()

  def test_a_lambda_disconnected(self) -> None:
    """A lambda a button holds is disconnected by the lambda, and the
    window goes; a method of a list is disconnected as well."""
    seen = []  # type: List[Any]
    window = QWidget()
    button = QPushButton('x', window)

    def told(*_: Any) -> None:
      """Closes the window."""
      window.close()

    button.clicked.connect(told)
    button.clicked.connect(seen.append)
    self.assertIs(button.clicked.disconnect(told), True)
    self.assertIs(button.clicked.disconnect(seen.append), True)
    button.click()
    self.assertEqual(seen, [])
    removed = []  # type: List[int]
    window.destroyed.connect(lambda *_: removed.append(1))
    del window, button, told
    self._settle()
    self.assertEqual(removed, [1])
