"""
TestLedgerP96LetGo tests the mend of the ledger's P96, written on
2026-12-15: as Python lets go of a QObject nothing of Qt holds, cutienator
takes back from C++ each function of Qt the class of the program wrote anew,
and only then has Qt remove the object by 'deleteLater'. Before, Qt called
the 'event' of the program for the event that removes the object, or its
'timerEvent' while the object waited, and "Qt called 'event' of a 'Dialog'
that Python has let go of" came out of whatever ran then. The tests run
against the real target files, on Qt's platform 'offscreen' where a window
is made.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import subprocess
import sys
import weakref
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  A program of two steps: a dialog is done and let go of, and a second one
#  runs its own loop, in which the first still waits for its removal. Then
#  the program ends with one more object let go of and not removed yet.
_TWO_DIALOGS = """
import gc
import sys
import weakref
from cutienator.QtCore import QObject, QTimer
from cutienator.QtWidgets import QApplication, QDialog

app = QApplication(sys.argv[:1])


class First(QDialog):

  def event(self, event):
    return QDialog.event(self, event)

  def timerEvent(self, event):
    pass


class Last(QObject):

  def event(self, event):
    return QObject.event(self, event)


def clicked():
  first = First()
  first.startTimer(5)
  first.destroyed.connect(lambda *given: print('first removed'))
  held = weakref.ref(first)
  first.show()
  first.accept()
  del first
  gc.collect()
  print('first let go of', held() is None)
  second = QDialog()
  QTimer.singleShot(60, second.accept)
  second.exec()
  print('second done')


QTimer.singleShot(0, clicked)
QTimer.singleShot(150, app.quit)
print('exec', app.exec())
last = Last()
last.objectName()
del last
"""


class TestLedgerP96LetGo(BaseTest):
  """What C++ still calls on an object Python has let go of."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  @staticmethod
  def _removeWaiting() -> None:
    """Has Qt run every removal 'deleteLater' posted."""
    from cutienator.QtCore import QCoreApplication, QEvent
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def _letGo(self, made: Any) -> int:
    """Lets go of the one object in the list, and gives the address of its
    C++ object, which is there until Qt gets to its removal."""
    held = weakref.ref(made[0])
    address = made[0].uglySide.getAddress()
    made.clear()
    gc.collect()
    self.assertIsNone(held())
    return address

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Taken back # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_last_event_is_no_error(self) -> None:
    """An object whose class writes 'event' anew is let go of and removed,
    and the function of the program is not called for it any more: an
    object, a window and a dialog."""
    from cutienator.QtCore import QObject
    from cutienator.QtGui import QGuiApplication, QRasterWindow
    from cutienator.QtWidgets import QDialog
    bases = [QObject]
    if QGuiApplication.platformName() == 'offscreen':
      bases.extend((QRasterWindow, QDialog))
    for base in bases:
      seen, gone = [], []

      class Told(base):
        """Notes every event."""

        def event(self, event: Any) -> bool:
          """Every event of the object."""
          seen.append(event.type())
          return base.event(self, event)

      for count in range(1, 4):
        with self.subTest(base=base.__name__, count=count):
          made = [Told()]
          made[0].destroyed.connect(lambda *given: gone.append(None))
          self.assertTrue(made[0].uglySide.isOurs())
          if base is not QObject:
            made[0].winId()
            self.assertTrue(seen)
          self._letGo(made)
          seen.clear()
          self._removeWaiting()
          self.assertEqual(len(gone), count)
          self.assertEqual(seen, [])

  def test_removed_by_the_program_and_let_go_of(self) -> None:
    """The same where the program asked for the removal itself and then let
    go of the object."""
    from cutienator.QtCore import QObject
    gone = []

    class Told(QObject):
      """Writes 'event' anew."""

      def event(self, event: Any) -> bool:
        """Every event of the object."""
        return QObject.event(self, event)

    made = [Told()]
    made[0].destroyed.connect(lambda *given: gone.append(None))
    made[0].deleteLater()
    self._letGo(made)
    self._removeWaiting()
    self.assertEqual(len(gone), 1)

  def test_an_abstract_method_gives_the_default(self) -> None:
    """A model waiting for its removal answers as an empty one: the number
    of rows the program wrote is taken back too."""
    from cutienator.QtCore import QAbstractListModel, QModelIndex
    from cutienator.occult import Rituals

    class Three(QAbstractListModel):
      """A model of three rows."""

      def rowCount(self, parent: Any = None) -> int:
        """Three rows."""
        return 3

      def data(self, index: Any, role: Any = None) -> Any:
        """Nothing in any of them."""
        return None

    name = 'ritual_ZNK18QAbstractItemModel8rowCountERK11QModelIndex'
    made = [Three()]
    address, root = made[0].uglySide.getAddress(), QModelIndex()
    where = root.uglySide.getAddress()
    self.assertEqual(Rituals.callFrom('QtCore', name, address, where), 3)
    self.assertEqual(self._letGo(made), address)
    self.assertEqual(Rituals.callFrom('QtCore', name, address, where), 0)
    self._removeWaiting()

  def test_one_dialog_after_another(self) -> None:
    """A dialog let go of waits through the whole loop of the next one, its
    timer running: nothing is raised, then or as the program ends."""
    env = {**os.environ, 'QT_QPA_PLATFORM': 'offscreen'}
    for name in ('DISPLAY', 'WAYLAND_DISPLAY'):
      env.pop(name, None)
    ran = subprocess.run(
      [sys.executable, '-B', '-c', _TWO_DIALOGS], env=env, timeout=120,
      stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    said = ran.stdout.decode().splitlines()
    self.assertEqual(said, [
      'first let go of True', 'second done', 'first removed', 'exec 0'])
    self.assertNotIn('RuntimeError', ran.stderr.decode())
    self.assertEqual(ran.returncode, 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Kept # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_one_with_a_parent_says_to_hold_it(self) -> None:
    """An object given a parent in C++ alone is not removed as Python lets
    go of it, keeps what the program wrote, and the error that says to hold
    it comes as Qt calls it."""
    from cutienator.QtCore import QCoreApplication, QEvent, QObject
    from cutienator.occult import Rituals

    class Told(QObject):
      """Writes 'event' anew."""

      def event(self, event: Any) -> bool:
        """Every event of the object."""
        return QObject.event(self, event)

    parent, made = QObject(), [Told()]
    Rituals.callFrom(
      'QtCore', 'ritual_ZN7QObject9setParentEPS_',
      made[0].uglySide.getAddress(), parent.uglySide.getAddress())
    self._letGo(made)
    self._removeWaiting()
    self.assertEqual(len(parent.children()), 1)
    with self.assertRaises(RuntimeError) as caught:
      QCoreApplication.sendEvent(
        parent.children()[0], QEvent(QEvent.Type.User))
    self.assertIn('Python has let go of', str(caught.exception))
