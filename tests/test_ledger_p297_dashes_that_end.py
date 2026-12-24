"""
TestDashesThatEnd tests that a pen and a stroker take no number with which
Qt never comes back from painting.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import unittest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.QtGui import QColor, QImage, QPainter, QPainterPath  # NOQA
from cutienator.QtGui import QPainterPathStroker, QPen  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA

NONE = (float('nan'), float('inf'), float('-inf'))


class TestDashesThatEnd(BaseTest):
  """The ledger's P297."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def _path() -> QPainterPath:
    """A rectangle and an ellipse."""
    path = QPainterPath()
    path.addRect(5, 5, 50, 30)
    path.addEllipse(5, 5, 50, 50)
    return path

  def _paints(self, pen: QPen) -> int:
    """How many points of a picture a pen has painted."""
    target = QImage(64, 64, QImage.Format.Format_ARGB32_Premultiplied)
    target.fill(QColor('white'))
    painter = QPainter(target)
    painter.setPen(pen)
    painter.drawPath(self._path())
    painter.end()
    white = QColor('white').rgba()
    return sum(target.pixel(x, y) != white for x in range(64)
               for y in range(64))

  def test_numbers_that_are_none(self) -> None:
    """Refused where they are set, and what was set stays."""
    pen, stroker = QPen(QColor('red'), 2.0), QPainterPathStroker()
    for one in (pen, stroker):
      one.setDashPattern([2.0, 3.0])
      one.setDashOffset(1.5)
    stroker.setWidth(4.0)
    for value in NONE:
      with self.subTest(value=value):
        for call in (lambda: pen.setDashPattern([1.0, value]),
                     lambda: pen.setDashOffset(value),
                     lambda: stroker.setDashPattern([value, 1.0]),
                     lambda: stroker.setDashOffset(value),
                     lambda: stroker.setWidth(value),
                     lambda: stroker.setCurveThreshold(value)):
          with self.assertRaises(ValueError):
            call()
    for one in (pen, stroker):
      self.assertEqual([*one.dashPattern()], [2.0, 3.0])
      self.assertEqual(one.dashOffset(), 1.5)
    self.assertEqual(stroker.width(), 4.0)
    self.assertGreater(self._paints(pen), 50)
    self.assertFalse(stroker.createStroke(self._path()).isEmpty())

  def test_a_threshold_of_nothing(self) -> None:
    """Qt cut curves in smaller pieces for ever."""
    stroker = QPainterPathStroker()
    for value in (0.0, -1.0):
      with self.assertRaises(ValueError):
        stroker.setCurveThreshold(value)
    stroker.setCurveThreshold(0.01)
    self.assertFalse(stroker.createStroke(self._path()).isEmpty())

  def test_a_stroker_of_a_pen(self) -> None:
    """It takes the width of the pen."""
    pen = QPen(QColor('red'), 3.0)
    self.assertEqual(QPainterPathStroker(pen).width(), 3.0)
    pen.setWidthF(NONE[0])
    with self.assertRaises(ValueError):
      QPainterPathStroker(pen)

  def test_what_ends(self) -> None:
    """All other numbers are taken as before."""
    for pattern in ([0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, -1.0], [3.0],
                    [1.0, 2.0, 3.0], []):
      for offset in (0.0, -3.5, 1.7e12):
        with self.subTest(pattern=pattern, offset=offset):
          pen = QPen(QColor('red'), 2.0)
          pen.setDashPattern(pattern)
          pen.setDashOffset(offset)
          self.assertGreaterEqual(self._paints(pen), 0)


if __name__ == '__main__':
  unittest.main()
