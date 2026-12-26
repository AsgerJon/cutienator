"""
TestDrawnByAProgram has a program write what draws: a paint engine that
notes what it is to draw, the engine of an icon, a highlighter of text and
the lines of a layout. By hand: Charon makes no class of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from cutienator.QtCore import QByteArray, QDataStream, QIODevice, QPoint
from cutienator.QtCore import QPointF, QRect, QRectF, QSize, Qt
from cutienator.QtGui import QBrush, QColor, QFont, QFontMetrics
from cutienator.QtGui import QFontMetricsF, QGuiApplication, QIcon
from cutienator.QtGui import QIconEngine, QImage, QPaintDevice, QPaintEngine
from cutienator.QtGui import QPainter, QPainterPath, QPen, QPixmap, QRegion
from cutienator.QtGui import QSyntaxHighlighter, QTextBlockUserData
from cutienator.QtGui import QTextCharFormat, QTextDocument, QTextLayout
from cutienator.QtGui import QTextLine, QTransform

from tests.kept_test import KeptTest


class Noting(QPaintEngine):
  """Draws nothing, and notes what it is told."""

  def __init__(self) -> None:
    """It can do all there is."""
    super().__init__(QPaintEngine.PaintEngineFeature.AllFeatures)
    self.notes, self.last = [], {}  # type: Any

  def begin(self, device: QPaintDevice) -> bool:
    """Begins."""
    self.notes.append('begin')
    return True

  def end(self) -> bool:
    """Ends."""
    self.notes.append('end')
    return True

  def type(self) -> QPaintEngine.Type:
    """One of a program."""
    return QPaintEngine.Type.User

  def updateState(self, state: Any) -> None:
    """Reads all that a state has."""
    flags, dirty = state.state(), QPaintEngine.DirtyFlag
    for flag, name in (
        (dirty.DirtyPen, 'pen'), (dirty.DirtyBrush, 'brush'),
        (dirty.DirtyBrushOrigin, 'brushOrigin'), (dirty.DirtyFont, 'font'),
        (dirty.DirtyTransform, 'transform'),
        (dirty.DirtyClipRegion, 'clipRegion'),
        (dirty.DirtyClipPath, 'clipPath'),
        (dirty.DirtyClipEnabled, 'isClipEnabled'),
        (dirty.DirtyHints, 'renderHints'),
        (dirty.DirtyCompositionMode, 'compositionMode'),
        (dirty.DirtyOpacity, 'opacity')):
      if flags & flag:
        self.last[name] = getattr(state, name)()
        if name.startswith('clip'):
          self.last['clipOperation'] = state.clipOperation()
    #  Qt draws the background itself, and never says that it changed.
    for name in ('backgroundBrush', 'backgroundMode', 'painter'):
      self.last[name] = getattr(state, name)()
    self.last['needs'] = (
        state.brushNeedsResolving(), state.penNeedsResolving())

  def drawRects(self, rects: Any, count: int = -1) -> None:
    """Notes them."""
    self.notes.append('rects')

  def drawPath(self, path: QPainterPath) -> None:
    """Notes it."""
    self.notes.append(('path', path.elementCount()))

  def drawPixmap(self, where: QRectF, picture: QPixmap, of: QRectF) -> None:
    """Notes it."""
    self.notes.append(('picture', where, of))

  def drawTextItem(self, where: QPointF, item: Any) -> None:
    """Notes it."""
    self.notes.append(('text', item.text()))


class Paper(QPaintDevice):
  """What the engine draws on."""

  def __init__(self) -> None:
    """It has one."""
    super().__init__()
    self.engine = Noting()

  def paintEngine(self) -> QPaintEngine:
    """Gives it."""
    return self.engine

  def metric(self, which: QPaintDevice.PaintDeviceMetric) -> int:
    """How large it is."""
    names = QPaintDevice.PaintDeviceMetric
    known = {names.PdmWidth: 200, names.PdmHeight: 100, names.PdmDepth: 32,
             names.PdmDpiX: 96, names.PdmDpiY: 96,
             names.PdmDevicePixelRatio: 1}
    return known[which] if which in known else super().metric(which)


class Dot(QIconEngine):
  """An icon in one color."""

  made = 0

  def __init__(self, color: str = 'red') -> None:
    """It has the color."""
    super().__init__()
    self.color, self.asked = color, []  # type: Any

  def paint(self, painter: QPainter, rect: QRect, mode: Any,
            state: Any) -> None:
    """Fills it."""
    self.asked.append((mode, state))
    painter.fillRect(rect, QColor(self.color))

  def clone(self) -> QIconEngine:
    """One more."""
    Dot.made += 1
    return Dot(self.color)

  def key(self) -> str:
    """Its name."""
    return 'dot'

  def iconName(self) -> str:
    """Its name in a theme."""
    return 'theme-dot'

  def availableSizes(self, mode: Any = QIcon.Mode.Normal,
                     state: Any = QIcon.State.Off) -> List[QSize]:
    """The sizes it has."""
    return [QSize(16, 16), QSize(32, 32)]


class Words(QSyntaxHighlighter):
  """Colors the word 'needle', and counts what is open."""

  def highlightBlock(self, text: str) -> None:
    """Goes through a line."""
    at = text.find('needle')
    if at >= 0:
      self.setFormat(at, 6, QColor('red'))
      form = QTextCharFormat()
      form.setFontItalic(True)
      self.setFormat(at + 1, 2, form)
      self.setFormat(at + 4, 1, QFont('Serif', 20))
      self.seen = [self.format(place).foreground().color()
                   for place in (at, at + 5)]
      self.italic = self.format(at + 1).fontItalic()
      self.setCurrentBlockUserData(QTextBlockUserData())
      self.hasData = self.currentBlockUserData() is not None
    before = max(self.previousBlockState(), 0)
    self.setCurrentBlockState(before + text.count('{') - text.count('}'))
    self.numbers = getattr(self, 'numbers', []) + [
        (self.currentBlock().blockNumber(), self.currentBlockState())]


class TestDrawnByAProgram(KeptTest):
  """QPaintEngine, QIconEngine, QSyntaxHighlighter, QTextLine and more."""

  @classmethod
  def setUpClass(cls) -> None:
    """Pictures and fonts need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def test_engine(self) -> None:
    """An engine hears of each thing drawn, and how."""
    paper = Paper()
    engine, painter = paper.engine, QPainter(paper)
    self.assertTrue(engine.isActive())
    self.assertIs(engine.painter(), painter)
    move = QTransform.fromTranslate(3.0, 4.0)
    painter.setPen(QPen(QColor('blue'), 3.0))
    painter.setBrush(QBrush(QColor('green')))
    painter.setBrushOrigin(QPointF(1.0, 2.0))
    painter.setBackground(QBrush(QColor('yellow')))
    painter.setBackgroundMode(Qt.BGMode.OpaqueMode)
    painter.setOpacity(.5)
    painter.setTransform(move)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    mode = QPainter.CompositionMode.CompositionMode_Plus
    painter.setCompositionMode(mode)
    painter.setFont(QFont('Serif', 20))
    painter.setClipRegion(QRegion(0, 0, 50, 50))
    painter.drawRect(QRect(1, 1, 10, 10))
    last = engine.last
    self.assertEqual(last['pen'], QPen(QColor('blue'), 3.0))
    self.assertEqual(last['brush'], QBrush(QColor('green')))
    self.assertEqual(last['brushOrigin'], QPointF(1.0, 2.0))
    self.assertEqual(last['backgroundBrush'], QBrush(QColor('yellow')))
    self.assertEqual(last['backgroundMode'], Qt.BGMode.OpaqueMode)
    self.assertEqual(last['opacity'], .5)
    self.assertEqual(last['transform'], move)
    self.assertTrue(
        last['renderHints'] & QPainter.RenderHint.Antialiasing)
    self.assertEqual(last['compositionMode'], mode)
    self.assertEqual(last['font'].pointSize(), 20)
    self.assertEqual(last['clipRegion'], QRegion(0, 0, 50, 50))
    self.assertEqual(
        last['clipOperation'], Qt.ClipOperation.ReplaceClip)
    self.assertIs(last['painter'], painter)
    self.assertEqual(last['needs'], (False, False))
    path = QPainterPath()
    path.addRect(1.0, 1.0, 5.0, 5.0)
    painter.setClipPath(path)
    painter.drawPath(path)
    self.assertEqual(last['clipPath'], path)
    self.assertIs(last['isClipEnabled'], True)
    picture = QPixmap(4, 4)
    picture.fill(QColor('red'))
    painter.drawPixmap(QPointF(5.0, 6.0), picture)
    #  The background of the words is opaque, and comes first.
    painter.drawText(QPointF(10.0, 30.0), 'hay')
    painter.end()
    self.assertFalse(engine.isActive())
    self.assertEqual(engine.notes, [
        'begin', 'rects', ('path', 5),
        ('picture', QRectF(5.0, 6.0, 4.0, 4.0), QRectF(0., 0., 4., 4.)),
        'rects', ('text', 'hay'), 'end'])

  def test_icon(self) -> None:
    """An icon has a program draw it."""
    engine = Dot()
    icon, size = QIcon(engine), QSize(20, 20)
    self.assertFalse(icon.isNull())
    self.assertEqual(icon.name(), 'theme-dot')
    self.assertEqual(
        [*icon.availableSizes()], [QSize(16, 16), QSize(32, 32)])
    picture = QImage(20, 20, QImage.Format.Format_RGB32)
    picture.fill(QColor('white'))
    painter = QPainter(picture)
    icon.paint(painter, QRect(0, 0, 20, 20),
               Qt.AlignmentFlag.AlignCenter, QIcon.Mode.Selected,
               QIcon.State.On)
    painter.end()
    self.assertEqual(picture.pixelColor(10, 10), QColor('red'))
    self.assertEqual(engine.asked[-1], (QIcon.Mode.Selected, QIcon.State.On))
    self.assertEqual(engine.actualSize(
        size, QIcon.Mode.Normal, QIcon.State.Off), size)
    shown = engine.pixmap(size, QIcon.Mode.Normal, QIcon.State.Off)
    self.assertEqual(shown.toImage().pixelColor(3, 3), QColor('red'))
    large = engine.scaledPixmap(
        size, QIcon.Mode.Normal, QIcon.State.Off, 2.0)
    self.assertEqual(large.toImage().pixelColor(3, 3), QColor('red'))
    self.assertFalse(engine.isNull())
    #  What it has not written does nothing.
    engine.addPixmap(shown, QIcon.Mode.Normal, QIcon.State.Off)
    engine.addFile('none.png', size, QIcon.Mode.Normal, QIcon.State.Off)
    stream = QDataStream(QByteArray(), QIODevice.OpenModeFlag.ReadWrite)
    self.assertFalse(engine.write(stream))
    self.assertFalse(engine.read(stream))

  def test_highlighter(self) -> None:
    """A highlighter goes through each line that changed."""
    text = QTextDocument('hay {\na needle\n}')
    one = Words(text)
    self.assertIs(one.document(), text)
    one.rehighlight()
    self.assertEqual(one.numbers, [(0, 1), (1, 1), (2, 0)])
    self.assertEqual(one.seen, [QColor('red')] * 2)
    self.assertTrue(one.italic)
    self.assertTrue(one.hasData)
    spans = text.findBlockByNumber(1).layout().formats()
    self.assertEqual((spans[0].start, spans[0].length), (2, 1))
    del one.numbers[:]
    one.rehighlightBlock(text.findBlockByNumber(2))
    self.assertEqual(one.numbers, [(2, 0)])
    other = QTextDocument('needle')
    one.setDocument(other)
    self.assertIs(one.document(), other)
    self.until(lambda: other.firstBlock().layout().formats())
    self.assertEqual([*text.firstBlock().layout().formats()], [])
    one.setDocument(None)
    self.assertIsNone(one.document())

  def test_line(self) -> None:
    """The lines a layout is broken into."""
    self.assertFalse(QTextLine().isValid())
    font = QFont('Serif', 20)
    held = QTextLayout('needle in the hay', font)
    held.beginLayout()
    one = held.createLine()
    one.setNumColumns(9)
    one.setPosition(QPointF(3.0, 4.0))
    two = held.createLine()
    two.setLeadingIncluded(True)
    two.setLineWidth(500.0)
    two.setPosition(QPointF(3.0, 4.0 + one.height()))
    self.assertFalse(held.createLine().isValid())
    held.endLayout()
    self.assertTrue(one.isValid())
    self.assertEqual((one.textStart(), one.lineNumber()), (0, 0))
    self.assertEqual(two.textStart(), one.textLength())
    self.assertEqual((one.x(), one.y()), (3.0, 4.0))
    self.assertEqual(one.position(), QPointF(3.0, 4.0))
    self.assertEqual(one.height(), one.ascent() + one.descent())
    self.assertFalse(one.leadingIncluded())
    self.assertTrue(two.leadingIncluded())
    self.assertGreaterEqual(two.leading(), 0.0)
    self.assertEqual(one.rect().topLeft(), QPointF(3.0, 4.0))
    self.assertEqual(one.naturalTextRect().width(), one.naturalTextWidth())
    self.assertGreater(one.horizontalAdvance(), 0.0)
    place = one.cursorToX(3)
    self.assertEqual(one.xToCursor(place), 3)
    self.assertEqual(one.xToCursor(
        place + 1.0, QTextLine.CursorPosition.CursorOnCharacter), 3)
    self.assertGreater(len(one.glyphRuns()), 0)
    self.assertGreater(len(one.glyphRuns(0, 3)), 0)
    picture = QImage(300, 100, QImage.Format.Format_RGB32)
    picture.fill(QColor('white'))
    painter = QPainter(picture)
    painter.setPen(QColor('black'))
    one.draw(painter, QPointF(0.0, 0.0))
    painter.end()
    white = QImage(300, 100, QImage.Format.Format_RGB32)
    white.fill(QColor('white'))
    self.assertFalse(picture == white)

  def test_metrics(self) -> None:
    """How large words are: whole numbers near the exact ones."""
    font = QFont('Serif', 20)
    one, exact = QFontMetrics(font), QFontMetricsF(font)
    for name in (
        'ascent', 'capHeight', 'descent', 'leading', 'lineSpacing',
        'maxWidth', 'xHeight', 'averageCharWidth', 'height', 'underlinePos',
        'overlinePos', 'strikeOutPos', 'minLeftBearing', 'minRightBearing'):
      with self.subTest(name=name):
        self.assertAlmostEqual(
            getattr(one, name)(), getattr(exact, name)(), delta=1.01)
    self.assertTrue(one.inFont('a'))
    wide = one.horizontalAdvance('needle')
    self.assertGreater(wide, one.horizontalAdvance('needle', 3))
    self.assertGreater(one.horizontalAdvance('W'), 0)
    self.assertEqual(one.size(0, 'needle').height(), one.height())
    self.assertLessEqual(one.tightBoundingRect('a').height(), one.height())
    box = QRect(QPoint(0, 0), QSize(500, 500))
    self.assertTrue(box.contains(one.boundingRect(
        box, Qt.AlignmentFlag.AlignCenter.value, 'needle')))
    self.assertEqual(
        one.boundingRect(0, 0, 500, 500,
                         Qt.AlignmentFlag.AlignCenter.value, 'needle'),
        one.boundingRect(box, Qt.AlignmentFlag.AlignCenter.value, 'needle'))
