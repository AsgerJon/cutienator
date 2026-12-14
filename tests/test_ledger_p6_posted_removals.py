"""
TestLedgerP6PostedRemovals tests the mend of the ledger's P6, written on
2026-12-14: as Python ends, cutienator has Qt run the removals
'deleteLater' posted until Qt has none left, those Qt posts itself as it
removes an object among them, on the ritual
'ritual_cute_send_posted_events', which counts what Qt ran. Before, the
removal of the render aspect of a Qt3DWindow, which Qt posts as the
window is removed, ran as the program itself ended, and ended one such
program in five badly. The tests run against the real target files. The
one of the Qt3DWindow is skipped, saying so, where Qt3DExtras is not
installed.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

#  A program that makes a Qt3DWindow and drops it, so that its removal is
#  carried out as Python ends; code 77 says Qt3DExtras is not here.
_DROPPED_WINDOW = """
import gc
import sys
try:
  from cutienator.QtGui import QGuiApplication
  from cutienator.Qt3DExtras import Qt3DWindow
  app = QGuiApplication(sys.argv)
  window = Qt3DWindow()
except NotImplementedError:
  sys.exit(77)
del window
gc.collect()
"""


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestLedgerP6PostedRemovals(BaseTest):
  """The removals Qt posts, run while Python is there."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which Qt's posted events want."""
    cls.app = _app()

  def setUp(self) -> None:
    """Skips where the target file of QtCore has not the ritual."""
    from cutienator.cute import CuteMixin
    from cutienator.occult import Rituals
    name = CuteMixin.__posted_ritual__
    if name not in Rituals.getSigils('QtCore'):
      self.skipTest("the sigil file of QCoreApplication has no '%s'" % name)
    try:
      Rituals.callFrom('QtCore', name, None, 52)
    except NotImplementedError as missing:
      self.skipTest('the target file of QtCore is older: %s' % missing)

  def test_the_ritual_counts_what_qt_ran(self) -> None:
    """Two removals posted are counted as run, and a second run finds
    none."""
    from cutienator.QtCore import QObject
    from cutienator.cute import CuteMixin
    CuteMixin._runPostedRemovals()
    first, second = QObject(), QObject()
    gone = []
    first.destroyed.connect(lambda *given: gone.append('first'))
    second.destroyed.connect(lambda *given: gone.append('second'))
    first.deleteLater()
    second.deleteLater()
    self.assertEqual(gone, [])
    self.assertEqual(CuteMixin._runPostedRemovals(), 2)
    self.assertEqual(sorted(gone), ['first', 'second'])
    self.assertEqual(CuteMixin._runPostedRemovals(), 0)

  def test_other_events_are_left_posted(self) -> None:
    """Only the removals are run and counted: another event posted
    stays posted."""
    from cutienator.QtCore import QCoreApplication, QEvent, QObject
    from cutienator.cute import CuteMixin

    class Noting(QObject):
      """Notes the events of a type of a program it is sent."""

      def __init__(self) -> None:
        """Nothing noted yet."""
        super().__init__()
        self.noted = 0

      def event(self, event: Any) -> bool:
        """Counts an event of the type QEvent.User."""
        if event.type() == QEvent.Type.User:
          self.noted += 1
          return True
        return super().event(event)

    receiver = Noting()
    QCoreApplication.postEvent(receiver, QEvent(QEvent.Type.User))
    self.assertEqual(CuteMixin._runPostedRemovals(), 0)
    self.assertEqual(receiver.noted, 0)
    self.app.processEvents()
    self.assertEqual(receiver.noted, 1)

  def test_a_dropped_qt3d_window_ends_well(self) -> None:
    """A program that makes a Qt3DWindow and drops it ends with code 0,
    twelve times of twelve."""
    here = os.path.dirname(os.path.abspath(__file__))
    env = dict(os.environ)
    paths = [os.path.join(os.path.dirname(here), 'src')]
    if env.get('PYTHONPATH'):
      paths.append(env['PYTHONPATH'])
    env['PYTHONPATH'] = os.pathsep.join(paths)
    env.setdefault('QT_QPA_PLATFORM', 'offscreen')
    codes = []
    for _ in range(12):
      ran = subprocess.run(
          [sys.executable, '-B', '-c', _DROPPED_WINDOW], env=env,
          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
      if ran.returncode == 77:
        self.skipTest('Qt3DExtras is not installed here')
      codes.append(ran.returncode)
    self.assertEqual(codes, [0] * 12)
