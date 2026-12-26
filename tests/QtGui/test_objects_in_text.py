"""
TestObjectsInText puts objects of a program between the words of a text: who
says how large they are, who places them and who draws them, in a layout of
Qt and in one of a program. By hand: Charon makes no class of a program, and
an object in a line is lent for a call alone.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import sys
from typing import Any, List, Optional

from cutienator.QtCore import QObject, QPointF, QRectF, QSizeF, Qt, QUrl
from cutienator.QtCore import QVariant
from cutienator.QtGui import QAbstractTextDocumentLayout, QColor, QFont
from cutienator.QtGui import QGuiApplication, QImage, QPainter, QTextBlock
from cutienator.QtGui import QTextCharFormat, QTextCursor, QTextDocument
from cutienator.QtGui import QTextFormat, QTextFrame, QTextImageFormat
from cutienator.QtGui import QTextInlineObject, QTextLayout, QTextLine
from cutienator.QtGui import QTextObjectInterface

from tests.kept_test import KeptTest

RED, WHITE = QColor(255, 0, 0), QColor(255, 255, 255)
STAR = QTextFormat.ObjectTypes.UserObject.value + 1


class Star(QObject, QTextObjectInterface):
  """A red box between words, thirty wide and twenty high."""

  def __init__(self) -> None:
    """Nothing is asked yet."""
    super().__init__()
    self.taken = []  # type: List[Any]

  def intrinsicSize(self, document: Optional[QTextDocument], at: int,
                    form: QTextFormat) -> QSizeF:
    """How large it is."""
    self.taken.append(('size', document, at, form.objectType()))
    return QSizeF(30.0, 20.0)

  def drawObject(self, painter: QPainter, rect: QRectF,
                 document: Optional[QTextDocument], at: int,
                 form: QTextFormat) -> None:
    """Fills its place."""
    self.taken.append(('draw', document, at, form.objectType()))
    painter.fillRect(rect, RED)


class OneLine(QAbstractTextDocumentLayout):
  """Puts each paragraph into one line, and hands on what concerns the
  objects in it."""

  def __init__(self, document: QTextDocument) -> None:
    """Nothing is placed yet."""
    super().__init__(document)
    self.taken, self.seen, self.changes = [], {}, []  # type: Any

  def documentChanged(self, at: int, removed: int, added: int) -> None:
    """Lays out all paragraphs anew."""
    self.changes.append((at, removed, added))
    block, y = self.document().begin(), 0.0
    while block.isValid():
      held = block.layout()
      held.beginLayout()
      line = held.createLine()
      line.setLineWidth(1000.0)
      line.setPosition(QPointF(0.0, 0.0))
      held.endLayout()
      held.setPosition(QPointF(0.0, y))
      y += line.height()
      block = block.next()
    self.high = y

  def draw(self, painter: QPainter, context: Any) -> None:
    """Draws all paragraphs."""
    block = self.document().begin()
    while block.isValid():
      block.layout().draw(painter, QPointF(0.0, 0.0))
      block = block.next()

  def hitTest(self, at: QPointF, how: Any) -> int:
    """It is not asked for."""
    return -1

  def pageCount(self) -> int:
    """All is on one."""
    return 1

  def documentSize(self) -> QSizeF:
    """As wide as a line."""
    return QSizeF(1000.0, self.high)

  def frameBoundingRect(self, frame: Optional[QTextFrame]) -> QRectF:
    """All of it."""
    return QRectF(QPointF(0.0, 0.0), self.documentSize())

  def blockBoundingRect(self, block: QTextBlock) -> QRectF:
    """That of its layout."""
    return block.layout().boundingRect()

  def resizeInlineObject(self, item: QTextInlineObject, at: int,
                         form: QTextFormat) -> None:
    """Hands it on, and looks what became of the object."""
    super().resizeInlineObject(item, at, form)
    self.taken.append('resize')
    self.seen['sizes'] = (item.width(), item.ascent(), item.descent())
    self.seen['place'] = (item.textPosition(), at)
    self.seen['form'] = (item.formatIndex(), item.format().objectType())
    self.seen['way'] = item.textDirection()
    self.seen['rect'] = item.rect()
    item.setWidth(40.0)
    item.setAscent(15.0)
    item.setDescent(4.0)
    self.seen['after'] = (item.width(), item.ascent(), item.descent(),
                          item.height(), item.rect())
    self.seen['qt'] = self.ofQt(item, at, form)

  def ofQt(self, item: QTextInlineObject, at: int, form: QTextFormat) -> Any:
    """Has the layout Qt gives another text do the same for the object, and
    puts back what was there."""
    before = item.width(), item.ascent(), item.descent()
    other = getattr(self, 'other', None)
    if other is None:
      return None
    layout = other.documentLayout()
    layout.resizeInlineObject(item, at, form)
    layout.positionInlineObject(item, at, form)
    found = item.width(), item.ascent(), item.descent()
    item.setWidth(before[0])
    item.setAscent(before[1])
    item.setDescent(before[2])
    return found

  def positionInlineObject(self, item: QTextInlineObject, at: int,
                           form: QTextFormat) -> None:
    """Hands it on."""
    self.taken.append(('position', at, item.isValid()))
    super().positionInlineObject(item, at, form)

  def drawInlineObject(self, painter: QPainter, rect: QRectF,
                       item: QTextInlineObject, at: int,
                       form: QTextFormat) -> None:
    """Hands it on."""
    self.taken.append(('draw', rect.size(), at))
    super().drawInlineObject(painter, rect, item, at, form)
    if getattr(self, 'other', None) is not None:
      layout = self.other.documentLayout()
      layout.drawInlineObject(
          painter, rect.translated(100.0, 0.0), item, at, form)


class TestObjectsInText(KeptTest):
  """QTextInlineObject, QTextObjectInterface, QAbstractTextDocumentLayout,
  QTextLine and QTextLayout."""

  @classmethod
  def setUpClass(cls) -> None:
    """Fonts need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  @staticmethod
  def paper() -> QImage:
    """Gives a white picture."""
    one = QImage(400, 100, QImage.Format.Format_RGB32)
    one.fill(WHITE)
    return one

  @staticmethod
  def reds(image: QImage) -> List[int]:
    """Gives the columns that have a red dot."""
    dots, wide = array.array('I', bytes(image.constBits())), image.width()
    return sorted({at % wide for at, dot in enumerate(dots)
                   if dot & 0xffffff == 0xff0000})

  @staticmethod
  def text(document: QTextDocument) -> None:
    """Writes 'ab', a star, and 'cd'."""
    form, cursor = QTextCharFormat(), QTextCursor(document)
    cursor.insertText('ab')
    form.setObjectType(STAR)
    cursor.insertText('\ufffc', form)
    cursor.insertText('cd', QTextCharFormat())

  def test_layout_of_a_program(self) -> None:
    """Qt asks the layout of a program about each object in a line, and what
    the layout hands on asks the star."""
    document, other, star = QTextDocument(), QTextDocument('hay'), Star()
    layout = OneLine(document)
    layout.registerHandler(STAR, star)
    self.assertIs(layout.handlerForObject(STAR), star)
    layout.other = other
    other.documentLayout().registerHandler(STAR, star)
    document.setDocumentLayout(layout)
    self.assertIs(document.documentLayout(), layout)
    self.text(document)
    self.assertTrue(layout.changes)
    self.assertIn('resize', layout.taken)
    self.assertIn(('position', 2, True), layout.taken)
    seen = layout.seen
    #  Qt's own has the object stand on the line, with nothing below it.
    self.assertEqual(seen['sizes'], (30.0, 20.0, 0.0))
    self.assertEqual(seen['place'], (2, 2))
    self.assertEqual(seen['form'][1], STAR)
    self.assertEqual(
        document.allFormats()[seen['form'][0]].objectType(), STAR)
    self.assertEqual(seen['way'], Qt.LayoutDirection.LeftToRight)
    self.assertEqual(seen['rect'], QRectF(0.0, -20.0, 30.0, 20.0))
    self.assertEqual(seen['after'], (
        40.0, 15.0, 4.0, 19.0, QRectF(0.0, -15.0, 40.0, 19.0)))
    #  The layout of a text of Qt has the object stand on the line whole.
    self.assertEqual(seen['qt'], (30.0, 20.0, 0.0))
    self.assertIn(('size', document, 2, STAR), star.taken)
    self.assertIn(('size', other, 2, STAR), star.taken)
    held = document.begin().layout()
    held.setPosition(QPointF(0.0, 0.0))
    line = held.lineAt(0)
    self.assertEqual(line.cursorToX(3) - line.cursorToX(2), 40.0)
    image = self.paper()
    painter = QPainter(image)
    document.drawContents(painter)
    painter.end()
    self.assertEqual(
        [each[1:] for each in star.taken if each[0] == 'draw'],
        [(document, 2, STAR), (other, 2, STAR)])
    at = round(line.cursorToX(2))
    reds = self.reds(image)
    self.assertAlmostEqual(reds[0], at, delta=1)
    self.assertAlmostEqual(reds[-1], at + 139, delta=1)
    self.assertAlmostEqual(len(reds), 80, delta=2)
    document.setDocumentLayout(None)

  def test_layout_of_qt(self) -> None:
    """The layout Qt gives a text says how large all of it is."""
    document = QTextDocument('one')
    layout = document.documentLayout()
    before = layout.documentSize()
    self.assertEqual(before, document.size())
    document.setPlainText('one\ntwo\nthree')
    after = layout.documentSize()
    #  Three lines as high as the one, between the same two edges.
    edges = 2 * document.documentMargin()
    self.assertAlmostEqual(after.height() - edges,
                           3 * (before.height() - edges), delta=2)
    document.setTextWidth(333.0)
    self.assertEqual(layout.documentSize().width(), 333.0)

  def test_pictures_of_qt(self) -> None:
    """What Qt itself has draw the pictures in a text."""
    document, image = QTextDocument(), self.paper()
    small = QImage(4, 4, QImage.Format.Format_RGB32)
    small.fill(RED)
    kind = QTextDocument.ResourceType.ImageResource.value
    document.addResource(kind, QUrl('hay.png'), QVariant(small))
    form = QTextImageFormat()
    form.setName('hay.png')
    form.setWidth(50.0)
    form.setHeight(25.0)
    one = document.documentLayout().handlerForObject(
        QTextFormat.ObjectTypes.ImageObject.value)
    self.assertIsNotNone(one)
    self.assertEqual(
        one.intrinsicSize(document, 0, form), QSizeF(50.0, 25.0))
    painter = QPainter(image)
    one.drawObject(
        painter, QRectF(10.0, 20.0, 50.0, 25.0), document, 0, form)
    painter.end()
    self.assertEqual(self.reds(image), [*range(10, 60)])
    self.assertEqual([image.pixelColor(30, y) == RED
                      for y in (19, 20, 44, 45)], [False, True, True, False])

  def test_lines(self) -> None:
    """Which place is where in a line, and what is drawn of it."""
    held = QTextLayout('needle in the hay', QFont('Serif', 20))
    held.beginLayout()
    one = held.createLine()
    one.setNumColumns(6, 333.0)
    two = held.createLine()
    two.setNumColumns(100, 200.0)
    held.endLayout()
    self.assertEqual((one.width(), two.width()), (333.0, 200.0))
    self.assertEqual(one.textStart() + one.textLength(), two.textStart())
    self.assertIn(one.textLength(), (6, 7))
    edge = QTextLine.Edge
    self.assertEqual(one.cursorToX(0, edge.Leading), 0.0)
    self.assertEqual(one.cursorToX(2, edge.Trailing),
                     one.cursorToX(3, edge.Leading))
    self.assertLess(one.cursorToX(2, edge.Leading), one.cursorToX(3))
    #  Without a place it asks for 0, which for the second line is taken as
    #  its first; with one, see 'tests/test_ledger_p344_small_ends.py'.
    self.assertEqual(one.cursorToX(edge.Leading), (0.0, 0))
    self.assertEqual(two.cursorToX(edge.Leading), (0.0, two.textStart()))
    self.assertEqual(
        two.cursorToX(edge.Trailing),
        (two.cursorToX(two.textStart() + 1), two.textStart()))
    want = QTextLayout.GlyphRunRetrievalFlag
    runs = one.glyphRuns(1, 3, want.RetrieveGlyphIndexes)
    self.assertEqual(sum(len(run.glyphIndexes()) for run in runs), 3)
    self.assertEqual(sum(len(run.positions()) for run in runs), 0)
    runs = one.glyphRuns(1, 3, want.RetrieveAll)
    self.assertEqual(sum(len(run.positions()) for run in runs), 3)
    self.assertEqual([*runs[0].stringIndexes()][:1], [1])

  def range(self, start: int, length: int,
            color: QColor) -> QTextLayout.FormatRange:
    """Gives a stretch of text with a background."""
    one = QTextLayout.FormatRange()
    one.start, one.length = start, length
    form = QTextCharFormat()
    form.setBackground(color)
    one.format = form
    return one

  def test_ranges(self) -> None:
    """Two stretches are the same where all of them is."""
    one = self.range(2, 3, RED)
    same = QTextLayout.FormatRange(one)
    self.assertTrue(same == one)
    self.assertFalse(same != one)
    for other in (self.range(1, 3, RED), self.range(2, 4, RED),
                  self.range(2, 3, WHITE)):
      self.assertFalse(other == one)
      self.assertTrue(other != one)
    same.start = 0
    self.assertEqual(one.start, 2)

  def test_drawn_in_ranges(self) -> None:
    """A layout draws stretches of a color, its own and others for once."""
    held = QTextLayout('needle', QFont('Serif', 20))
    held.setFormats([self.range(0, 2, RED)])
    self.assertEqual([(each.start, each.length) for each in held.formats()],
                     [(0, 2)])
    held.beginLayout()
    line = held.createLine()
    line.setLineWidth(300.0)
    held.endLayout()
    places = [line.cursorToX(at) for at in range(7)]
    found = []
    for chosen, clip in (([], QRectF()), ([self.range(4, 2, RED)], QRectF()),
                         ([], QRectF(0.0, -30.0, 10.0, 5.0))):
      image = self.paper()
      painter = QPainter(image)
      held.draw(painter, QPointF(10.0, 0.0), chosen, clip)
      painter.end()
      found.append(self.reds(image))
    self.assertAlmostEqual(found[0][0], 10.0 + places[0], delta=1)
    self.assertAlmostEqual(found[0][-1], 9.0 + places[2], delta=2)
    self.assertAlmostEqual(found[1][-1], 9.0 + places[6], delta=2)
    middle = round(10.0 + (places[2] + places[4]) / 2)
    self.assertNotIn(middle, found[1])
    #  The line lies below the part that is asked for.
    self.assertEqual(found[2], [])
