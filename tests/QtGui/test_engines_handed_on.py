"""
TestEnginesHandedOn has a program hand on to Qt what its paint engine is
told, and to the engine of another picture; and asks a piece of text, a
device and a PDF of a program what Qt's own say. By hand: Charon makes no
class of a program, and what an engine is told is lent for a call alone.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import math
import re
import sys
from typing import Any, Callable, List, Optional

from cutienator.QtCore import QBuffer, QIODevice, QMarginsF, QPoint, QPointF
from cutienator.QtCore import QRect, QRectF, QSizeF, QVariant
from cutienator.QtGui import QBackingStore, QBrush, QColor, QFont
from cutienator.QtGui import QFontMetricsF, QGuiApplication, QImage
from cutienator.QtGui import QPageLayout, QPageRanges, QPageSize
from cutienator.QtGui import QPaintDevice, QPaintEngine, QPainter
from cutienator.QtGui import QPainterPath, QPdfWriter, QPen, QPicture
from cutienator.QtGui import QPixmap, QTextDocument, QTextItem, QWindow

from tests.kept_test import KeptTest

RED, BLUE = QColor(255, 0, 0), QColor(0, 0, 255)
WHITE = QColor(255, 255, 255)
METRIC = QPaintDevice.PaintDeviceMetric


class Handing(QPaintEngine):
  """Notes what it is told, and hands on what Qt has an answer to."""

  def __init__(self) -> None:
    """It says that it can do all there is, so Qt asks it for all."""
    super().__init__(QPaintEngine.PaintEngineFeature.AllFeatures)
    self.taken, self.other, self.onItem = [], None, None  # type: Any

  def begin(self, device: Optional[QPaintDevice]) -> bool:
    """Begins."""
    return True

  def end(self) -> bool:
    """Ends."""
    return True

  def type(self) -> QPaintEngine.Type:
    """One of a program."""
    return QPaintEngine.Type.User

  def updateState(self, state: Any) -> None:
    """Tells the other engine, where there is one."""
    if self.other is not None:
      self.other.updateState(state)

  def drawPixmap(self, rect: QRectF, picture: QPixmap, part: QRectF) -> None:
    """Notes it."""
    self.taken.append(('drawPixmap', rect, part))

  def drawPath(self, path: QPainterPath) -> None:
    """Hands it on."""
    self.taken.append(('drawPath', path.boundingRect()))
    super().drawPath(path)

  def drawEllipse(self, rect: Any) -> None:
    """Hands it on."""
    self.taken.append(('drawEllipse', rect))
    super().drawEllipse(rect)

  def drawTiledPixmap(self, rect: QRectF, picture: QPixmap,
                      at: QPointF) -> None:
    """Hands it on."""
    self.taken.append(('drawTiledPixmap', rect, at))
    super().drawTiledPixmap(rect, picture, at)

  def drawImage(self, rect: QRectF, image: QImage, part: QRectF,
                flags: Any = None) -> None:
    """Hands it on."""
    self.taken.append(('drawImage', rect, part))
    super().drawImage(rect, image, part)

  def drawTextItem(self, at: QPointF, item: QTextItem) -> None:
    """Tells the other engine, or hands it on."""
    self.taken.append(('drawTextItem', item.text()))
    if self.onItem is not None:
      self.onItem(item)
    if self.other is not None:
      self.other.drawTextItem(at, item)
    else:
      super().drawTextItem(at, item)


class Paper(QPaintDevice):
  """What the engine of the program draws on."""

  def __init__(self) -> None:
    """It has one."""
    super().__init__()
    self.engine, self.asked = Handing(), []  # type: Any

  def paintEngine(self) -> QPaintEngine:
    """Gives it."""
    return self.engine

  def devType(self) -> int:
    """Hands it on."""
    self.asked.append('devType')
    return super().devType()

  def metric(self, which: QPaintDevice.PaintDeviceMetric) -> int:
    """How large it is; all else is handed on."""
    self.asked.append(which)
    known = {METRIC.PdmWidth: 200, METRIC.PdmHeight: 100}
    return known[which] if which in known else super().metric(which)


class Pages(QPdfWriter):
  """Hands on what a PDF is told."""

  taken = []  # type: List[Any]

  def newPage(self) -> bool:
    """Hands it on."""
    self.taken.append('newPage')
    return super().newPage()

  def paintEngine(self) -> Optional[QPaintEngine]:
    """Hands it on."""
    self.taken.append('paintEngine')
    return super().paintEngine()

  def metric(self, which: QPaintDevice.PaintDeviceMetric) -> int:
    """Hands it on."""
    self.taken.append(which)
    return super().metric(which)

  def setPageLayout(self, layout: QPageLayout) -> bool:
    """Hands it on."""
    self.taken.append('setPageLayout')
    return super().setPageLayout(layout)

  def setPageSize(self, size: QPageSize) -> bool:
    """Hands it on."""
    self.taken.append('setPageSize')
    return super().setPageSize(size)

  def setPageOrientation(self, way: QPageLayout.Orientation) -> bool:
    """Hands it on."""
    self.taken.append('setPageOrientation')
    return super().setPageOrientation(way)

  def setPageMargins(self, margins: QMarginsF, unit: Any) -> bool:
    """Hands it on."""
    self.taken.append('setPageMargins')
    return super().setPageMargins(margins, unit)

  def setPageRanges(self, ranges: QPageRanges) -> None:
    """Hands it on."""
    self.taken.append('setPageRanges')
    super().setPageRanges(ranges)


class Drawn(QPicture):
  """Hands on what a picture is told."""

  taken = []  # type: List[int]

  def setData(self, data: bytes) -> None:
    """Hands it on."""
    self.taken.append(len(data))
    super().setData(data)


class TestEnginesHandedOn(KeptTest):
  """QPaintEngine, QTextItem, QPainter, QPaintDevice, QPagedPaintDevice,
  QPdfWriter, QPicture and QTextDocument."""

  @classmethod
  def setUpClass(cls) -> None:
    """Pictures and fonts need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  @staticmethod
  def drawn(draw: Callable[[QPainter], Any]) -> QImage:
    """Gives a white picture on which something is drawn."""
    image = QImage(120, 60, QImage.Format.Format_RGB32)
    image.fill(WHITE)
    painter = QPainter(image)
    draw(painter)
    painter.end()
    return image

  @staticmethod
  def tile() -> QPixmap:
    """Gives a small picture: its left half is red, its right one blue."""
    one = QPixmap(8, 6)
    one.fill(RED)
    painter = QPainter(one)
    painter.fillRect(4, 0, 4, 6, BLUE)
    painter.end()
    return one

  def test_engine_of_qt(self) -> None:
    """The engine of a drawing draws what a painter does."""
    tile, path = self.tile(), QPainterPath(QPointF(5.0, 5.0))
    path.lineTo(QPointF(50.0, 9.0))
    path.lineTo(QPointF(20.0, 40.0))
    path.closeSubpath()
    whole, box = QRectF(0.0, 0.0, 8.0, 6.0), QRectF(10.0, 8.0, 40.0, 30.0)
    part = QRectF(4.0, 0.0, 4.0, 6.0)
    image = tile.toImage()
    for name, args, draw in (
        ('drawEllipse', (box,), lambda to: to.drawEllipse(box)),
        ('drawEllipse', (box.toRect(),),
         lambda to: to.drawEllipse(box.toRect())),
        ('drawPath', (path,), lambda to: to.drawPath(path)),
        ('drawPixmap', (box, tile, part),
         lambda to: to.drawPixmap(box, tile, part)),
        ('drawImage', (box, image, whole),
         lambda to: to.drawImage(box, image, whole)),
        ('drawTiledPixmap', (box, tile, QPointF(3.0, 1.0)),
         lambda to: to.drawTiledPixmap(box, tile, QPointF(3.0, 1.0)))):
      with self.subTest(name=name, args=args):
        picture = QPicture()
        painter = QPainter(picture)
        painter.setPen(QPen(RED, 2.0))
        painter.setBrush(QBrush(BLUE))
        engine = painter.paintEngine()
        engine.syncState()
        getattr(engine, name)(*args)
        painter.end()

        def same(to: QPainter) -> None:
          """Draws it without the engine."""
          to.setPen(QPen(RED, 2.0))
          to.setBrush(QBrush(BLUE))
          draw(to)

        found, wanted = self.drawn(picture.play), self.drawn(same)
        self.assertTrue(found == wanted)
        self.assertFalse(found == self.drawn(lambda to: None))

  def test_begun_anew(self) -> None:
    """An engine that is ended has written its drawing, and begins another
    in its place."""
    picture, other = QPicture(), QPicture()
    painter = QPainter(picture)
    painter.fillRect(QRect(0, 0, 10, 10), BLUE)
    engine = painter.paintEngine()
    self.assertTrue(engine.end())
    self.assertFalse(engine.isActive())
    other.setData(picture.data())
    self.assertTrue(engine.begin(picture))
    self.assertTrue(engine.isActive())
    painter.fillRect(QRect(20, 0, 10, 10), RED)
    painter.end()
    for each, colors in ((other, [BLUE, WHITE]), (picture, [WHITE, RED])):
      image = self.drawn(each.play)
      self.assertEqual(
          [image.pixelColor(x, 5) for x in (5, 25)], colors)

  def test_handed_on(self) -> None:
    """What an engine of a program does not draw itself, Qt breaks up into
    what it can."""
    paper, tile = Paper(), self.tile()
    painter, engine = QPainter(paper), paper.engine
    box = QRectF(10.0, 20.0, 40.0, 30.0)
    painter.drawEllipse(box)
    self.assertEqual(
        engine.taken, [('drawEllipse', box), ('drawPath', box)])
    del engine.taken[:]
    painter.drawEllipse(box.toRect())
    self.assertEqual(engine.taken, [
        ('drawEllipse', box.toRect()), ('drawEllipse', box),
        ('drawPath', box)])
    del engine.taken[:]
    part = QRectF(4.0, 0.0, 4.0, 6.0)
    painter.drawImage(box, tile.toImage(), part)
    self.assertEqual(engine.taken, [
        ('drawImage', box, part),
        ('drawPixmap', box, QRectF(0.0, 0.0, 4.0, 6.0))])
    del engine.taken[:]
    painter.drawTiledPixmap(box, tile, QPointF(3.0, 1.0))
    self.assertEqual(
        engine.taken[0], ('drawTiledPixmap', box, QPointF(3.0, 1.0)))
    #  The tiles cover the box: the areas add up to that of the box.
    tiles = [rect for name, rect, _ in engine.taken[1:]
             if name == 'drawPixmap']
    self.assertEqual(len(tiles), len(engine.taken) - 1)
    self.assertEqual(
        sum(each.width() * each.height() for each in tiles), 1200.0)
    self.assertEqual(tiles[0].topLeft(), box.topLeft())
    #  The first letters are drawn as their outline.
    del engine.taken[:]
    painter.setFont(QFont('Serif', 20))
    painter.drawText(QPointF(10.0, 40.0), 'hay')
    painter.end()
    self.assertEqual(engine.taken[0], ('drawTextItem', 'hay'))
    self.assertEqual([each[0] for each in engine.taken[1:]], ['drawPath'])
    self.assertGreater(engine.taken[1][1].width(), 10.0)

  def test_piece_of_text(self) -> None:
    """What an engine is told of a piece of text."""
    paper, seen, font = Paper(), [], QFont('Serif', 20)
    font.setUnderline(True)
    images = []

    def look(item: QTextItem) -> None:
      """Asks it, and has other painters draw it."""
      seen.append((item.text(), item.width(), item.ascent(), item.descent(),
                   item.renderFlags(), item.font()))
      for args in ((QPointF(12.0, 40.0),), (12, 40), (QPoint(12, 40),),
                   (QPointF(40.0, 40.0),)):
        images.append(self.drawn(
            lambda to, args=args: to.drawTextItem(*args, item)))

    paper.engine.onItem = look
    painter = QPainter(paper)
    painter.setFont(font)
    self.assertEqual(painter.font().pointSize(), 20)
    self.assertTrue(painter.font().underline())
    metrics = QFontMetricsF(font, paper)
    painter.drawText(QPointF(5.0, 30.0), 'needle')
    painter.end()
    text, width, ascent, descent, flags, own = seen[0]
    self.assertEqual(text, 'needle')
    self.assertAlmostEqual(
        width, metrics.horizontalAdvance('needle'), delta=1.0)
    self.assertAlmostEqual(ascent, metrics.ascent(), delta=1.0)
    self.assertAlmostEqual(descent, metrics.descent(), delta=1.0)
    self.assertTrue(flags & QTextItem.RenderFlag.Underline)
    self.assertFalse(flags & QTextItem.RenderFlag.StrikeOut)
    self.assertEqual((own.pointSize(), own.underline()), (20, True))
    self.assertTrue(images[0] == images[1])
    self.assertTrue(images[0] == images[2])
    self.assertFalse(images[0] == images[3])
    self.assertFalse(images[0] == self.drawn(lambda to: None))

  def test_told_to_another(self) -> None:
    """One engine tells another its state and its text: the drawing of the
    other has them."""
    paper, picture = Paper(), QPicture()
    inner = QPainter(picture)
    paper.engine.other = inner.paintEngine()
    painter = QPainter(paper)
    painter.setPen(RED)
    painter.setFont(QFont('Serif', 30))
    painter.drawText(QPointF(10.0, 45.0), 'ee')
    painter.end()
    inner.end()
    image = self.drawn(picture.play)
    dots = [image.pixelColor(x, y) for x in range(120) for y in range(60)]
    reds = [each for each in dots if each.red() > 200 and each.blue() < 60]
    self.assertGreater(len(reds), 20)
    self.assertEqual([each for each in dots if each.red() < 200], [])

  def test_device(self) -> None:
    """What Qt says of a device that says nothing itself."""
    one = Paper()
    self.assertEqual(one.devType(), 0)
    self.assertEqual((one.width(), one.height()), (200, 100))
    self.assertEqual((one.logicalDpiX(), one.logicalDpiY()), (72, 72))
    self.assertEqual((one.colorCount(), one.depth()), (0, 0))
    self.assertEqual(one.devicePixelRatio(), 1.0)
    self.assertIn('devType', one.asked)
    self.assertIn(METRIC.PdmDpiX, one.asked)

  def test_device_of_qt(self) -> None:
    """What a window is painted on, which Qt makes."""
    window = QWindow()
    window.resize(70, 50)
    window.create()
    store = QBackingStore(window)
    store.resize(window.size())
    store.beginPaint(window.geometry())
    one, base = store.paintDevice(), QPaintDevice
    self.assertEqual(base.metric(one, METRIC.PdmWidth), one.width())
    self.assertEqual(base.metric(one, METRIC.PdmHeight), one.height())
    self.assertGreaterEqual(one.width(), 70)
    self.assertEqual(base.metric(one, METRIC.PdmDepth), one.depth())
    self.assertEqual(base.devType(one), QImage(1, 1, (
        QImage.Format.Format_RGB32)).devType())
    self.assertIsInstance(base.paintEngine(one), QPaintEngine)
    self.assertFalse(base.paintEngine(one).isActive())
    store.endPaint()

  def test_pages(self) -> None:
    """A PDF of a program, which hands on what it is told, as a whole and
    piece by piece."""
    held = QBuffer()
    held.open(QIODevice.OpenModeFlag.WriteOnly)
    one, unit = Pages(held), QPageLayout.Unit.Point
    del one.taken[:]
    a6, way = QPageSize(QPageSize.PageSizeId.A6), QPageLayout.Orientation
    self.assertTrue(one.setPageSize(a6))
    self.assertEqual(one.pageLayout().pageSize(), a6)
    self.assertTrue(one.setPageOrientation(way.Landscape))
    self.assertEqual(one.pageLayout().orientation(), way.Landscape)
    margins = QMarginsF(11.0, 12.0, 13.0, 14.0)
    self.assertTrue(one.setPageMargins(margins, unit))
    self.assertEqual(one.pageLayout().margins(unit), margins)
    one.setPageRanges(QPageRanges.fromString('2-3'))
    self.assertEqual(one.pageRanges().toString(), '2-3')
    layout = QPageLayout(QPageSize(QPageSize.PageSizeId.A5), way.Portrait,
                         QMarginsF(0.0, 0.0, 0.0, 0.0), unit)
    self.assertTrue(one.setPageLayout(layout))
    self.assertTrue(one.pageLayout().isEquivalentTo(layout))
    self.assertEqual(one.taken, [
        'setPageSize', 'setPageOrientation', 'setPageMargins',
        'setPageRanges', 'setPageLayout'])
    one.setResolution(72)
    del one.taken[:]
    #  An A5 page is 420 by 595 points.
    self.assertEqual((one.width(), one.height()), (420, 595))
    self.assertEqual(one.taken, [METRIC.PdmWidth, METRIC.PdmHeight])
    del one.taken[:]
    painter = QPainter(one)
    self.assertIn('paintEngine', one.taken)
    self.assertEqual(painter.paintEngine().type(), QPaintEngine.Type.Pdf)
    painter.drawLine(QPoint(1, 2), QPoint(30, 40))
    self.assertTrue(one.newPage())
    painter.end()
    self.assertFalse(one.newPage())
    data = bytes(held.data())
    self.assertEqual(len(re.findall(rb'/Type\s*/Page\b', data)), 2)

  def test_printed(self) -> None:
    """A text that is printed asks for a new page as often as it has
    pages."""
    held = QBuffer()
    held.open(QIODevice.OpenModeFlag.WriteOnly)
    one = Pages(held)
    one.setPageSize(QPageSize(QPageSize.PageSizeId.A5))
    text = QTextDocument('\n'.join('line %d' % each for each in range(150)))
    del one.taken[:]
    text.print(one)
    pages = one.taken.count('newPage') + 1
    self.assertGreater(pages, 1)
    self.assertEqual(len(re.findall(
        rb'/Type\s*/Page\b', bytes(held.data()))), pages)
    #  With the same page the text itself says as many, but for the margins.
    text.setPageSize(QSizeF(420.0, 595.0))
    self.assertLessEqual(math.fabs(text.pageCount() - pages), 2)

  def test_picture(self) -> None:
    """The bytes of a drawing, taken by a picture of a program, by a copy and
    by one that comes out of a variant; and two that change places."""
    red, blue = QPicture(), QPicture()
    for picture, color in ((red, RED), (blue, BLUE)):
      painter = QPainter(picture)
      painter.fillRect(QRect(0, 0, 9, 9), color)
      painter.end()

    def color(one: QPicture) -> QColor:
      """Gives the color it draws in."""
      return self.drawn(one.play).pixelColor(4, 4)

    own, same = Drawn(), copy.copy(blue)
    given = QVariant(blue).value()
    own.setData(red.data())
    self.assertEqual(own.taken, [red.size()])
    self.assertEqual(color(own), RED)
    self.assertEqual(color(same), BLUE)
    same.setData(red.data())
    self.assertEqual((color(same), color(blue)), (RED, BLUE))
    self.assertEqual(color(given), BLUE)
    given.setData(red.data())
    self.assertEqual((color(given), color(blue)), (RED, BLUE))
    red.swap(blue)
    self.assertEqual((color(red), color(blue)), (BLUE, RED))
