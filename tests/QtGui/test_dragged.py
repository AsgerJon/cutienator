"""
TestDragged drags something out of a program and lets it go again, and asks
the drag while it goes on. By hand: Charon leaves what works on a real
screen to it, and nobody holds a mouse here, so each drag is given up.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from cutienator.QtCore import QMimeData, QObject, QPoint, QSize, QTimer, Qt
from cutienator.QtGui import QColor, QDrag, QGuiApplication, QPixmap

from tests.kept_test import KeptTest

DROP = Qt.DropAction
RED, BLUE = QColor(255, 0, 0), QColor(0, 0, 255)


class TestDragged(KeptTest):
  """QDrag."""

  @classmethod
  def setUpClass(cls) -> None:
    """A drag needs an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  @staticmethod
  def picture(color: QColor, wide: int = 9) -> QPixmap:
    """Gives a picture in one color."""
    one = QPixmap(wide, 7)
    one.fill(color)
    return one

  def drag(self) -> QDrag:
    """Gives a drag of a word."""
    self.source, data = QObject(), QMimeData()
    data.setText('needle')
    one = QDrag(self.source)
    one.setMimeData(data)
    return one

  def test_carried(self) -> None:
    """What is dragged, and the picture that goes with the mouse."""
    one = self.drag()
    self.assertIs(one.source(), self.source)
    self.assertIsNone(one.target())
    self.assertEqual(one.mimeData().text(), 'needle')
    self.assertTrue(one.pixmap().isNull())
    one.setPixmap(self.picture(RED))
    self.assertEqual(one.pixmap().size(), QSize(9, 7))
    self.assertEqual(one.pixmap().toImage().pixelColor(4, 4), RED)
    #  Until it is told, Qt holds a picture ten dots off the mouse.
    self.assertEqual(one.hotSpot(), QPoint(-10, -10))
    one.setHotSpot(QPoint(3, 5))
    self.assertEqual(one.hotSpot(), QPoint(3, 5))

  def test_cursors(self) -> None:
    """The cursor for what a drop would do: one of the program, or that of
    the desktop."""
    one = self.drag()
    one.setDragCursor(self.picture(RED, 11), DROP.CopyAction)
    one.setDragCursor(self.picture(BLUE, 12), DROP.LinkAction)
    for action, color, wide in ((DROP.CopyAction, RED, 11),
                                (DROP.LinkAction, BLUE, 12)):
      found = one.dragCursor(action)
      self.assertEqual(found.width(), wide)
      self.assertEqual(found.toImage().pixelColor(2, 2), color)
    #  No picture takes the one of the program away.
    one.setDragCursor(QPixmap(), DROP.CopyAction)
    self.assertNotEqual(one.dragCursor(DROP.CopyAction).width(), 11)
    self.assertEqual(one.dragCursor(DROP.LinkAction).width(), 12)

  def test_given_up(self) -> None:
    """A drag that is given up did nothing, and says while it goes on what
    a drop may do."""
    name, seen = QGuiApplication.platformName(), []  # type: Any
    if name not in ('offscreen', 'xcb'):
      self.skipTest('there the desktop itself drags, until a button is up')
    both = Qt.DropActions(DROP.CopyAction | DROP.MoveAction)
    for args, wanted, first in (
        ((both, DROP.MoveAction), both, DROP.MoveAction),
        ((both, DROP.CopyAction), both, DROP.CopyAction),
        ((Qt.DropActions(DROP.LinkAction), DROP.IgnoreAction),
         Qt.DropActions(DROP.LinkAction), DROP.LinkAction)):
      with self.subTest(args=args):
        one, told = self.drag(), []  # type: Any
        one.targetChanged.connect(told.append)
        del seen[:]
        timer = QTimer()
        timer.setSingleShot(True)
        timer.timeout.connect(lambda one=one: self.look(one, seen))
        timer.start(20)
        self.assertEqual(one.exec(*args), DROP.IgnoreAction)
        timer.stop()
        if name == 'xcb':
          self.assertEqual(seen, [(wanted, first, None)])
        self.assertEqual(one.supportedActions(), wanted)
        self.assertEqual(one.defaultAction(), first)
        self.assertIsNone(one.target())
        self.assertEqual(told, [])

  @staticmethod
  def look(one: QDrag, seen: List[Any]) -> None:
    """Asks a drag that goes on, and gives it up."""
    seen.append((one.supportedActions(), one.defaultAction(), one.target()))
    QDrag.cancel()
