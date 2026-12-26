"""
TestAskedAsQtDoes asks a QSvgGenerator what a painter asks of what it paints
on, the way it goes for one Qt made itself. By hand: it writes a file, or
into memory as here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from unittest import SkipTest

from cutienator.QtCore import QBuffer, QIODevice, QRect, QSize
from cutienator.QtGui import QColor, QFont, QGuiApplication, QPaintDevice
from cutienator.QtGui import QPaintEngine, QPainter
from cutienator.occult import Rituals

from tests.asked_through_cpp import AskedThroughCpp
from tests.called_by_name import asQts

if 'QtSvg' not in Rituals.getInstalledParts():
  raise SkipTest('QtSvg is not installed here')

from cutienator.QtSvg import QSvgGenerator

ASK = QPaintDevice.PaintDeviceMetric


class TestAskedAsQtDoes(AskedThroughCpp):
  """QSvgGenerator."""

  @classmethod
  def setUpClass(cls) -> None:
    """A painter has a font, which needs an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_measured(self) -> None:
    """How large it is, in dots and in millimetres."""
    one = QSvgGenerator()
    one.setSize(QSize(100, 50))
    one.setResolution(127)
    with asQts(one):
      self.assertEqual(
          [one.metric(each) for each in (
              ASK.PdmWidth, ASK.PdmHeight, ASK.PdmWidthMM, ASK.PdmHeightMM,
              ASK.PdmDepth, ASK.PdmDpiX, ASK.PdmPhysicalDpiY)],
          [100, 50, 20, 10, 32, 127, 127])
      self.assertEqual(one.paintEngine().type(), QPaintEngine.Type.SVG)
    self.asked(QSvgGenerator, 'metric', ASK.PdmHeight, answer=77)

  def test_painted(self) -> None:
    """A painter writes into it, and has letters that keep their shape."""
    held, one = QBuffer(), QSvgGenerator()
    self.assertTrue(held.open(QIODevice.OpenModeFlag.WriteOnly))
    one.setOutputDevice(held)
    one.setSize(QSize(100, 50))
    with asQts(one):
      painter = QPainter(one)
      hint = QFont.HintingPreference
      font = QFont('Serif')
      font.setHintingPreference(hint.PreferDefaultHinting)
      painter.setFont(font)
      self.assertEqual(
          painter.font().hintingPreference(), hint.PreferDefaultHinting)
      one.initPainter(painter)
      self.assertEqual(
          painter.font().hintingPreference(), hint.PreferNoHinting)
      painter.fillRect(QRect(1, 2, 30, 40), QColor('#123456'))
      self.asked(QSvgGenerator, 'initPainter', painter)
      painter.end()
    self.assertIn(b'fill="#123456"', bytes(held.data()))
    self.assertIn(b'</svg>', bytes(held.data()))

  def test_engine_of_a_program(self) -> None:
    """A program may hand over the engine of another one."""
    other = QSvgGenerator()
    self.asked(QSvgGenerator, 'paintEngine', answer=other.paintEngine())
