"""
TestCanvasLetsGo tests that Qt alone has a QCanvasPainterWidget let go of
what it draws with.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import unittest
from typing import Any

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QTimer  # NOQA
from cutienator.QtWidgets import QApplication, QWidget  # NOQA


class TestCanvasLetsGo(BaseTest):
  """The ledger's P296."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtCanvasPainter' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtCanvasPainter is not here')
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def _spin(self) -> None:
    """A frame or two."""
    QTimer.singleShot(100, self.app.exit)
    self.app.exec()

  def test_called_by_the_program(self) -> None:
    """Refused, and the widget draws on."""
    from cutienator.QtCanvasPainter import QCanvasPainterWidget
    outer, inner = QCanvasPainterWidget(), QCanvasPainterWidget()
    inner.setParent(outer)
    outer.show()
    self._spin()
    for one in (outer, inner):
      with self.assertRaises(RuntimeError):
        one.releaseResources()
    for _ in range(2):
      outer.update()
      self._spin()
    outer.hide()

  def test_called_by_qt(self) -> None:
    """The function of the program is, and may call Qt's own."""
    if os.environ.get('QT_QPA_PLATFORM') == 'offscreen':
      self.skipTest('there is no screen')
    from cutienator.QtCanvasPainter import QCanvasPainterWidget
    seen = []

    class Own(QCanvasPainterWidget):
      """Notes that it lets go, and that it draws."""

      def releaseResources(self) -> None:
        """Called by Qt."""
        seen.append('lets go')
        super().releaseResources()

      def paint(self, painter: Any) -> None:
        """Called by Qt."""
        seen.append('draws')

    one, window = Own(), QWidget()
    one.resize(80, 80)
    window.resize(100, 100)
    one.show()
    window.show()
    self._spin()
    self.assertIn('draws', seen)
    self.assertNotIn('lets go', seen)
    one.setParent(window)
    one.show()
    self._spin()
    self.assertIn('lets go', seen)
    self.assertEqual(seen[-1], 'draws')
    window.hide()


if __name__ == '__main__':
  unittest.main()
