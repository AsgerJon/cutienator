"""
TestDrawn draws an SVG and shows it again. By hand: Charon leaves what works
on files to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from xml.etree import ElementTree

from cutienator.QtCore import QBuffer, QByteArray, QIODevice, QRect, QRectF
from cutienator.QtCore import QSize
from cutienator.QtGui import QColor, QGuiApplication, QImage, QPainter
from cutienator.QtSvg import QSvgGenerator, QSvgRenderer

from tests.in_folder import InFolder

SPACE = '{http://www.w3.org/2000/svg}'


class TestDrawn(InFolder):
  """QSvgGenerator, and QSvgRenderer on what it wrote."""

  @classmethod
  def setUpClass(cls) -> None:
    """Drawing needs an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def draw(self, one: QSvgGenerator) -> None:
    """Draws a blue half on it."""
    one.setSize(QSize(20, 10))
    one.setViewBox(QRect(0, 0, 20, 10))
    painter = QPainter()
    self.assertTrue(painter.begin(one))
    painter.fillRect(QRectF(0.0, 0.0, 10.0, 10.0), QColor(0, 0, 255))
    self.assertTrue(painter.end())

  def test_file(self) -> None:
    """Python reads it as XML, and Qt shows it."""
    one = QSvgGenerator()
    one.setFileName('a.svg')
    self.assertEqual(one.fileName(), 'a.svg')
    one.setTitle('Half')
    self.assertEqual(one.title(), 'Half')
    one.setDescription('blue')
    self.assertEqual(one.description(), 'blue')
    one.setResolution(72)
    self.assertEqual(one.resolution(), 72)
    self.draw(one)
    self.assertEqual(one.size(), QSize(20, 10))
    self.assertEqual(one.viewBox(), QRect(0, 0, 20, 10))
    self.assertEqual(one.viewBoxF(), QRectF(0.0, 0.0, 20.0, 10.0))
    root = ElementTree.fromstring(self.read('a.svg'))
    self.assertEqual(root.tag, SPACE + 'svg')
    self.assertEqual(root.get('viewBox'), '0 0 20 10')
    self.assertEqual(root.find(SPACE + 'title').text, 'Half')
    self.assertEqual(root.find(SPACE + 'desc').text, 'blue')
    shown = QSvgRenderer('a.svg')
    self.assertTrue(shown.isValid())
    self.assertEqual(shown.viewBox(), QRect(0, 0, 20, 10))
    image = QImage(20, 10, QImage.Format.Format_RGB32)
    image.fill(QColor(255, 255, 255))
    painter = QPainter(image)
    shown.render(painter)
    painter.end()
    self.assertEqual(image.pixelColor(4, 5), QColor(0, 0, 255))
    self.assertEqual(image.pixelColor(15, 5), QColor(255, 255, 255))

  def test_memory(self) -> None:
    """The same into a device, in the smaller language."""
    version = QSvgGenerator.SvgVersion.Svg11
    one, device = QSvgGenerator(version), QBuffer()
    self.assertEqual(one.svgVersion(), version)
    self.assertTrue(device.open(QIODevice.OpenModeFlag.WriteOnly))
    one.setOutputDevice(device)
    self.assertIs(one.outputDevice(), device)
    self.draw(one)
    self.assertIn(b'version="1.1"', bytes(device.data()))
    self.assertTrue(QSvgRenderer(QByteArray(device.data())).isValid())
