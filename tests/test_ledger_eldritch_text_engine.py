"""
TestLedgerEldritchTextEngine tests what Qt has behind a QTextLayout, the
QTextEngine 'QTextLayout.engine' gives, and what was mended with it: a
QTextLine holds its layout and says when it is no more there, and a text
block, its pieces, its layout and the cells of a table hold their document.
They were written by hand on 2026-12-17 (the ledger's P95, P176 and P177).
What each test expects was first seen with Qt 6.12.0. Widths are compared
with each other, as each system has fonts of its own.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import os
import subprocess
import sys
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.waitaminute.desc import ReadOnlyError
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import EldritchError
from cutienator.QtCore import QCoreApplication, QEvent, QLineF, QPointF, Qt
from cutienator.QtGui import QColor, QImage, QPainter, QPen
from cutienator.QtGui import QTextBlock, QTextCharFormat, QTextCursor
from cutienator.QtGui import QTextDocument, QTextEngine, QTextFragment
from cutienator.QtGui import QTextFrame, QTextLayout, QTextLine, QTextOption
from cutienator.QtGui import QTextTableCell
from cutienator.QtWidgets import QApplication, QPlainTextDocumentLayout
from cutienator.QtWidgets import QPlainTextEdit

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

TEXT = 'Hello big world, (yes)\tand'
#  Three letters of Hebrew between two words of English.
BOTH = 'abc אבג def'
Elide = Qt.TextElideMode
Move = QTextCursor.MoveOperation


class TestLedgerEldritchTextEngine(BaseTest):
  """Tests of QTextEngine, and of lines and blocks whose text is gone."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def _lay(layout: QTextLayout, width: float = 60.0) -> List[QTextLine]:
    """Lays a text out, and gives its lines."""
    out = []
    layout.beginLayout()
    while True:
      line = layout.createLine()
      if not line.isValid():
        break
      line.setLineWidth(width)
      out.append(line)
    layout.endLayout()
    return out

  @staticmethod
  def _settle() -> None:
    """Has Python let go of what nothing holds, and Qt remove it."""
    gc.collect()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def _refuses(self, word: str, what: Any, *args: Any) -> None:
    """A call raises RuntimeError, with a word in what it says."""
    with self.assertRaises(RuntimeError) as context:
      what(*args)
    self.assertIn(word, str(context.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT A TEXT MEASURES # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_width(self) -> None:
    """Tests the width of a piece of a text, and of what is outside."""
    engine = QTextLayout(TEXT).engine()
    whole = engine.width(0, len(TEXT))
    self.assertGreater(whole, engine.width(0, 5))
    self.assertGreater(engine.width(0, 5), 0.0)
    self.assertAlmostEqual(
        engine.width(0, 5), sum(engine.width(i, 1) for i in range(5)), 1)
    self.assertEqual(engine.width(0, 1000), whole)
    self.assertEqual(engine.width(-5, 7), engine.width(0, 2))
    self.assertEqual(engine.width(100, 5), 0.0)
    self.assertEqual(engine.width(2, -1), 0.0)

  def test_boxes(self) -> None:
    """Tests the two boxes around a piece, and None where nothing is."""
    engine = QTextLayout(TEXT).engine()
    box, tight = engine.boundingBox(0, 5), engine.tightBoundingBox(0, 5)
    self.assertLess(box.y, 0.0)
    self.assertGreater(box.height, 0.0)
    self.assertGreaterEqual(box.height, tight.height)
    self.assertAlmostEqual(box.xoff, engine.width(0, 5), 1)
    self.assertEqual(box.yoff, 0.0)
    for what in (engine.boundingBox, engine.tightBoundingBox):
      self.assertIsNone(what(100, 5))
      self.assertIsNone(what(0, 0))

  def test_pieces_and_tabs(self) -> None:
    """Tests the pieces a text is drawn in, and the width of a tab."""
    engine = QTextLayout(TEXT).engine()
    self.assertEqual(
        [engine.findItem(i) for i in (-1, 0, 21, 22, 23, 26)],
        [-1, 0, 0, 1, 2, -1])
    self.assertEqual([engine.length(i) for i in range(3)], [22, 1, 3])
    stop = engine.calculateTabWidth(1, 0.0)
    self.assertAlmostEqual(engine.calculateTabWidth(1, 10.0), stop - 10.0, 1)
    for item in (-1, 3, 99999):
      with self.assertRaises(IndexError):
        engine.length(item)
      with self.assertRaises(IndexError):
        engine.calculateTabWidth(item, 1.0)

  def test_elided(self) -> None:
    """Tests a text cut at its end, beginning and middle."""
    engine = QTextLayout(TEXT).engine()
    room = engine.width(0, 12)
    right = engine.elidedText(Elide.ElideRight, room)
    self.assertTrue(right.startswith('Hello b'), right)
    self.assertLess(len(right), len(TEXT))
    self.assertFalse(right.endswith('d'))
    left = engine.elidedText(Elide.ElideLeft, room)
    self.assertTrue(left.endswith('and') and not left.startswith('H'), left)
    middle = engine.elidedText(Elide.ElideMiddle, room)
    self.assertTrue(
        middle.startswith('H') and middle.endswith('d'), middle)
    self.assertEqual(engine.elidedText(Elide.ElideNone, 1.0), TEXT)
    self.assertEqual(engine.elidedText(Elide.ElideRight, 9999.0), TEXT)
    self.assertEqual(engine.elidedText(Elide.ElideRight, 0.0), '')

  def test_elided_piece(self) -> None:
    """Tests a piece cut, one past the end, and one before the text."""
    engine = QTextLayout(TEXT).engine()
    cut = engine.elidedText(Elide.ElideRight, engine.width(2, 6), 0, 2, 9)
    self.assertTrue(cut.startswith('llo'), cut)
    self.assertEqual(engine.elidedText(Elide.ElideRight, 40.0, 0, 400), '')
    with self.assertRaises(IndexError):
      engine.elidedText(Elide.ElideRight, 40.0, 0, -1)

  def test_elided_mnemonic(self) -> None:
    """Tests that the '&' of a button counts nothing when asked so."""
    engine = QTextLayout('&File a && b').engine()
    before = engine.width(0, 12)
    flags = Qt.TextFlag.TextShowMnemonic
    engine.elidedText(Elide.ElideRight, before, flags.value)
    self.assertLess(engine.width(0, 12), before)
    engine.invalidate()
    self.assertEqual(engine.width(0, 12), before)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT ITS LETTERS ARE # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_attributes(self) -> None:
    """Tests where a line may break, and where a space is."""
    found = QTextLayout(TEXT).engine().attributes()
    self.assertEqual(len(found), len(TEXT) + 1)
    self.assertEqual(
        [i for i, one in enumerate(found) if one.lineBreak],
        [6, 10, 17, 23, 26])
    self.assertEqual(
        [i for i, one in enumerate(found) if one.whiteSpace],
        [i for i, letter in enumerate(TEXT) if letter in ' \t'])
    self.assertTrue(found[-1].mandatoryBreak)
    self.assertFalse(any(one.wordStart or one.wordEnd or one.wordBreak
                         or one.sentenceBoundary for one in found))
    self.assertEqual(QTextLayout('').engine().attributes(), [])

  def test_word_separator(self) -> None:
    """Tests the signs that part words, and a place with no letter."""
    engine = QTextLayout(TEXT).engine()
    self.assertEqual(
        [i for i in range(len(TEXT)) if engine.atWordSeparator(i)],
        [i for i, letter in enumerate(TEXT) if letter in ',()'])
    for place in (-1, len(TEXT), 2 ** 28):
      with self.assertRaises(IndexError):
        engine.atWordSeparator(place)

  def test_direction(self) -> None:
    """Tests which way a text goes, and the order of its pieces."""
    self.assertFalse(QTextLayout(BOTH).engine().isRightToLeft())
    self.assertTrue(QTextLayout(BOTH[4:]).engine().isRightToLeft())
    layout = QTextLayout(BOTH)
    option = QTextOption()
    option.setTextDirection(Qt.LayoutDirection.RightToLeft)
    layout.setTextOption(option)
    self.assertTrue(layout.engine().isRightToLeft())

  def test_reorder(self) -> None:
    """Tests rule L2 of Unicode, and levels that are none."""
    self.assertEqual(QTextEngine.bidiReorder([0, 1, 1, 0]), [0, 2, 1, 3])
    self.assertEqual(
        QTextEngine.bidiReorder([0, 0, 1, 1, 2, 1, 0]),
        [0, 1, 5, 4, 3, 2, 6])
    self.assertEqual(QTextEngine.bidiReorder([]), [])
    for level in (-1, 256):
      with self.assertRaises(OverflowError):
        QTextEngine.bidiReorder([level])
    for level in ('a', True, 1.0):
      with self.assertRaises(TypeException):
        QTextEngine.bidiReorder([level])
    with self.assertRaises(DispatchException):
      QTextEngine.bidiReorder((0, 1))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHERE A CURSOR GOES  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_steps(self) -> None:
    """Tests steps by letters, over one made of several."""
    engine = QTextLayout('a\U0001f469‍\U0001f52cb').engine()
    self.assertEqual(engine.nextLogicalPosition(1), 6)
    self.assertEqual(engine.previousLogicalPosition(6), 1)
    for place in (-5, 900):
      self.assertEqual(engine.nextLogicalPosition(place), place)
      self.assertEqual(engine.previousLogicalPosition(place), place)

  def test_lines(self) -> None:
    """Tests which places each line has, and which line a place is in."""
    layout = QTextLayout(TEXT)
    engine = layout.engine()
    self.assertEqual(engine.lineNumberForTextPosition(3), -1)
    self._lay(layout, engine.width(0, 11))
    points = [engine.insertionPointsForLine(i)
              for i in range(layout.lineCount())]
    self.assertGreater(len(points), 1)
    self.assertEqual([one[0] for one in points], [
        layout.lineAt(i).textStart() for i in range(len(points))])
    self.assertEqual(points[-1][-1], len(TEXT))
    for number, places in enumerate(points):
      self.assertEqual(engine.lineNumberForTextPosition(places[0]), number)
    self.assertEqual(engine.lineNumberForTextPosition(99), -1)
    self.assertGreater(engine.maxWidth, engine.minWidth)

  def test_lines_seen(self) -> None:
    """Tests a text of both directions, whose places go back within."""
    layout = QTextLayout(BOTH)
    self._lay(layout, 9999.0)
    engine = layout.engine()
    points = engine.insertionPointsForLine(0)
    self.assertEqual(sorted(points), [*range(len(BOTH) + 1)])
    self.assertEqual([i for i in points if 4 <= i <= 6], [6, 5, 4])
    self.assertEqual(engine.positionAfterVisualMovement(6, Move.Right), 5)
    self.assertEqual(engine.positionAfterVisualMovement(5, Move.Left), 6)

  def test_lines_refused(self) -> None:
    """Tests a line there is none of, and one with no width yet: each ended
    the program."""
    layout = QTextLayout(BOTH)
    engine = layout.engine()
    for number in (-1, 0, 5000):
      with self.assertRaises(IndexError):
        engine.insertionPointsForLine(number)
    layout.beginLayout()
    layout.createLine().setLineWidth(engine.width(0, 4))
    layout.createLine()
    self._refuses('no width yet', engine.insertionPointsForLine, 1)
    self._refuses('no width', engine.positionAfterVisualMovement, 2,
                  Move.Right)
    self._refuses('no width', layout.rightCursorPosition, 2)
    self._refuses('no width', layout.leftCursorPosition, 2)
    layout.endLayout()
    self.assertEqual(layout.rightCursorPosition(1), 2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT IT REMEMBERS, AND DRAWS # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_formats(self) -> None:
    """Tests formats and what is being typed, as the layout has them."""
    layout = QTextLayout(TEXT)
    engine = layout.engine()
    span, look = QTextLayout.FormatRange(), QTextCharFormat()
    look.setFontPointSize(60.0)
    span.start, span.length, span.format = 0, 5, look
    before = engine.width(0, 5)
    engine.setFormats([span])
    self.assertGreater(engine.width(0, 5), before)
    self.assertTrue(engine.hasFormats())
    self.assertEqual([one.length for one in layout.formats()], [5])
    self.assertEqual([one.length for one in engine.formats()], [5])
    engine.setFormats([])
    self.assertFalse(engine.hasFormats())
    self.assertEqual(engine.width(0, 5), before)
    self.assertEqual(engine.preeditAreaPosition(), -1)
    engine.setPreeditArea(3, 'XY')
    self.assertEqual(layout.preeditAreaText(), 'XY')
    self.assertEqual(
        (engine.preeditAreaPosition(), engine.preeditAreaText()), (3, 'XY'))
    self.assertEqual(len(engine.attributes()), len(TEXT) + 3)

  def test_members(self) -> None:
    """Tests Qt's data members as attributes."""
    layout = QTextLayout(TEXT)
    layout.setPosition(QPointF(3.0, 4.0))
    engine = layout.engine()
    self.assertEqual(engine.text, TEXT)
    self.assertEqual(engine.font().key(), layout.font().key())
    self.assertEqual(engine.position, QPointF(3.0, 4.0))
    self.assertFalse(engine.block.isValid() or engine.useRawFont)
    self.assertFalse(engine.rawFont.isValid())
    self.assertEqual(engine.option.tabStopDistance(),
                     layout.textOption().tabStopDistance())
    for name in ('ignoreBidi', 'cacheGlyphs', 'forceJustification',
                 'visualMovement', 'delayDecorations'):
      self.assertIs(getattr(engine, name), False)
      setattr(engine, name, True)
      self.assertIs(getattr(engine, name), True)
      with self.assertRaises(TypeException):
        setattr(engine, name, 1)
    self.assertTrue(layout.cacheEnabled())
    self.assertTrue(engine.visualCursorMovement())
    for name in ('text', 'minWidth', 'block'):
      with self.assertRaises(ReadOnlyError):
        setattr(engine, name, 1)

  def test_justified(self) -> None:
    """Tests that a program can have the last line stretched too."""
    ends = []
    for forced in (False, True):
      layout = QTextLayout('a b c')
      layout.setTextOption(QTextOption(Qt.AlignmentFlag.AlignJustify))
      layout.engine().forceJustification = forced
      ends.append(self._lay(layout, 300.0)[0].cursorToX(4))
    self.assertLess(ends[0], 200.0)
    self.assertGreater(ends[1], 200.0)

  def test_memory(self) -> None:
    """Tests what Qt forgets, and that lines outlive it."""
    layout = QTextLayout(TEXT)
    line, engine = self._lay(layout)[0], layout.engine()
    before = line.width(), engine.width(0, 5), line.cursorToX(3)
    for what in (engine.validate, engine.itemize, engine.invalidate,
                 engine.freeMemory):
      self.assertIsNone(what())
      self.assertEqual(
          (line.width(), engine.width(0, 5), line.cursorToX(3)), before)
    engine.clearLineData()
    self.assertEqual(layout.lineCount(), 0)
    self._refuses('no line 0', line.width)

  def test_decorations(self) -> None:
    """Tests lines drawn at once, and noted for later."""
    image = QImage(80, 40, QImage.Format.Format_ARGB32)
    image.fill(0)
    painter = QPainter(image)
    self.addCleanup(painter.end)
    painter.setPen(QPen(QColor(255, 0, 0)))
    engine = QTextLayout(TEXT).engine()
    engine.addUnderline(painter, QLineF(0, 5, 9, 5))
    self.assertEqual(image.pixelColor(4, 5).red(), 255)
    engine.enableDelayDecorations()
    heights = (15, 25, 30)
    for what, y in zip((engine.addUnderline, engine.addStrikeOut,
                        engine.addOverline), heights):
      what(painter, QLineF(0, y, 9, y))
    self.assertEqual(
        [image.pixelColor(4, y).red() for y in heights], [0, 0, 0])
    engine.adjustUnderlines()
    engine.drawDecorations(painter)
    self.assertEqual(
        [image.pixelColor(4, y).red() for y in heights], [255, 255, 255])
    engine.addOverline(painter, QLineF(0, 35, 9, 35))
    engine.clearDecorations()
    engine.drawDecorations(painter)
    self.assertEqual(image.pixelColor(4, 35).red(), 0)
    with self.assertRaises(DispatchException):
      engine.drawDecorations(None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHO HOLDS WHAT # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_engine_held(self) -> None:
    """Tests that an engine holds its layout, and that there is one."""
    with self.assertRaises(EldritchError):
      QTextEngine()
    layout = QTextLayout('abc')
    self.assertIs(layout.engine(), layout.engine())
    engine = QTextLayout('abc').engine()
    gc.collect()
    self.assertEqual([QTextLayout('y' * 30).engine().length(0)
                      for _ in range(50)], [30] * 50)
    self.assertEqual((engine.text, engine.length(0)), ('abc', 3))

  def test_line_held(self) -> None:
    """Tests that a line holds its layout, which it read after its end."""
    line = self._lay(QTextLayout(TEXT))[0]
    gc.collect()
    self.assertEqual([QTextLayout('y' * 30).text() for _ in range(50)],
                     ['y' * 30] * 50)
    self.assertEqual(line.width(), 60.0)
    self.assertEqual(copy.copy(line).textLength(), line.textLength())
    self.assertEqual(QTextLine(line).lineNumber(), 0)

  def test_line_that_is_none(self) -> None:
    """Tests every function of a line that stands for none."""
    layout = QTextLayout(TEXT)
    lines = self._lay(layout)
    nones = [QTextLine(), layout.lineAt(500), QTextLine(QTextLine())]
    layout.beginLayout()
    lines.append(layout.lineAt(-1))
    image = QImage(9, 9, QImage.Format.Format_ARGB32)
    for line in (*nones, *lines):
      for what in (
          line.rect, line.x, line.y, line.width, line.ascent, line.descent,
          line.height, line.leading, line.leadingIncluded,
          line.naturalTextWidth, line.horizontalAdvance,
          line.naturalTextRect, line.cursorToX, line.position,
          line.textStart, line.textLength, line.glyphRuns,
          lambda: line.cursorToX(1), lambda: line.xToCursor(1.0),
          lambda: line.setLeadingIncluded(True),
          lambda: line.setLineWidth(9.0), lambda: line.setNumColumns(3),
          lambda: line.setNumColumns(3, 9.0),
          lambda: line.setPosition(QPointF(1.0, 1.0)),
          lambda: line.glyphRuns(0, 3),
          lambda: line.draw(QPainter(image), QPointF(0.0, 0.0))):
        self._refuses('line', what)
    self.assertEqual([line.isValid() for line in nones], [False] * 3)
    layout.endLayout()

  def test_laying_out(self) -> None:
    """Tests the two functions that ended the program with nothing begun."""
    layout = QTextLayout(TEXT)
    for _ in range(2):
      self._refuses('beginLayout', layout.createLine)
      self._refuses('beginLayout', layout.endLayout)
      self.assertGreater(len(self._lay(layout)), 1)
    for change in (lambda: layout.setText('other'),
                   lambda: layout.setPreeditArea(1, 'x'),
                   layout.engine().invalidate, layout.engine().freeMemory):
      layout.beginLayout()
      change()
      self._refuses('beginLayout', layout.createLine)
      self._refuses('beginLayout', layout.endLayout)

  def test_block_held(self) -> None:
    """Tests that what is in a document holds it, in one line too."""
    document = QTextDocument('one two')
    cursor = QTextCursor(document.firstBlock())
    cursor.movePosition(Move.End)
    table = cursor.insertTable(2, 2)
    held = {
        'block': document.firstBlock(),
        'copy': QTextBlock(document.firstBlock()),
        'fragment': next(iter(document.firstBlock())),
        'iterator': document.firstBlock().begin(),
        'layout': document.firstBlock().layout(),
        'engine': document.firstBlock().layout().engine(),
        'own': QTextLayout(document.firstBlock()),
        'frame': document.rootFrame().begin(),
        'cell': table.cellAt(1, 1)}
    gone = []
    document.destroyed.connect(lambda *_: gone.append(True))
    del document, table, cursor
    self._settle()
    self.assertEqual(gone, [])
    self.assertEqual(held['block'].text(), 'one two')
    self.assertEqual(held['copy'].next().previous().text(), 'one two')
    self.assertEqual(held['fragment'].text(), 'one two')
    self.assertEqual(held['iterator'].fragment().text(), 'one two')
    self.assertTrue(held['layout'].isValidCursorPosition(2))
    self.assertEqual(held['engine'].length(0), 7)
    self.assertTrue(held['own'].isValidCursorPosition(2))
    self.assertEqual(held['frame'].currentBlock().text(), 'one two')
    self.assertEqual((held['cell'].row(), held['cell'].column()), (1, 1))
    held.clear()
    self._settle()
    self.assertEqual(gone, [True])

  def test_each_holds(self) -> None:
    """Tests that each of them alone keeps the document, and not longer."""
    for what in (
        lambda document: document.firstBlock(),
        lambda document: document.firstBlock().layout().engine(),
        lambda document: QTextLayout(document.firstBlock()),
        lambda document: next(iter(document.firstBlock())),
        lambda document: document.rootFrame().begin(),
        lambda document: next(iter(document.rootFrame()))):
      gone, document = [], QTextDocument('one two')
      document.destroyed.connect(lambda *_, told=gone: told.append(True))
      held = what(document)
      del document
      self._settle()
      self.assertEqual(gone, [])
      del held
      self._settle()
      self.assertEqual(gone, [True])

  def test_document_removed(self) -> None:
    """Tests each of them once Qt has removed the document all the same."""
    document = QTextDocument('one two')
    block = document.firstBlock()
    fragment, at = next(iter(block)), block.begin()
    frame, layout = document.rootFrame().begin(), block.layout()
    own, engine = QTextLayout(block), layout.engine()
    copies = QTextBlock(block), QTextFragment(fragment), copy.copy(at)
    again = QTextFrame.iterator(frame)
    document.deleteLater()
    self._settle()
    for what in (block.text, block.isValid, block.next, fragment.text,
                 at.atEnd, frame.atEnd, layout.lineCount, own.lineCount,
                 lambda: engine.width(0, 3), copies[0].text, copies[1].text,
                 copies[2].atEnd, again.atEnd):
      self._refuses('removed', what)

  def test_cell_of_table_removed(self) -> None:
    """Tests a cell whose table is taken out of its document."""
    document = QTextDocument()
    table = QTextCursor(document).insertTable(2, 2)
    cells = table.cellAt(0, 1), table.cellAt(0), table.cellAt(
        QTextCursor(document.firstBlock()))
    inside, twin = cells[0].begin(), QTextTableCell(cells[0])
    self.assertEqual(cells[0].column(), 1)
    document.clear()
    for what in (cells[0].row, cells[1].isValid, cells[2].rowSpan,
                 twin.column, inside.atEnd):
      self._refuses('QTextTable', what)

  def test_block_handed_over(self) -> None:
    """Tests a block Qt hands a function of Python for a call, which the
    program keeps, and one a signal hands over."""
    kept, lengths = [], []


    class Own(QPlainTextDocumentLayout):
      """A layout of Python, which keeps the blocks it is asked for."""

      def blockBoundingRect(self, block: QTextBlock) -> Any:
        """Qt asks where a block is."""
        kept.append(block)
        lengths.append(block.layout().engine().length(0))
        kept.append(block.next())
        return super().blockBoundingRect(block)


    document = QTextDocument('one two\nthree')
    own = Own(document)
    document.setDocumentLayout(own)
    edit = QPlainTextEdit()
    edit.setDocument(document)
    edit.resize(200, 100)
    edit.grab()
    self.assertEqual((kept[0].text(), kept[1].text()), ('one two', 'three'))
    self.assertEqual(lengths[0], 7)
    own.updateBlock.connect(kept.append)
    own.updateBlock.emit(document.lastBlock())
    self.assertEqual(kept[-1].text(), 'three')
    edit.setDocument(None)
    document.deleteLater()
    self._settle()
    for block in (kept[0], kept[1], kept[-1]):
      self._refuses('QTextDocument', block.text)

  def test_layout_of_block(self) -> None:
    """Tests the layout of a block as the text around it changes."""
    document = QTextDocument('one two\nthree four\nfive')
    block = document.findBlockByNumber(1)
    layout = block.layout()
    self.assertIs(block.layout(), layout)
    self.assertIs(document.findBlockByNumber(1).layout(), layout)
    engine = layout.engine()
    self.assertEqual(engine.text, '')
    self.assertEqual(engine.block.text(), 'three four')
    self.assertTrue(engine.hasFormats())
    before = engine.width(0, 5)
    QTextCursor(document.firstBlock()).insertText('new\nand\nnewer\n')
    self.assertEqual(engine.block.blockNumber(), 4)
    self.assertEqual(engine.width(0, 5), before)
    document.setPlainText('all new')
    self._refuses('removed this QTextLayout', layout.lineCount)
    self._refuses('removed this QTextLayout', engine.width, 0, 5)
    self.assertEqual(
        document.firstBlock().layout().engine().length(0), 7)

  def test_layouts_one_after_another(self) -> None:
    """Tests many layouts, each removed with its text: Qt makes the next one
    at the place of one before."""
    document, layouts = QTextDocument('one'), []
    for number in range(100):
      layouts.append(document.firstBlock().layout())
      document.setPlainText('text %d' % number)
    for layout in layouts:
      self._refuses('removed', layout.lineCount)
    self.assertEqual(document.firstBlock().layout().lineCount(), 0)

  def test_no_application(self) -> None:
    """Tests an empty text in a program with no application, where Qt asks
    the keyboard which way it writes and ends the program."""
    code = '''
from cutienator.QtGui import QTextCursor, QTextLayout
empty = QTextLayout('')
for what in (empty.engine().isRightToLeft,
             lambda: empty.rightCursorPosition(0),
             lambda: empty.leftCursorPosition(0),
             lambda: empty.engine().positionAfterVisualMovement(
                 0, QTextCursor.MoveOperation.Right)):
  try:
    what()
  except RuntimeError as error:
    assert 'QGuiApplication' in str(error), error
  else:
    raise SystemExit(3)
assert QTextLayout('abc').rightCursorPosition(1) == 2
assert not QTextLayout('abc').engine().isRightToLeft()
print('fine')
'''
    env = {**os.environ, 'PYTHONPATH': os.pathsep.join(sys.path)}
    for name in ('DISPLAY', 'WAYLAND_DISPLAY', 'XAUTHORITY'):
      env.pop(name, None)
    run = subprocess.run([sys.executable, '-B', '-c', code], env=env,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    self.assertEqual((run.returncode, run.stdout.strip()), (0, b'fine'),
                     run.stderr.decode()[-2000:])
