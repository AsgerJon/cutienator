"""
TestNothingIsLost tests what else waits for an exception the program catches,
which thread raises one of a thread of Qt's own, and what a call that raised
has done with the objects it was handed.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import os
import sys
import threading
import time
import unittest
import weakref
from typing import TYPE_CHECKING

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.cute import Signal  # NOQA
from cutienator.occult import RaisedElsewhere, Rituals, Ugly  # NOQA
from cutienator.QtCore import QEventLoop, QObject, QPoint  # NOQA
from cutienator.QtCore import QProcess, QSize, QString  # NOQA
from cutienator.QtCore import QThread, QThreadPool, QTimer, Qt  # NOQA
from cutienator.QtGui import QKeySequence, QRasterWindow  # NOQA
from cutienator.QtGui import QShortcut  # NOQA
from cutienator.QtGui import QStandardItem, QStandardItemModel  # NOQA
from cutienator.QtGui import QWindow  # NOQA
from cutienator.QtWidgets import QApplication, QDialog, QMenu  # NOQA
from cutienator.QtWidgets import QTreeWidget, QTreeWidgetItem  # NOQA
from cutienator.QtWidgets import QWidget  # NOQA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

#  What a platform of Qt tells of a key and of the mouse by, and of a window
#  the user closes: queued, as those of a screen are.
_KEY = ('_ZN22QWindowSystemInterface14handleKeyEventINS_15DefaultDelivery'
        'EEEbP7QWindowN6QEvent4TypeEi6QFlagsIN2Qt16KeyboardModifierEERK7Q'
        'Stringbt')
_MOUSE = ('_ZN22QWindowSystemInterface16handleMouseEventINS_15DefaultDeliv'
          'eryEEEbP7QWindowRK7QPointFS6_6QFlagsIN2Qt11MouseButtonEES9_N6QE'
          'vent4TypeES7_INS8_16KeyboardModifierEENS8_16MouseEventSourceE')
_CLOSE = ('_ZN22QWindowSystemInterface16handleCloseEventINS_15DefaultDeliv'
          'eryEEEbP7QWindow')


class Mine(Exception):
  """What the tests raise."""


class Teller(QObject):
  """Tells a number."""

  told = Signal(int)


class Typed(QWidget):
  """Notes what the user does, and raises at each key that is told so."""

  def __init__(self, seen: List[Any], raising: str = 'A') -> None:
    """Notes into 'seen'."""
    QWidget.__init__(self)
    self.seen, self.raising = seen, raising

  def keyPressEvent(self, event: Any) -> None:
    """Notes the letter."""
    self.seen.append(chr(int(event.key())))
    if self.seen[-1] in self.raising:
      raise Mine('mine')

  def mousePressEvent(self, event: Any) -> None:
    """Notes it."""
    self.seen.append('press')

  def mouseReleaseEvent(self, event: Any) -> None:
    """Notes it."""
    self.seen.append('release')

  def closeEvent(self, event: Any) -> None:
    """Notes it, and stays."""
    self.seen.append('close')
    event.ignore()

  def paintEvent(self, event: Any) -> None:
    """Notes it."""
    self.seen.append('painted')


class Drawn(QRasterWindow):
  """A window with no widget in it, which notes keys as 'Typed' does."""

  def __init__(self, seen: List[Any]) -> None:
    """Notes into 'seen'."""
    QRasterWindow.__init__(self)
    self.seen = seen

  def keyPressEvent(self, event: Any) -> None:
    """Notes the letter, and raises at the first."""
    self.seen.append(chr(int(event.key())))
    if self.seen[-1] == 'A':
      raise Mine('mine')


class TestNothingIsLost(BaseTest):
  """The ledger's P278."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests, and Qt's own functions a platform
    calls, where this system names them so."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    cls.gui = None
    if sys.platform.startswith('linux'):
      with open('/proc/self/maps') as maps:
        for line in maps:
          if 'libQt6Gui.so' in line:
            cls.gui = ctypes.CDLL(line.split()[-1])
            break

  def setUp(self) -> None:
    """What was noted."""
    self.seen = []  # type: List[Any]

  def tearDown(self) -> None:
    """Nothing is left on its way."""
    self.assertFalse(Rituals.hasKeptException())
    self.assertFalse(RaisedElsewhere.__on_their_way__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _fails(self, *_: Any) -> None:
    """Notes it and raises."""
    self.seen.append('raised')
    raise Mine('mine')

  def _runs(self, done: Callable, seconds: float = 10.) -> None:
    """Runs the application, again after each exception, until 'done' says
    so, and a moment more."""
    looks, end = QTimer(), time.monotonic() + seconds
    #  Not by 'quit', which asks the windows, and one of them stays.
    looks.timeout.connect(lambda: self.app.exit() if (
        done() or time.monotonic() > end) else None)
    looks.start(20)
    while not done() and time.monotonic() < end:
      try:
        self.app.exec()
      except Mine:
        self.seen.append('caught')
    looks.stop()

  def _shown(self, widget: QWidget) -> Any:
    """Shows a window, and gives its QWindow once it is there."""
    if self.gui is None or not hasattr(self.gui, _KEY):
      self.skipTest('the functions of a platform have other names here')
    widget.resize(200, 200)
    widget.show()
    widget.activateWindow()
    widget.setFocus()
    end = time.monotonic() + 10
    while time.monotonic() < end and not widget.hasFocus():
      self.app.processEvents()
    for _ in range(20):
      self.app.processEvents()
      time.sleep(0.002)
    del self.seen[:]
    self.addCleanup(widget.hide)
    return widget.windowHandle()

  def _types(self, window: Any, letters: str, held: int = 0) -> None:
    """The user presses keys one after the other, and lets go of each."""
    tells = getattr(self.gui, _KEY)
    tells.argtypes = (
        ctypes.c_void_p, *(ctypes.c_int,) * 3, ctypes.c_void_p,
        ctypes.c_bool, ctypes.c_ushort)
    tells.restype = ctypes.c_bool
    for letter in letters:
      text = QString(letter)
      for kind in (6, 7):
        tells(window.uglySide.getAddress(), kind, ord(letter), held,
              text.uglySide.getAddress(), False, 1)

  def _clicks(self, window: Any) -> None:
    """The user clicks into the window."""
    tells = getattr(self.gui, _MOUSE)
    tells.argtypes = (*(ctypes.c_void_p,) * 3, *(ctypes.c_int,) * 5)
    tells.restype = ctypes.c_bool
    at = (ctypes.c_double * 2)(20., 20.)
    for kind, state in ((2, 1), (3, 0)):
      tells(window.uglySide.getAddress(), at, at, state, 1, kind, 0, 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT THE USER DOES # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_keys_and_clicks(self) -> None:
    """Those behind the key whose function raised come, in their order."""
    widget = Typed(self.seen)
    window = self._shown(widget)
    self._types(window, 'ABC')
    self._clicks(window)
    self._types(window, 'D')
    self._runs(lambda: 'D' in self.seen)
    self.assertEqual(self.seen, [
        'A', 'caught', 'B', 'C', 'press', 'release', 'D'])

  def test_every_key_raises(self) -> None:
    """Each is told once, and each exception comes out."""
    widget = Typed(self.seen, 'ABCDEF')
    self._types(self._shown(widget), 'ABCDEF')
    self._runs(lambda: self.seen.count('caught') == 6)
    self.assertEqual(
        self.seen, [each for key in 'ABCDEF' for each in (key, 'caught')])

  def test_a_shortcut(self) -> None:
    """So does a shortcut."""
    widget = Typed(self.seen)
    shortcut = QShortcut(QKeySequence('Ctrl+S'), widget)
    shortcut.activated.connect(lambda: self.seen.append('saved'))
    window = self._shown(widget)
    self._types(window, 'A')
    self._types(window, 'S', 0x04000000)
    self._runs(lambda: 'saved' in self.seen)
    self.assertEqual(self.seen, ['A', 'caught', 'saved'])

  def test_a_window_the_user_closes(self) -> None:
    """It is asked, and stays where the program says so."""
    widget = Typed(self.seen)
    window = self._shown(widget)
    self._types(window, 'A')
    closes = getattr(self.gui, _CLOSE)
    closes.argtypes = (ctypes.c_void_p,)
    closes(window.uglySide.getAddress())
    self._runs(lambda: 'close' in self.seen)
    self.assertEqual(self.seen, ['A', 'caught', 'close'])
    self.assertTrue(widget.isVisible())

  def _closes(self, window: Any) -> None:
    """The user closes a window."""
    closes = getattr(self.gui, _CLOSE)
    closes.argtypes = (ctypes.c_void_p,)
    closes(window.uglySide.getAddress())

  def test_the_user_closes_behind_a_key(self) -> None:
    """The keys come first, also where the exception is out already."""
    window = self._shown(Typed(self.seen))
    self._types(window, 'ABC')
    with self.assertRaises(Mine):
      self.app.exec()
    self._closes(window)
    self._runs(lambda: 'close' in self.seen)
    self.assertEqual(self.seen, ['A', 'B', 'C', 'close'])

  def test_what_the_program_closes(self) -> None:
    """It closes at once, whatever of the user waits still: 'close()' gave
    False, and the window stayed (P285)."""
    asked, menu, plain = Typed(self.seen), QMenu(), QWidget()
    drawn = QWindow()
    menu.addAction('one')
    for each in (plain, drawn):
      each.show()
      self.addCleanup(each.hide)
    window = self._shown(asked)
    self._types(window, 'ABC')
    with self.assertRaises(Mine):
      self.app.exec()
    menu.popup(QPoint(5, 5))
    self.addCleanup(menu.hide)
    for each in (menu, plain, drawn):
      with self.subTest(each=type(each).__name__):
        self.assertTrue(each.close())
        self.assertFalse(each.isVisible())
    self.assertEqual(self.seen, ['A'])
    self.assertFalse(asked.close())
    self.assertEqual(self.seen, ['A', 'close'])
    self._runs(lambda: 'C' in self.seen)
    self.assertEqual(self.seen, ['A', 'close', 'B', 'C'])

  def test_the_application_quits(self) -> None:
    """Asked by whoever caught the exception: the window said no to it."""

    class Leaving(Typed):
      """One that lets itself be closed."""

      def closeEvent(self, event: Any) -> None:
        """Notes it."""
        self.seen.append('close')
        event.accept()

    window = self._shown(Leaving(self.seen))
    loop, late = QEventLoop(), QTimer()

    def catches() -> None:
      """Leaves, with a key waiting."""
      self._types(window, 'AB')
      try:
        loop.exec()
      except Mine:
        self.app.quit()
        self.seen.append('left')

    QTimer.singleShot(0, catches)
    late.timeout.connect(lambda: self.app.exit(7))
    late.start(3000)
    self.assertEqual(self.app.exec(), 0)
    late.stop()
    self.assertEqual(self.seen[:3], ['A', 'close', 'left'])

  def test_all_windows_at_once(self) -> None:
    """So they do by 'closeAllWindows'."""
    window = self._shown(Typed(self.seen))
    others = [QWidget(), QWidget()]
    for each in others:
      each.show()
      self.addCleanup(each.hide)
    self._types(window, 'AB')
    with self.assertRaises(Mine):
      self.app.exec()
    window.hide()
    self.app.closeAllWindows()
    self.assertEqual([each.isVisible() for each in others], [False, False])

  def test_a_dialog_that_tells_of_it(self) -> None:
    """The window behind a dialog that is modal is told nothing, as where
    nothing was raised."""
    widget = Typed(self.seen)
    window = self._shown(widget)
    self._types(window, 'AB')
    self._clicks(window)
    with self.assertRaises(Mine):
      self.app.exec()
    dialog = QDialog(widget)
    QTimer.singleShot(80, dialog.accept)
    dialog.exec()
    self._types(window, 'C')
    self._runs(lambda: 'C' in self.seen)
    self.assertEqual(self.seen, ['A', 'C'])

  def test_a_dialog_before_another_window(self) -> None:
    """So it is for one that has no widget, as those of QML."""
    self._shown(Typed(self.seen))
    window = Drawn(self.seen)
    window.resize(QSize(100, 100))
    window.show()
    self.addCleanup(window.hide)
    self._types(window, 'AB')
    with self.assertRaises(Mine):
      self.app.exec()
    dialog = QDialog()
    dialog.setModal(True)
    QTimer.singleShot(80, dialog.accept)
    dialog.exec()
    self._types(window, 'C')
    self._runs(lambda: 'C' in self.seen)
    self.assertEqual(self.seen, ['A', 'C'])

  def test_a_window_that_goes(self) -> None:
    """What waits for one that is gone goes with it."""
    widget = Typed(self.seen)
    self._types(self._shown(widget), 'AB')
    with self.assertRaises(Mine):
      self.app.exec()
    widget.hide()
    widget.uglySide.call('ritual_ZN7QWidget7destroyEbb', True, True)
    self._runs(lambda: False, 0.1)
    self.assertEqual(self.seen, ['A'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT THE SYSTEM TELLS  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_end_of_a_process(self) -> None:
    """What a program has written, and that it has ended, is heard."""
    quick, process = QProcess(), QProcess()
    quick.finished.connect(self._fails)
    process.readyReadStandardOutput.connect(
        lambda: self.seen.append('output'))
    process.finished.connect(lambda *_: self.seen.append('finished'))
    for each in (quick, process):
      each.start(sys.executable, ['-I', '-c', 'print(1)'])
      self.assertTrue(each.waitForStarted(20000))
    time.sleep(0.5)
    self._runs(lambda: 'finished' in self.seen)
    self.assertEqual(sorted(self.seen), [
        'caught', 'finished', 'output', 'raised'])

  def test_a_window_that_comes(self) -> None:
    """One that comes to the screen in that moment is painted."""
    widget = Typed(self.seen)
    QTimer.singleShot(0, self._fails)
    widget.resize(50, 50)
    widget.show()
    self.addCleanup(widget.hide)
    time.sleep(0.1)
    self._runs(lambda: 'painted' in self.seen, 3)
    self.assertIn('painted', self.seen)
    self.assertIn('caught', self.seen)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THREADS OF QT'S OWN  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _late(self) -> None:
    """Raises after a moment."""
    time.sleep(0.05)
    self._fails()

  def test_whoever_waits_raises_it(self) -> None:
    """A thread of the program that waits for it, by a QThread or a pool,
    while the application runs."""

    def byThread() -> None:
      """Waits for one."""
      maker = QThread.create(self._late)
      maker.start()
      maker.wait()

    def byPool() -> None:
      """Waits for a task."""
      pool = QThreadPool()
      pool.start(self._late)
      pool.waitForDone()

    for waits in (byThread, byPool):
      with self.subTest(waits=waits.__name__):
        del self.seen[:]

        def runs() -> None:
          """Runs in a thread of its own."""
          try:
            waits()
          except Mine:
            self.seen.append('there')
          self.seen.append('over')

        thread = threading.Thread(target=runs)
        thread.start()
        self._runs(lambda: 'over' in self.seen)
        thread.join(10)
        self.assertEqual(self.seen, ['raised', 'there', 'over'])

  def test_nobody_else_raises_it(self) -> None:
    """A thread with work of its own never does: the application does."""
    ends, wrong = threading.Event(), []

    def works() -> None:
      """Calls Qt all the time."""
      while not ends.is_set():
        try:
          QSize(1, 2).width()
        except Mine as mine:
          wrong.append(mine)

    thread = threading.Thread(target=works)
    thread.start()
    try:
      for count in range(1, 6):
        maker = QThread.create(self._fails)
        QTimer.singleShot(0, maker.start)
        self._runs(lambda: self.seen.count('caught') == count)
    finally:
      ends.set()
      thread.join(10)
    self.assertEqual(wrong, [])
    self.assertEqual(self.seen, ['raised', 'caught'] * 5)

  def test_another_loop_hears_everything(self) -> None:
    """A worker is called for every signal, though a thread it has nothing
    to do with raises."""

    class Worker(Teller):
      """Lives in another thread."""

      heard = 0

      def hears(self, _: int) -> None:
        """Counts them."""
        self.heard += 1
        time.sleep(0.0005)

    worker, thread = Worker(), QThread()
    worker.told.connect(worker.hears)
    worker.moveToThread(thread)
    maker = QThread.create(self._fails)
    thread.start()
    for number in range(50):
      worker.told.emit(number)
    with self.assertRaises(Mine):
      maker.start()
      time.sleep(0.2)
      maker.wait()
    end = time.monotonic() + 5
    while worker.heard < 50 and time.monotonic() < end:
      time.sleep(0.01)
    thread.quit()
    thread.wait()
    self.assertEqual(worker.heard, 50)

  def test_no_slot_is_cut_short(self) -> None:
    """A slot in the midst of its work goes on to its end, and the loop
    raises it then; where the slot waits for that very thread it does."""
    makers = [QThread.create(self._fails) for _ in range(2)]

    def works() -> None:
      """Calls Qt after the thread has raised."""
      makers[0].start()
      time.sleep(0.05)
      QTreeWidgetItem(['a']).setText(0, 'b')
      self.seen.append('done')

    def waits() -> None:
      """Waits for it, long after."""
      makers[1].start()
      time.sleep(0.05)
      QTreeWidgetItem(['a']).setText(0, 'b')
      try:
        makers[1].wait()
      except Mine:
        self.seen.append('waited')

    for slot, last in ((works, 'caught'), (waits, 'waited')):
      QTimer.singleShot(0, slot)
      self._runs(lambda: last in self.seen)
    self.assertEqual(self.seen, [
        'raised', 'done', 'caught', 'raised', 'waited'])

  def test_several_at_once(self) -> None:
    """Each of them comes out."""
    makers = [QThread.create(self._fails) for _ in range(4)]
    QTimer.singleShot(0, lambda: [maker.start() for maker in makers])
    self._runs(lambda: self.seen.count('caught') == 4, 5)
    self.assertEqual(sorted(self.seen), ['caught'] * 4 + ['raised'] * 4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT A CALL WAS HANDED # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_call_that_was_refused(self) -> None:
    """Qt never saw what it was handed: Python owns an item as before, and
    keeps no QObject for it."""
    tree, item = QTreeWidget(), QTreeWidgetItem(['a'])
    with self.assertRaises(OverflowError):
      tree.insertTopLevelItem(2 ** 40, item)
    self.assertTrue(item.uglySide.isOwned())
    self.assertEqual(dict(Ugly.__handed_loose__), {})
    tree.insertTopLevelItem(0, item)
    self.assertFalse(item.uglySide.isOwned())
    self.assertIs(tree.topLevelItem(0), item)
    handed = QTreeWidget()
    address = handed.uglySide.getAddress()
    handed.uglySide.handOver(address)
    with self.assertRaises(NotImplementedError):
      Rituals.callFrom('QtCore', 'ritual_there_is_none', address)
    seen = weakref.ref(handed)
    del handed
    gc.collect()
    self.assertIsNone(seen())

  def test_a_call_that_raised_later(self) -> None:
    """Qt has taken what it was handed, and a slot raised: who took it is
    held by the item, as where nothing was raised."""
    for raises in (False, True):
      with self.subTest(raises=raises):
        model, item = QStandardItemModel(), QStandardItem('a')
        if raises:
          model.rowsInserted.connect(self._fails)
        try:
          model.appendRow(item)
        except Mine:
          self.seen.append('caught')
        seen = weakref.ref(model)
        del model
        gc.collect()
        self.assertIsNotNone(seen())
        self.assertIs(item.model(), seen())
        self.assertFalse(item.uglySide.isOwned())
    self.assertEqual(self.seen, ['raised', 'caught'])


if __name__ == '__main__':
  unittest.main()
