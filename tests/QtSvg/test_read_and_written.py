"""
TestReadAndWritten reads pictures of SVG out of files, texts and readers of
XML, and has a program take what Qt asks of the one that writes them. By
hand: Charon leaves what works on files to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import Any, List

from cutienator.QtCore import QByteArray, QRect, QSize, QXmlStreamReader
from cutienator.QtGui import QColor, QImage, QPaintDevice, QPaintEngine
from cutienator.QtGui import QPainter, QPen
from cutienator.QtSvg import Option, QSvgGenerator, QSvgRenderer
from cutienator.QtWidgets import QApplication
from cutienator.occult import Rituals

from tests.in_folder import InFolder

RED = b"""<svg xmlns="http://www.w3.org/2000/svg" width="40" height="20">
<rect id="needle" x="0" y="0" width="20" height="20" fill="#ff0000"/></svg>
"""
MOVED = b"""<svg xmlns="http://www.w3.org/2000/svg" width="40" height="20">
<rect x="0" y="0" width="20" height="20" fill="#ff0000">
<animateColor attributeName="fill" from="#ff0000" to="#0000ff" dur="3s"/>
</rect></svg>"""


class Writing(QSvgGenerator):
  """One that notes what Qt asks of it."""

  taken = []  # type: List[str]

  def paintEngine(self) -> Any:
    """Notes it, and hands it on."""
    self.taken.append('paintEngine')
    return super().paintEngine()

  def metric(self, which: QPaintDevice.PaintDeviceMetric) -> int:
    """Notes it, and hands it on."""
    self.taken.append('metric')
    return super().metric(which)

  def initPainter(self, painter: QPainter) -> None:
    """Hands it on, and has a program begin with a red pen."""
    self.taken.append('initPainter')
    super().initPainter(painter)
    painter.setPen(QPen(QColor('red')))


class TestReadAndWritten(InFolder):
  """QSvgRenderer, QSvgGenerator and QSvgWidget."""

  @classmethod
  def setUpClass(cls) -> None:
    """Words in a picture need the fonts of an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def assertRead(self, one: QSvgRenderer) -> None:
    """The picture is the red one."""
    self.assertTrue(one.isValid())
    self.assertEqual(one.defaultSize(), QSize(40, 20))
    self.assertTrue(one.elementExists('needle'))
    out = QImage(40, 20, QImage.Format.Format_RGB32)
    out.fill(QColor('white'))
    painter = QPainter(out)
    one.render(painter)
    painter.end()
    self.assertEqual(out.pixelColor(5, 5), QColor('red'))
    self.assertEqual(out.pixelColor(30, 5), QColor('white'))

  def test_read(self) -> None:
    """Out of a file, and out of a reader of XML."""
    self.write('a.svg', RED)
    self.write('b.svg', b'hay')
    self.assertRead(QSvgRenderer(QXmlStreamReader(QByteArray(RED))))
    one = QSvgRenderer()
    self.assertFalse(one.isValid())
    self.assertTrue(one.load('a.svg'))
    self.assertRead(one)
    self.assertFalse(one.load('none.svg'))
    self.assertFalse(one.load('b.svg'))
    self.assertFalse(one.isValid())
    self.assertTrue(one.load(QXmlStreamReader(QByteArray(RED))))
    self.assertRead(one)

  def test_moved(self) -> None:
    """How long a picture moves, in thousandths of a second."""
    one = QSvgRenderer(QByteArray(MOVED))
    self.assertTrue(one.animated())
    self.assertEqual(one.animationDuration(), 3000)
    still = QSvgRenderer(QByteArray(RED))
    self.assertFalse(still.animated())
    self.assertEqual(still.animationDuration(), 0)

  def test_options(self) -> None:
    """What of SVG is read, of one and of all that are made later."""
    kinds, none = Option, Option(0)
    self.addCleanup(QSvgRenderer.setDefaultOptions, none)
    one = QSvgRenderer()
    for wanted in (kinds.Tiny12FeaturesOnly, kinds.DisableSMILAnimations):
      one.setOptions(wanted)
      self.assertEqual(one.options(), wanted)
      QSvgRenderer.setDefaultOptions(wanted)
      self.assertEqual(QSvgRenderer().options(), wanted)
    QSvgRenderer.setDefaultOptions(none)
    self.assertEqual(QSvgRenderer().options(), none)
    one.load(QByteArray(MOVED))
    self.assertFalse(one.animated())
    one.setOptions(none)
    one.load(QByteArray(MOVED))
    self.assertTrue(one.animated())

  def test_written(self) -> None:
    """A program that takes what Qt asks begins with its own pen."""
    one = Writing()
    one.setFileName('c.svg')
    one.setSize(QSize(40, 20))
    one.setViewBox(QRect(0, 0, 40, 20))
    one.setResolution(77)
    names = QPaintDevice.PaintDeviceMetric
    self.assertEqual((one.metric(names.PdmWidth), one.metric(
        names.PdmHeight), one.metric(names.PdmDpiX)), (40, 20, 77))
    del one.taken[:]
    self.assertEqual((one.width(), one.logicalDpiX()), (40, 77))
    self.assertIn('metric', one.taken)
    self.assertEqual(one.paintEngine().type(), QPaintEngine.Type.SVG)
    del one.taken[:]
    painter = QPainter(one)
    painter.drawRect(1, 2, 30, 10)
    painter.end()
    self.assertLessEqual({'paintEngine', 'initPainter'}, {*one.taken})
    data = self.read('c.svg')
    self.assertIn(b'<svg', data)
    self.assertIn(b'#ff0000', data)

  def test_in_a_widget(self) -> None:
    """The widget that shows one."""
    if 'QtSvgWidgets' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtSvgWidgets is not installed')
    from cutienator.QtSvgWidgets import QSvgWidget
    self.write('a.svg', RED)
    one, kind = QSvgWidget(), Option.Tiny12FeaturesOnly
    one.setOptions(kind)
    self.assertEqual(one.options(), kind)
    self.assertEqual(one.renderer().options(), kind)
    one.load('a.svg')
    self.assertRead(one.renderer())
    self.assertEqual(one.sizeHint(), QSize(40, 20))
    one.resize(40, 20)
    self.assertEqual(
        one.grab().toImage().pixelColor(5, 5), QColor('red'))
