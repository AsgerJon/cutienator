"""
TestPaintedFurther paints with QCanvasPainter on a widget what is asked for
seldom, and looks at the dots; and it has a class of a program take all that
Qt calls. By hand: it needs a screen with OpenGL.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, Callable, Dict, List, Set, Tuple
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCanvasPainter import QCanvasLinearGradient
from cutienator.QtCanvasPainter import QCanvasPainter, QCanvasPainterWidget
from cutienator.QtCanvasPainter import QCanvasPath
from cutienator.QtCore import QCoreApplication, QEvent, QRectF, QSize
from cutienator.QtGui import QColor, QFont, QImage, QTransform
from cutienator.QtWidgets import QApplication, QWidget

from tests.kept_test import KeptTest

RED, BLUE = QColor(255, 0, 0), QColor(0, 0, 255)
WHITE, BLACK = QColor(255, 255, 255), QColor(0, 0, 0)


class Canvas(QCanvasPainterWidget):
  """A widget painted by a function, which notes what Qt calls."""

  def __init__(self, draw: Callable, before: Any = None) -> None:
    """Takes what paints it, and what paints before it."""
    super().__init__()
    self.draw, self.before, self.failed = draw, before, []
    self.seen, self.heard = [], []  # type: Any
    self.setFillColor(WHITE)
    self.resize(100, 100)

  def initializeResources(self, painter: QCanvasPainter) -> None:
    """The first of all."""
    super().initializeResources(painter)
    self.seen.append(('initializeResources', painter))

  def prePaint(self, painter: QCanvasPainter) -> None:
    """Before the widget itself is painted."""
    super().prePaint(painter)
    self.seen.append(('prePaint', painter))
    self.tried(self.before, painter)

  def paint(self, painter: QCanvasPainter) -> None:
    """Has the function paint."""
    super().paint(painter)
    self.seen.append(('paint', painter))
    painter.setFillStyle(RED)
    self.tried(self.draw, painter)

  def tried(self, draw: Any, painter: QCanvasPainter) -> None:
    """Has a function paint, and notes what goes wrong."""
    try:
      if draw is not None:
        draw(painter)
    except Exception as exception:
      self.failed.append(exception)

  def graphicsResourcesInvalidated(self) -> None:
    """The last of all."""
    super().graphicsResourcesInvalidated()
    self.seen.append(('graphicsResourcesInvalidated', None))

  def releaseResources(self) -> None:
    """Hands it on, which tells of it."""
    self.seen.append(('releaseResources', None))
    super().releaseResources()

  def event(self, event: QEvent) -> bool:
    """Notes those that a program sends."""
    said = super().event(event)
    if event.type() == QEvent.Type.User:
      self.heard.append(said)
    return said


class TestPaintedFurther(KeptTest):
  """QCanvasPainter and QCanvasPainterWidget."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    if 'QtCanvasPainter' not in Rituals.getInstalledParts():
      raise SkipTest('QtCanvasPainter is not installed here')
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def setUp(self) -> None:
    """There has to be a screen."""
    super().setUp()
    if self.app.platformName() == 'offscreen':
      self.skipTest('there is no screen to draw on')

  def shown(self, draw: Callable, before: Any = None) -> Canvas:
    """Gives a widget that has been painted."""
    one = Canvas(draw, before)
    one.show()
    self.until(lambda: 'paint' in dict(one.seen))
    return one

  def painted(self, draw: Callable, dots: Dict[Tuple[int, int], QColor],
              before: Any = None) -> QImage:
    """Has it painted, and compares some dots."""
    one = self.shown(draw, before)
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

  @staticmethod
  def dark(image: QImage, box: QRectF) -> Set[Tuple[int, int]]:
    """Gives the dots of a box that something was painted on."""
    ratio = image.width() / 100
    return {(x, y) for x in range(int(box.left()), int(box.right()))
            for y in range(int(box.top()), int(box.bottom()))
            if image.pixelColor(int(x * ratio), int(y * ratio)).green()
            < 160}

  def test_holes(self) -> None:
    """A path that goes the other way round cuts a hole."""
    way = QCanvasPainter.PathWinding

    def draw(one: QCanvasPainter) -> None:
      """A box in a box: the way round is said before each."""
      for number, (first, then) in enumerate((
          (lambda: None, lambda: one.setPathWinding(way.ClockWise)),
          (lambda: None, one.beginHoleSubPath),
          (one.beginHoleSubPath, one.beginSolidSubPath),
          (one.beginHoleSubPath,
           lambda: one.setPathWinding(way.CounterClockWise)),
          (lambda: None, lambda: None),
          (one.beginHoleSubPath, one.beginHoleSubPath))):
        #  What was said last holds for the paths that come after, too.
        one.save()
        one.beginPath()
        first()
        one.rect(16. * number, 0., 14., 14.)
        then()
        one.rect(16. * number + 4., 4., 6., 6.)
        one.fill()
        one.restore()

    self.painted(draw, {
        (1, 1): RED, (7, 7): WHITE, (17, 1): RED, (23, 7): WHITE,
        (39, 7): WHITE, (55, 7): WHITE, (71, 7): RED, (87, 7): RED})

  def test_rules(self) -> None:
    """What lies in two paths at once is filled, or left out."""
    rules, path = QCanvasPainter.FillRule, QCanvasPath()
    path.rect(50., 0., 20., 20.)
    path.rect(55., 5., 10., 10.)
    other = QCanvasPath()
    other.rect(75., 0., 20., 20.)
    other.rect(80., 5., 10., 10.)

    def draw(one: QCanvasPainter) -> None:
      """By the path in work, and by a path of its own."""
      for x, rule in ((0., rules.NonZero), (25., rules.EvenOdd)):
        one.beginPath()
        one.rect(x, 0., 20., 20.)
        one.rect(x + 5., 5., 10., 10.)
        one.fill(rule)
      one.fill(path, rules.NonZero)
      one.fill(other, rules.EvenOdd)
      one.fill(other, rules.EvenOdd, 1)

    self.painted(draw, {
        (10, 10): RED, (35, 10): WHITE, (27, 2): RED, (60, 10): RED,
        (85, 10): WHITE, (77, 2): RED})

  def test_parts(self) -> None:
    """An oval in a box, and a part of a path."""
    path, seen = QCanvasPath(), []
    path.rect(0., 60., 20., 20.)
    count = path.commandsSize()
    path.rect(30., 60., 20., 20.)
    path.rect(60., 60., 20., 20.)

    def draw(one: QCanvasPainter) -> None:
      """The oval, and the second of three boxes, twice."""
      one.beginPath()
      one.ellipse(QRectF(10., 10., 80., 40.))
      one.fill()
      one.beginPath()
      one.addPath(path, count, count)
      one.addPath(path, count, count, QTransform.fromTranslate(45., 20.))
      one.fill()
      seen.append(count)

    self.painted(draw, {
        (50, 30): RED, (12, 30): RED, (88, 30): RED, (12, 12): WHITE,
        (50, 8): WHITE, (10, 70): WHITE, (40, 70): RED, (70, 70): WHITE,
        (85, 90): RED})

  def test_laid_over(self) -> None:
    """How a color is laid over what is there."""
    how = QCanvasPainter.CompositeOperation

    def before(one: QCanvasPainter) -> None:
      """The left half of a canvas is red, the rest is clear."""
      canvases.append(one.createCanvas(QSize(60, 20)))
      canvas = canvases[-1]
      canvas.setFillColor(QColor(0, 0, 0, 0))
      kept[0].beginCanvasPainting(canvas)
      for number, kind in enumerate((
          how.SourceOver, how.SourceAtop, how.DestinationOut)):
        one.setGlobalCompositeOperation(how.SourceOver)
        one.setFillStyle(RED)
        one.fillRect(20. * number, 0., 10., 10.)
        one.setGlobalCompositeOperation(kind)
        one.setFillStyle(BLUE)
        one.fillRect(20. * number + 5., 0., 10., 10.)
      one.setGlobalCompositeOperation(how.SourceOver)
      kept[0].endCanvasPainting()

    def draw(one: QCanvasPainter) -> None:
      """The canvas on white."""
      one.drawImage(one.addImage(canvases[-1]), 0., 0.)

    canvases, kept = [], []  # type: Any
    one = Canvas(draw, before)
    kept.append(one)
    one.show()
    self.until(lambda: 'paint' in dict(one.seen))
    image = one.grabFramebuffer()
    self.assertEqual(one.failed, [])
    ratio, found = image.width() / 100, []
    for x in (2, 7, 12, 22, 27, 32, 42, 47, 52):
      found.append(image.pixelColor(int(x * ratio), int(5 * ratio)).name())
    red, blue, white = RED.name(), BLUE.name(), WHITE.name()
    self.assertEqual(found, [
        red, blue, blue, red, blue, white, red, white, white])
    one.close()

  def test_colors_changed(self) -> None:
    """Darker, paler and with less color, all that comes after."""

    def draw(one: QCanvasPainter) -> None:
      """One box each, as it is and changed."""
      for y, name in ((0., 'Brightness'), (30., 'Contrast'),
                      (60., 'Saturation')):
        for number, value in enumerate((1., .5, 0.)):
          one.save()
          getattr(one, 'setGlobal%s' % name)(value)
          one.setFillStyle(QColor(200, 100, 0))
          one.fillRect(30. * number, y, 20., 20.)
          one.restore()

    #  Reckoned as Qt's shader does (qcpainter.frag): the first takes away
    #  from each, the second brings each nearer to the middle, the third
    #  nearer to the gray the eye takes the color for.
    plain = QColor(200, 100, 0)
    self.painted(draw, {
        (10, 10): plain, (40, 10): QColor(72, 0, 0), (70, 10): BLACK,
        (10, 40): plain, (40, 40): QColor(164, 114, 64),
        (70, 40): QColor(128, 128, 128),
        (10, 70): plain, (40, 70): QColor(159, 109, 59),
        (70, 70): QColor(118, 118, 118)})

  def test_soft(self) -> None:
    """The edge of what is painted is as soft as it is told to be."""

    def draw(one: QCanvasPainter) -> None:
      """The same round, hard and soft."""
      for x, soft in ((25., 1.), (75., 10.)):
        one.setAntialias(soft)
        one.beginPath()
        one.circle(x, 25., 15.)
        one.fill()

    image = self.painted(draw, {(25, 25): RED, (75, 25): RED})
    ratio, between = image.width() / 100, []
    for left in (0, 50):
      between.append(sum(
          1 for x in range(left, left + 50) for y in range(50)
          if 20 < image.pixelColor(
              int(x * ratio), int(y * ratio)).green() < 235))
    self.assertGreater(between[1], 2 * between[0])

  def test_lines_of_words(self) -> None:
    """Words too long for a box go on below, as far as they are told."""
    modes = QCanvasPainter.WrapMode

    def words(mode: Any, height: float) -> Callable:
      """Gives what writes so."""

      def draw(one: QCanvasPainter) -> None:
        """Four words in a narrow box."""
        font = QFont()
        font.setPixelSize(12)
        one.setFont(font)
        one.setFillStyle(BLACK)
        one.setTextBaseline(QCanvasPainter.TextBaseline.Top)
        one.setTextWrapMode(mode)
        one.setTextLineHeight(height)
        one.fillText('HH HH HH HH', QRectF(2., 2., 40., 90.))
        boxes.append(one.textBoundingBox(
            'HH HH HH HH', QRectF(2., 2., 40., 90.)))

      return draw

    boxes, lowest, sizes = [], [], []  # type: Any
    for mode, height in ((modes.NoWrap, 0.), (modes.Wrap, 0.),
                         (modes.Wrap, 10.)):
      image = self.painted(words(mode, height), {})
      dots = self.dark(image, QRectF(0., 0., 100., 100.))
      self.assertTrue(dots)
      lowest.append(max(y for _, y in dots))
      sizes.append((boxes[-1].width(), boxes[-1].height()))
      self.assertEqual(boxes[-1].x(), 2.)
    self.assertGreater(lowest[1], lowest[0] + 5)
    self.assertGreater(lowest[2], lowest[1] + 5)
    #  The box that is reckoned grows as what is painted does.
    self.assertGreater(sizes[0][0], 40.)
    self.assertLessEqual(sizes[1][0], 40.)
    self.assertGreater(sizes[1][1], 1.5 * sizes[0][1])
    self.assertGreater(sizes[2][1], sizes[1][1] + 5)

  def test_ways_of_words(self) -> None:
    """Where words begin depends on the way they are read."""
    ways, places = QCanvasPainter.TextDirection, []
    aligns = QCanvasPainter.TextAlign

    def words(way: Any, soft: float) -> Callable:
      """Gives what writes so."""

      def draw(one: QCanvasPainter) -> None:
        """From the middle on."""
        font = QFont()
        font.setPixelSize(20)
        one.setFont(font)
        one.setFillStyle(BLACK)
        one.setTextAlign(aligns.Start)
        one.setTextDirection(way)
        one.setTextAntialias(soft)
        one.fillText('HH', 50., 50.)

      return draw

    counts = []  # type: List[int]
    whole = QRectF(0., 0., 100., 100.)
    for way, soft in ((ways.LeftToRight, 1.), (ways.RightToLeft, 1.)):
      image = self.painted(words(way, soft), {})
      dots = self.dark(image, whole)
      self.assertTrue(dots)
      places.append(sum(x for x, _ in dots) / len(dots))
    self.assertGreater(places[0], 50.)
    self.assertLess(places[1], 50.)
    for soft in (1., 6.):
      image = self.painted(words(ways.LeftToRight, soft), {})
      ratio = image.width() / 100
      counts.append(sum(
          1 for x in range(100) for y in range(100)
          if 30 < image.pixelColor(
              int(x * ratio), int(y * ratio)).green() < 225))
    self.assertGreater(counts[1], counts[0])

  def test_images_let_go(self) -> None:
    """An image that is removed is gone as the next frame begins, and so
    is that of a gradient nobody uses once the painter cleans up."""
    picture, counts = QImage(4, 4, QImage.Format.Format_RGBA8888), []
    picture.fill(RED)
    kept = []  # type: List[Any]

    def draw(one: QCanvasPainter) -> None:
      """Something else in each of the first frames."""
      counts.append(one.activeImageCount())
      if len(counts) == 1:
        kept.append(one.addImage(picture))
        #  Of more than two colors Qt makes an image.
        colors = QCanvasLinearGradient(0., 0., 0., 40.)
        for place, color in ((0., RED), (.5, BLUE), (1., WHITE)):
          colors.setColorAt(place, color)
        one.setFillStyle(colors)
        one.fillRect(0., 0., 40., 40.)
      elif len(counts) == 2:
        one.removeImage(kept[0])
      elif len(counts) == 3:
        one.cleanupResources()

    one = self.shown(draw)
    for number in range(2, 5):
      one.update()
      self.until(lambda: len(counts) >= number)
    self.assertEqual(one.failed, [])
    self.assertEqual(counts[:4], [0, 2, 1, 0])
    one.close()

  def test_steps(self) -> None:
    """What Qt calls comes in its order, and in the end the last."""
    one = self.shown(lambda painter: None)
    names = [name for name, _ in one.seen]
    self.assertEqual(names[:3], ['initializeResources', 'prePaint', 'paint'])
    self.assertEqual(names.count('initializeResources'), 1)
    self.assertEqual({type(painter) for _, painter in one.seen},
                     {QCanvasPainter})
    self.assertEqual(one.failed, [])
    self.assertTrue(
        QCoreApplication.sendEvent(one, QEvent(QEvent.Type.User)))
    self.assertEqual(one.heard, [True])
    count = len(one.seen)
    one.update()
    self.until(lambda: len(one.seen) > count)
    self.assertNotIn('initializeResources',
                     [name for name, _ in one.seen[count:]])
    #  In another window all begins anew.
    self.assertNotIn('releaseResources', dict(one.seen))
    del one.seen[:]
    other = QWidget()
    one.setParent(other)
    other.show()
    one.show()
    self.until(lambda: 'paint' in dict(one.seen))
    names = [name for name, _ in one.seen]
    #  It may be told to let go more than once on its way.
    last = len(names) - 1 - names[::-1].index('releaseResources')
    self.assertEqual(names[last:last + 5], [
        'releaseResources', 'graphicsResourcesInvalidated',
        'initializeResources', 'prePaint', 'paint'])
    other.close()
