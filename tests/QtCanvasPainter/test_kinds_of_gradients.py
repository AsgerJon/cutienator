"""
TestKindsOfGradients makes a QCanvasGradient of a kind of brush, or of a
brush: only one that is a gradient has colors to be asked for. By hand: see
the ledger's P336.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys

from worktoy.work_test import BaseTest

from cutienator.QtCanvasPainter import QCanvasBrush, QCanvasBoxShadow
from cutienator.QtCanvasPainter import QCanvasGradient, QCanvasImagePattern
from cutienator.QtCanvasPainter import QCanvasLinearGradient
from cutienator.QtGui import QColor, QGuiApplication

KIND = QCanvasBrush.BrushType


class TestKindsOfGradients(BaseTest):
  """The constructors C++ keeps for the classes of Qt."""

  @classmethod
  def setUpClass(cls) -> None:
    """Colors and brushes need no application, a picture does."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_four_kinds(self) -> None:
    """Each has its two colors, and more in between."""
    for kind in (KIND.LinearGradient, KIND.RadialGradient,
                 KIND.ConicalGradient, KIND.BoxGradient):
      with self.subTest(kind=kind.name):
        one = QCanvasGradient(kind)
        self.assertEqual(one.type(), kind)
        self.assertEqual(one.startColor(), QColor(0, 0, 0, 0))
        one.setStartColor(QColor(255, 0, 0))
        one.setEndColor(QColor(0, 0, 255))
        one.setColorAt(.5, QColor(0, 255, 0))
        self.assertEqual(one.startColor(), QColor(255, 0, 0))
        self.assertEqual(one.endColor(), QColor(0, 0, 255))
        self.assertEqual(
            [each.position for each in one.stops()], [0.0, .5, 1.0])
        #  One that is made of the brush has the same colors.
        other = QCanvasGradient(QCanvasBrush(one))
        self.assertEqual(other.type(), kind)
        self.assertEqual(other.endColor(), QColor(0, 0, 255))

  def test_no_gradient(self) -> None:
    """Any other kind has none, and Qt would read what is not there."""
    for kind in KIND:
      if kind.name.endswith('Gradient'):
        continue
      with self.subTest(kind=kind.name):
        with self.assertRaises(ValueError) as caught:
          QCanvasGradient(kind)
        self.assertIn(kind.name, str(caught.exception))
    for brush in (QCanvasBrush(), QCanvasBrush(QCanvasBoxShadow()),
                  QCanvasBrush(QCanvasImagePattern())):
      with self.subTest(brush=brush.type().name):
        with self.assertRaises(ValueError):
          QCanvasGradient(brush)

  def test_of_a_brush(self) -> None:
    """A brush that is a gradient is one again."""
    brush = QCanvasBrush(QCanvasLinearGradient(0.0, 0.0, 10.0, 0.0))
    one = QCanvasGradient(brush)
    self.assertEqual(one.type(), KIND.LinearGradient)
    self.assertEqual(len(one.stops()), 0)
