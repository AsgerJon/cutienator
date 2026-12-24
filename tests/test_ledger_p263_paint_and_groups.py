"""
TestPaintAndGroups tests four calls of QtGui that ended the program or never
came back.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.QtCore import QLine, QPoint, QRect, QSize
from cutienator.QtGui import QAction, QActionGroup, QBackingStore, QImage
from cutienator.QtGui import QPaintEngine, QPainter, QRegion, QWindow
from cutienator.QtWidgets import QApplication

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class Engine(QPaintEngine):
  """Paints nothing."""

  def begin(self, device: Any) -> bool:
    """Begins."""
    return True

  def end(self) -> bool:
    """Ends."""
    return True

  def updateState(self, state: Any) -> None:
    """Takes any."""

  def drawPixmap(self, *args: Any) -> None:
    """Draws none."""

  def type(self) -> Any:
    """One of a program."""
    return QPaintEngine.Type.User


class TestPaintAndGroups(BaseTest):
  """The ledger's P263."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def test_no_action(self) -> None:
    """A group takes an action, and None is none."""
    group = QActionGroup(None)
    with self.assertRaises(DispatchException):
      group.addAction(None)
    action = QAction('one', None)
    self.assertIs(group.addAction(action), action)
    self.assertEqual(group.addAction('two').text(), 'two')
    self.assertEqual(len(group.actions()), 2)

  def test_a_backing_store(self) -> None:
    """The end of a painting that never began."""
    window = QWindow()
    window.resize(QSize(20, 10))
    window.create()
    store = QBackingStore(window)
    if store.paintDevice() is None:
      #  Some systems have the memory from the start, as 'offscreen'.
      with self.assertRaises(RuntimeError):
        store.endPaint()
    store.resize(QSize(20, 10))
    store.beginPaint(QRegion(0, 0, 20, 10))
    store.endPaint()

  def test_an_engine_without_a_state(self) -> None:
    """It has one while a QPainter paints with it."""
    flag = QPaintEngine.DirtyFlag.DirtyPen
    engine = Engine(QPaintEngine.PaintEngineFeature.AllFeatures)
    for call in (engine.setDirty, engine.testDirty, engine.clearDirty):
      with self.assertRaises(RuntimeError):
        call(flag)
    with self.assertRaises(RuntimeError):
      engine.syncState()
    image = QImage(4, 4, QImage.Format.Format_ARGB32)
    painter = QPainter(image)
    there = painter.paintEngine()
    there.setDirty(flag)
    self.assertTrue(there.testDirty(flag))
    there.clearDirty(flag)
    self.assertFalse(there.testDirty(flag))
    painter.end()

  def test_fewer_than_none(self) -> None:
    """Qt counts a number below 0 down to 0, for ever."""
    engine = Engine(QPaintEngine.PaintEngineFeature.AllFeatures)
    for draw, thing in (
        (engine.drawLines, QLine(0, 0, 1, 1)),
        (engine.drawPoints, QPoint(1, 1)),
        (engine.drawRects, QRect(0, 0, 1, 1))):
      for given in (thing, None):
        with self.assertRaises((ValueError, DispatchException)):
          draw(given, -1)


if __name__ == '__main__':
  unittest.main()
