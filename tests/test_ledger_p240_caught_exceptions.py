"""
Ledger P240: an exception a slot raises, and that the program catches where
Python was, ends no loop of Qt: neither the application's, nor one started
later. One that nobody catches comes out of the loop, as before.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import threading
import time
from typing import Any, Callable
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.cute import Signal  # NOQA
from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QEventLoop, QObject, QThread  # NOQA
from cutienator.QtCore import QPoint, Qt, QTimer, QUrl  # NOQA
from cutienator.QtWidgets import QApplication, QDialog, QMainWindow  # NOQA
from cutienator.QtWidgets import QMenu, QMessageBox, QWidget  # NOQA


class Mine(Exception):
  """Raised by the slots here."""


class Teller(QObject):
  """Has a signal."""

  told = Signal()


def fails() -> None:
  """Raises."""
  raise Mine('mine')


class TestCaughtExceptions(TestCase):
  """What goes on after an exception of a slot."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def setUp(self) -> None:
    """There is a window that stays, until 'quit' closes it."""
    self.window = QMainWindow()
    self.window.show()

  def tearDown(self) -> None:
    """Nothing is left on its way."""
    self.assertFalse(Rituals.hasKeptException())

  def _spin(self, msec: int) -> int:
    """Runs a loop of its own for a while, and says for how long it ran."""
    before, loop = time.perf_counter(), QEventLoop()
    QTimer.singleShot(msec, loop.quit)
    loop.exec()
    return round((time.perf_counter() - before) * 1000)

  def _inApp(self, function: Callable) -> list:
    """Calls a function under 'app.exec()', and gives what was noted. The
    application is ended a while after it is back, however long a real
    dialog takes to open; and after 30 seconds where it is not."""
    noted, quits = [], []
    connection = self.app.aboutToQuit.connect(lambda: quits.append(1))
    ends = QTimer()

    def starts() -> None:
      """Calls it, and has the clock run from then on."""
      try:
        function(noted)
      finally:
        ends.start(80)

    QTimer.singleShot(0, starts)
    ends.setSingleShot(True)
    ends.timeout.connect(lambda: (noted.append('went on'), self.app.quit()))
    ends.start(30000)
    try:
      noted.append(self.app.exec())
    finally:
      ends.stop()
      self.app.aboutToQuit.disconnect(connection)
    self.assertEqual(quits, [1])
    return noted

  def test_caught_around_an_emission(self) -> None:
    """The application goes on."""
    teller = Teller()
    teller.told.connect(fails)

    def emits(noted: list) -> None:
      """Catches it."""
      try:
        teller.told.emit()
      except Mine:
        noted.append('caught')

    self.assertEqual(self._inApp(emits), ['caught', 'went on', 0])

  def test_caught_around_process_events(self) -> None:
    """So it does here."""

    def processes(noted: list) -> None:
      """Catches what a timer raises."""
      QTimer.singleShot(0, fails)
      try:
        for _ in range(20):
          time.sleep(0.001)
          self.app.processEvents()
      except Mine:
        noted.append('caught')

    self.assertEqual(self._inApp(processes), ['caught', 'went on', 0])

  def test_caught_around_a_dialog(self) -> None:
    """The dialog's own loop ends, and the application's does not; nor does
    that of a dialog opened to tell of it."""

    def opens(noted: list) -> None:
      """Catches what is raised while a dialog is open."""
      dialog = QDialog()
      QTimer.singleShot(5, fails)
      try:
        dialog.exec()
      except Mine:
        tells = QDialog()
        QTimer.singleShot(20, tells.accept)
        noted.append(tells.exec() == QDialog.DialogCode.Accepted.value)

    self.assertEqual(self._inApp(opens), [True, 'went on', 0])

  def test_nobody_catches_it(self) -> None:
    """It comes out of 'app.exec()', through every loop between."""
    noted = []

    def opens() -> None:
      """Does not catch it."""
      dialog = QDialog()
      QTimer.singleShot(5, fails)
      try:
        dialog.exec()
      finally:
        noted.append('left')

    for function in (fails, opens):
      QTimer.singleShot(0, function)
      with self.assertRaises(Mine):
        self.app.exec()
    self.assertEqual(noted, ['left'])

  def test_a_loop_started_later(self) -> None:
    """It runs, with no 'app.exec()' between."""
    self._spin(1)
    QTimer.singleShot(0, fails)
    with self.assertRaises(Mine):
      self._spin(200)
    for _ in range(2):
      self.assertGreaterEqual(self._spin(30), 25)

  def test_raised_by_an_event_function(self) -> None:
    """The same for what Qt calls by itself, as 'paintEvent'."""

    class Paints(QWidget):
      """Fails as it is painted."""

      def paintEvent(self, event: Any) -> None:
        """Asked by Qt."""
        raise Mine('painting')

    def grabs(noted: list) -> None:
      """Catches it."""
      try:
        Paints().grab()
      except Mine:
        noted.append('caught')

    self.assertEqual(self._inApp(grabs), ['caught', 'went on', 0])

  def test_in_the_loop_of_another_thread(self) -> None:
    """A thread whose slot raises ends, as before, and it is raised where
    the program waits for it; one whose slot catches goes on."""

    class Worker(Teller):
      """Lives in the other thread."""

      caught = 0

      def fail(self) -> None:
        """Raises."""
        raise Mine('in a worker')

      def catches(self) -> None:
        """Catches what another slot raises."""
        inner = Teller()
        inner.told.connect(fails)
        try:
          inner.told.emit()
        except Mine:
          self.caught += 1

    worker, thread = Worker(), QThread()
    worker.moveToThread(thread)
    thread.start()
    worker.told.connect(worker.catches)
    for _ in range(2):
      worker.told.emit()
      self._spin(30)
    self.assertEqual(worker.caught, 2)
    self.assertTrue(thread.isRunning())
    worker.told.connect(worker.fail)
    worker.told.emit()
    with self.assertRaises(Mine):
      thread.wait()
    thread.wait()
    self.assertTrue(thread.isFinished())

  def test_no_other_thread_is_disturbed(self) -> None:
    """A worker that raises and catches all the time takes nothing from the
    slots of this thread, and nothing of it is raised here."""

    class Busy(Teller):
      """Catches what its own slots raise."""

      caught = 0

      def work(self) -> None:
        """Runs in the other thread for a while."""
        inner = Teller()
        inner.told.connect(fails)
        ends = time.monotonic() + 0.5
        while time.monotonic() < ends:
          try:
            inner.told.emit()
          except Mine:
            self.caught += 1

    worker, thread, ticks = Busy(), QThread(), []
    here = Teller()
    here.told.connect(lambda: ticks.append(1))
    worker.moveToThread(thread)
    thread.start()
    worker.told.connect(worker.work)
    worker.told.emit()
    ends, emitted = time.monotonic() + 0.4, 0
    while time.monotonic() < ends:
      here.told.emit()
      emitted += 1
    thread.quit()
    thread.wait()
    self.assertGreater(worker.caught, 10)
    self.assertEqual(len(ticks), emitted)

  def test_events_turned_for_a_while(self) -> None:
    """'processEvents' with a time given comes back as it is raised, and the
    loop outside of it goes on."""
    teller, took = Teller(), []
    teller.told.connect(fails, Qt.ConnectionType.QueuedConnection)

    def turns(noted: list) -> None:
      """Catches it."""
      teller.told.emit()
      before = time.perf_counter()
      try:
        self.app.processEvents(
            QEventLoop.ProcessEventsFlag.AllEvents, 2000)
      except Mine:
        noted.append('caught')
      took.append(time.perf_counter() - before)

    self.assertEqual(self._inApp(turns), ['caught', 'went on', 0])
    self.assertLess(took[0], 1)

  def test_a_window_it_came_out_of(self) -> None:
    """A dialog or a menu does not stay on the screen, where it would keep
    every other window waiting."""
    dialogs = [QDialog(self.window), QMessageBox(self.window)]
    for dialog in dialogs:
      for modal in (False, True):
        dialog.setModal(modal)

        def opens(noted: list) -> None:
          """Catches it."""
          QTimer.singleShot(5, fails)
          try:
            dialog.exec()
          except Mine:
            noted.append(dialog.isVisible())
          noted.append(self.app.activeModalWidget())
          noted.append(dialog.isModal() == modal)

        self.assertEqual(
            self._inApp(opens), [False, None, True, 'went on', 0])
    menu = QMenu(self.window)
    menu.addAction('one')

    def pops(noted: list) -> None:
      """Catches it. A real screen may still give the focus to a dialog
      before, which closes the menu as any does: it is opened again then."""
      for _ in range(50):
        QTimer.singleShot(5, lambda: fails() if menu.isVisible() else None)
        try:
          menu.exec(QPoint(5, 5))
        except Mine:
          noted.append(menu.isVisible())
          break
      noted.append(self.app.activePopupWidget())

    self.assertEqual(self._inApp(pops), [False, None, 'went on', 0])

  def test_a_worker_nobody_waits_for(self) -> None:
    """What it raises comes out of 'app.exec()', which would ask nothing of
    Python any more else; the window stays usable where that is caught
    around a dialog."""

    class Worker(Teller):
      """Fails in the other thread."""

      def work(self) -> None:
        """Started by the thread."""
        raise Mine('in a worker')

    for run in (self.app.exec, lambda: self._spin(3000)):
      worker, thread = Worker(), QThread()
      worker.moveToThread(thread)
      thread.started.connect(worker.work)
      QTimer.singleShot(0, thread.start)
      before = time.perf_counter()
      with self.assertRaises(Mine):
        run()
      self.assertLess(time.perf_counter() - before, 2)
      thread.quit()
      thread.wait()
    self.assertGreaterEqual(self._spin(30), 25)

  def test_the_end_of_the_application_is_told(self) -> None:
    """By 'aboutToQuit', as where 'quit' ends it, for one nobody catches."""
    quits = []
    connection = self.app.aboutToQuit.connect(lambda: quits.append(1))
    self.addCleanup(self.app.aboutToQuit.disconnect, connection)
    for _ in range(2):
      QTimer.singleShot(0, fails)
      with self.assertRaises(Mine):
        self.app.exec()
    self.assertEqual(quits, [1, 1])

  def test_a_thread_of_its_own_of_qt(self) -> None:
    """A QQmlEngine loads by a thread it has made, whose loop nobody starts
    again: what a function raises there ends the program's call, and the
    engine goes on loading."""
    if 'QtQml' not in Rituals.getInstalledParts():
      self.skipTest('QtQml is not here')
    from cutienator.QtQml import QQmlAbstractUrlInterceptor
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    main, asked = threading.get_ident(), []

    class Looks(QQmlAbstractUrlInterceptor):
      """Fails once, in the thread of the engine."""

      def intercept(self, path: Any, type_: Any) -> Any:
        """Asked for each file."""
        if threading.get_ident() != main:
          asked.append(path)
          if len(asked) == 1:
            raise Mine('in the thread of the engine')
        return path

    engine, looks = QQmlEngine(), Looks()
    engine.addUrlInterceptor(looks)
    with self.assertRaises(Mine):
      engine.setExternalSingletonInstance('a', 'a', None)
    before = time.perf_counter()
    for _ in range(2):
      self.assertFalse(engine.setExternalSingletonInstance('a', 'a', None))
    component = QQmlComponent(engine)
    component.setData(b'import QtQml; QtObject {}', QUrl())
    self.assertTrue(component.isReady(), component.errorString())
    self.assertLess(time.perf_counter() - before, 5)
    self.assertGreater(len(asked), 1)
    engine.removeUrlInterceptor(looks)
