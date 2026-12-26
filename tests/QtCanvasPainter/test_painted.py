"""
TestPainted paints with QCanvasPainter on a widget and looks at the dots. By
hand: it needs a screen with OpenGL, and Charon leaves what draws to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
import sys
from typing import Any, Callable, Dict, List, Tuple

from cutienator.QtCanvasPainter import QCanvasLinearGradient, QCanvasPainter
from cutienator.QtCanvasPainter import QCanvasPainterWidget, QCanvasPath
from cutienator.QtCore import QPointF, QRectF
from cutienator.QtGui import QColor, QFont, QImage, QPainterPath, QTransform
from cutienator.QtWidgets import QApplication

from tests.kept_test import KeptTest

RED, GREEN, BLUE = QColor(255, 0, 0), QColor(0, 255, 0), QColor(0, 0, 255)
WHITE = QColor(255, 255, 255)


class Canvas(QCanvasPainterWidget):
  """A widget painted by a function."""

  def __init__(self, draw: Callable) -> None:
    """Takes the function."""
    super().__init__()
    self.draw, self.count, self.failed = draw, 0, []
    self.setFillColor(WHITE)
    self.resize(100, 100)

  def paint(self, painter: QCanvasPainter) -> None:
    """Has the function paint."""
    try:
      painter.setFillStyle(RED)
      painter.setStrokeStyle(BLUE)
      self.draw(painter)
    except Exception as exception:
      self.failed.append(exception)
    self.count += 1


class TestPainted(KeptTest):
  """The functions of QCanvasPainter, by what they leave."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def painted(self, draw: Callable, dots: Dict[Tuple[int, int], QColor]
              ) -> QImage:
    """Has it painted, and compares some dots."""
    if self.app.platformName() == 'offscreen':
      self.skipTest('there is no screen to draw on')
    one = Canvas(draw)
    one.show()
    self.until(lambda: one.count)
    image = one.grabFramebuffer()
    self.assertEqual(one.failed, [])
    ratio = image.width() / 100
    for (x, y), wanted in dots.items():
      given = image.pixelColor(int(x * ratio), int(y * ratio))
      for name in ('red', 'green', 'blue'):
        self.assertAlmostEqual(
            getattr(given, name)(), getattr(wanted, name)(), delta=6,
            msg='%s at %d, %d: %s' % (name, x, y, given.name()))
    one.close()
    return image

  def test_rectangles(self) -> None:
    """Filled, stroked and cleared, by numbers and by a QRectF."""

    def draw(one: QCanvasPainter) -> None:
      """Two filled, one hole, one stroked."""
      one.fillRect(10., 10., 30., 30.)
      one.fillRect(QRectF(60., 10., 30., 30.))
      one.clearRect(20., 20., 10., 10.)
      one.clearRect(QRectF(70., 20., 10., 10.))
      one.setLineWidth(4.)
      one.setLineJoin(QCanvasPainter.LineJoin.Miter)
      one.strokeRect(10., 60., 30., 30.)
      one.strokeRect(QRectF(60., 60., 30., 30.))

    self.painted(draw, {
        (13, 13): RED, (63, 13): RED, (5, 5): WHITE, (10, 75): BLUE,
        (60, 75): BLUE, (25, 75): WHITE, (75, 75): WHITE})

  def test_paths(self) -> None:
    """Lines and curves, by numbers and by points."""

    def draw(one: QCanvasPainter) -> None:
      """A triangle twice, a bulge, a round and an oval."""
      for shift in (0., 50.):
        one.beginPath()
        if shift:
          one.moveTo(QPointF(60., 10.))
          one.lineTo(QPointF(90., 10.))
          one.lineTo(QPointF(60., 40.))
        else:
          one.moveTo(10., 10.)
          one.lineTo(40., 10.)
          one.lineTo(10., 40.)
        one.closePath()
        one.fill()
      one.setFillStyle(GREEN)
      one.beginPath()
      one.moveTo(10., 60.)
      one.quadraticCurveTo(25., 40., 40., 60.)
      one.quadraticCurveTo(QPointF(25., 80.), QPointF(10., 60.))
      one.fill()
      one.beginPath()
      one.moveTo(60., 60.)
      one.bezierCurveTo(60., 45., 90., 45., 90., 60.)
      one.bezierCurveTo(QPointF(90., 75.), QPointF(60., 75.),
                        QPointF(60., 60.))
      one.fill()
      one.setFillStyle(BLUE)
      one.beginPath()
      one.circle(15., 88., 6.)
      one.circle(QPointF(35., 88.), 6.)
      one.ellipse(60., 88., 8., 4.)
      one.ellipse(QPointF(80., 88.), 8., 4.)
      one.fill()

    self.painted(draw, {
        (15, 15): RED, (65, 15): RED, (38, 38): WHITE, (88, 38): WHITE,
        (25, 60): GREEN, (75, 60): GREEN, (15, 88): BLUE, (35, 88): BLUE,
        (60, 88): BLUE, (80, 88): BLUE, (60, 95): WHITE})

  def test_arcs_and_round_corners(self) -> None:
    """Half a round, and corners cut off."""
    way = QCanvasPainter.PathWinding.ClockWise

    def draw(one: QCanvasPainter) -> None:
      """The lower half of two rounds, four boxes, a corner."""
      one.beginPath()
      one.arc(25., 20., 15., 0., math.pi, way)
      one.fill()
      one.beginPath()
      one.arc(QPointF(75., 20.), 15., 0., math.pi, way)
      one.fill()
      one.setFillStyle(GREEN)
      one.beginPath()
      one.roundRect(5., 45., 20., 20., 9.)
      one.roundRect(QRectF(30., 45., 20., 20.), 9.)
      one.roundRect(55., 45., 20., 20., 0., 9., 9., 9.)
      one.roundRect(QRectF(78., 45., 20., 20.), 0., 9., 9., 9.)
      one.fill()
      one.setLineWidth(4.)
      one.beginPath()
      one.moveTo(10., 90.)
      one.arcTo(40., 90., 40., 70., 5.)
      one.arcTo(QPointF(40., 70.), QPointF(60., 70.), 5.)
      one.lineTo(80., 70.)
      one.stroke()

    self.painted(draw, {
        (25, 25): RED, (25, 12): WHITE, (75, 25): RED, (75, 12): WHITE,
        (15, 55): GREEN, (6, 46): WHITE, (40, 55): GREEN, (31, 46): WHITE,
        (57, 47): GREEN, (80, 47): GREEN, (96, 46): WHITE, (20, 90): BLUE,
        (40, 80): BLUE, (70, 70): BLUE})

  def test_moved(self) -> None:
    """The place, the size and the turn, kept and taken back."""
    seen = []  # type: List[QTransform]

    def draw(one: QCanvasPainter) -> None:
      """The same box, moved each time."""
      one.save()
      one.translate(10., 10.)
      one.translate(QPointF(10., 0.))
      seen.append(one.getTransform())
      one.fillRect(0., 0., 10., 10.)
      one.restore()
      one.save()
      one.setFillStyle(GREEN)
      one.scale(2.)
      one.scale(2., 1.)
      one.fillRect(10., 5., 10., 5.)
      one.resetTransform()
      seen.append(one.getTransform())
      one.restore()
      one.save()
      one.setFillStyle(BLUE)
      one.translate(30., 60.)
      one.rotate(math.pi / 2)
      one.fillRect(0., 0., 30., 10.)
      one.restore()
      one.save()
      one.setTransform(QTransform.fromTranslate(60., 60.))
      one.transform(QTransform.fromScale(2., 2.))
      one.fillRect(0., 0., 10., 10.)
      one.restore()
      one.save()
      one.setClipRect(QRectF(90., 0., 5., 100.))
      one.fillRect(85., 40., 15., 10.)
      one.setClipRect(0., 0., 100., 100.)
      one.resetClipping()
      one.restore()
      one.skew(0., 0.)

    self.painted(draw, {
        (25, 15): RED, (12, 15): WHITE, (60, 15): GREEN, (25, 75): BLUE,
        (35, 65): WHITE, (70, 70): RED, (92, 45): RED, (87, 45): WHITE})
    #  It is painted once more for the image.
    self.assertEqual(seen[:2], [
        QTransform.fromTranslate(20., 10.), QTransform()])

  def test_paths_kept(self) -> None:
    """A QCanvasPath and a QPainterPath, whole and in part."""
    path, other = QCanvasPath(), QPainterPath()
    path.rect(0., 0., 20., 20.)
    other.addRect(QRectF(40., 0., 20., 20.))

    def draw(one: QCanvasPainter) -> None:
      """Filled, stroked, added to another."""
      one.fill(path)
      one.setLineWidth(2.)
      one.stroke(path)
      one.setFillStyle(GREEN)
      one.beginPath()
      one.addPath(other)
      one.addPath(path, QTransform.fromTranslate(70., 0.))
      one.fill()
      one.setFillStyle(BLUE)
      one.setFillRule(QCanvasPainter.FillRule.EvenOdd)
      one.beginPath()
      one.rect(10., 50., 40., 40.)
      one.rect(QRectF(20., 60., 20., 20.))
      one.fill()

    self.painted(draw, {
        (10, 10): RED, (50, 10): GREEN, (80, 10): GREEN, (30, 10): WHITE,
        (15, 70): BLUE, (30, 70): WHITE})

  def test_pictures(self) -> None:
    """An image, whole, another size, and a part of it."""
    picture = QImage(20, 10, QImage.Format.Format_RGBA8888_Premultiplied)
    picture.fill(GREEN)
    for x in range(10):
      for y in range(10):
        picture.setPixelColor(x, y, BLUE)
    counts = []  # type: List[int]

    def draw(one: QCanvasPainter) -> None:
      """Four times."""
      image = one.addImage(picture)
      counts.append(one.activeImageCount())
      counts.append(image.sizeInBytes())
      #  In thousands of bytes.
      counts.append(one.activeImageMemoryUsage())
      one.drawImage(image, 0., 0.)
      one.drawImage(image, 40., 0., 40., 20.)
      one.drawImage(image, QRectF(0., 40., 40., 20.))
      one.drawImage(image, QRectF(12., 2., 6., 6.),
                    QRectF(60., 40., 20., 20.))

    self.painted(draw, {
        (5, 5): BLUE, (15, 5): GREEN, (50, 10): BLUE, (70, 10): GREEN,
        (10, 50): BLUE, (30, 50): GREEN, (70, 50): GREEN})
    self.assertEqual(counts[:3], [1, 800, 0])

  def test_looks(self) -> None:
    """Half seen through, a gradient, the ends of a line."""
    gradient = QCanvasLinearGradient(0., 0., 100., 0.)
    gradient.setStartColor(RED)
    gradient.setEndColor(BLUE)

    def draw(one: QCanvasPainter) -> None:
      """Each once."""
      one.save()
      one.setGlobalAlpha(.5)
      one.fillRect(0., 0., 20., 20.)
      one.restore()
      one.setFillStyle(gradient)
      one.fillRect(0., 30., 100., 20.)
      one.setLineWidth(10.)
      for y, cap in ((65., QCanvasPainter.LineCap.Butt),
                     (85., QCanvasPainter.LineCap.Square)):
        one.setLineCap(cap)
        one.setMiterLimit(5.)
        one.beginPath()
        one.moveTo(30., y)
        one.lineTo(70., y)
        one.stroke()

    image = self.painted(draw, {
        (10, 10): QColor(255, 128, 128), (50, 65): BLUE, (27, 65): WHITE,
        (27, 85): BLUE, (50, 25): WHITE})
    near, far = (image.pixelColor(at * image.width() // 100,
                                  40 * image.width() // 100)
                 for at in (5, 95))
    self.assertGreater(near.red(), 200)
    self.assertGreater(far.blue(), 200)

  def test_words(self) -> None:
    """Text leaves dots inside of the box it is said to take."""
    boxes = []  # type: List[QRectF]

    def draw(one: QCanvasPainter) -> None:
      """Two lines."""
      font = QFont()
      font.setPixelSize(20)
      one.setFont(font)
      one.setTextAlign(QCanvasPainter.TextAlign.Left)
      one.setTextBaseline(QCanvasPainter.TextBaseline.Top)
      boxes.append(one.textBoundingBox('HHH', 10., 10.))
      boxes.append(one.textBoundingBox('HHH', QPointF(10., 10.)))
      boxes.append(one.textBoundingBox('HHH', QRectF(10., 10., 80., 40.)))
      one.fillText('HHH', 10., 10.)
      one.fillText('HHH', QPointF(10., 50.))

    image = self.painted(draw, {(2, 2): WHITE, (95, 95): WHITE})
    self.assertEqual(boxes[0], boxes[1])
    self.assertGreater(boxes[2].width(), 0.)
    ratio, seen = image.width() / 100, set()
    for x in range(image.width()):
      for y in range(int(45 * ratio)):
        if image.pixelColor(x, y).green() < 100:
          seen.add((x / ratio, y / ratio))
    self.assertGreater(len(seen), 20)
    box = boxes[0].adjusted(-2., -2., 2., 2.)
    self.assertTrue(all(box.contains(QPointF(x, y)) for x, y in seen))
