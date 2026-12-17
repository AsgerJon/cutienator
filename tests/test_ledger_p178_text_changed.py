"""
TestLedgerP178TextChanged tests a text block, a fragment, an iterator and a
cell of a table held while the text of their document is changed: one that
went with the change says so, where Qt reads memory that is gone, and one
that only moved goes on. Cured by hand on 2026-12-17 (the ledger's P178 and
P179).
What each test expects was first seen with Qt 6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QEvent
from cutienator.QtGui import QFont, QTextBlock, QTextCharFormat, QTextCursor
from cutienator.QtGui import QTextDocument, QTextFragment, QTextFrame
from cutienator.QtGui import QTextFrameFormat, QTextLayout, QTextListFormat
from cutienator.QtGui import QTextTableCell
from cutienator.QtWidgets import QApplication, QPlainTextDocumentLayout

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

HTML = ''.join('<p>one%d <b>two%d</b> three%d</p>' % (i, i, i)
               for i in range(6))
Keep = QTextCursor.MoveMode.KeepAnchor


class TestLedgerP178TextChanged(BaseTest):
  """Tests of what is held while a text is changed."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def _createDocument() -> QTextDocument:
    """Six blocks of three fragments each."""
    document = QTextDocument()
    document.setHtml(HTML)
    return document

  @staticmethod
  def _select(document: QTextDocument, start: int, end: int) -> QTextCursor:
    """A cursor with a part of the text selected."""
    cursor = QTextCursor(document)
    cursor.setPosition(start)
    cursor.setPosition(end, Keep)
    return cursor

  @classmethod
  def _remove(cls, block: QTextBlock) -> None:
    """Takes a block that is not the first out of its document."""
    start = block.position()
    cls._select(block.document(), start - 1, start + block.length() - 1
                ).removeSelectedText()

  @staticmethod
  def _bold() -> QTextCharFormat:
    """A format that is bold."""
    out = QTextCharFormat()
    out.setFontWeight(QFont.Weight.Bold)
    return out

  def _refuses(self, word: str, what: Any, *args: Any) -> None:
    """A call raises RuntimeError, with a word in what it says."""
    with self.assertRaises(RuntimeError) as context:
      what(*args)
    self.assertIn(word, str(context.exception))

  def _isGone(self, *parts: Any) -> None:
    """Each says it is not valid, and refuses to be read."""
    for part in parts:
      self.assertFalse(part.isValid())
      if isinstance(part, QTextTableCell):
        self._refuses('went with it', part.row)
      else:
        self._refuses('went with it', part.text)
        self._refuses('went with it', part.position)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  BLOCKS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_block_removed(self) -> None:
    """Tests a block taken out of its document, with its neighbors held."""
    document = self._createDocument()
    before, block, after = [
        document.findBlockByNumber(i) for i in (2, 3, 4)]
    self._remove(block)
    self._isGone(block)
    self.assertEqual(before.text(), 'one2 two2 three2')
    self.assertEqual(after.text(), 'one4 two4 three4')
    self.assertEqual(after.blockNumber(), 3)
    self.assertEqual(before.next(), after)
    for what in (block.next, block.previous, block.begin, block.layout,
                 block.charFormat, block.blockNumber, block.userData,
                 lambda: block.setUserState(1), lambda: 5 in block,
                 lambda: [*block], lambda: block < after,
                 lambda: after < block):
      self._refuses('went with it', what)

  def test_text_replaced(self) -> None:
    """Tests a block of a long text held while the text goes: Qt reads where
    its 3000th block was."""
    for change in (lambda: document.clear(),
                   lambda: document.setPlainText('other')):
      document = QTextDocument('\n'.join(map(str, range(3000))))
      last = document.lastBlock()
      copied = QTextBlock(last)
      piece, at = next(iter(last)), last.begin()
      change()
      self._isGone(last, copied, piece)
      self._refuses('went with it', at.atEnd)
      self._refuses('went with it', next, at)

  def test_block_moved(self) -> None:
    """Tests a block held while lines come and go above it."""
    document = self._createDocument()
    block = document.findBlockByNumber(4)
    QTextCursor(document).insertText('a\nb\nc\n')
    self.assertEqual((block.blockNumber(), block.text()),
                     (7, 'one4 two4 three4'))
    self._select(document, 0, document.findBlockByNumber(6).position()
                 ).removeSelectedText()
    self.assertEqual((block.blockNumber(), block.text()),
                     (1, 'one4 two4 three4'))
    self.assertTrue(block.isValid())

  def test_within_one_edit(self) -> None:
    """Tests a block removed between 'beginEditBlock' and 'endEditBlock',
    where 'document.revision()' says nothing of it."""
    document = self._createDocument()
    cursor = QTextCursor(document)
    cursor.beginEditBlock()
    block = document.findBlockByNumber(3)
    revision = document.revision()
    cursor.insertText('new\n')
    self._remove(block)
    self.assertEqual(document.revision(), revision)
    self._isGone(block)
    cursor.endEditBlock()
    self._isGone(block)

  def test_undone(self) -> None:
    """Tests a block that comes back by 'undo'."""
    document = self._createDocument()
    block = document.findBlockByNumber(3)
    self._remove(block)
    self._isGone(block)
    document.undo()
    self.assertTrue(block.isValid())
    self.assertEqual(block.text(), 'one3 two3 three3')

  def test_compared_and_copied(self) -> None:
    """Tests what reads nothing of the text: a block that is gone can be
    taken out of a list."""
    document = self._createDocument()
    blocks = [document.findBlockByNumber(i) for i in range(6)]
    block = blocks[3]
    self._remove(block)
    twin = copy.copy(block)
    self._isGone(twin)
    self.assertTrue(block == twin and not block != twin)
    self.assertFalse(any(block == each for each in blocks if each.isValid()))
    self.assertEqual(blocks.index(block), 3)
    blocks = [each for each in blocks if each.isValid()]
    self.assertEqual([each.blockNumber() for each in blocks], [*range(5)])

  def test_blocks_that_are_none(self) -> None:
    """Tests that a block Qt calls none stays one, and is not refused."""
    document = self._createDocument()
    last = document.lastBlock()
    for none in (QTextBlock(), last.next(), document.firstBlock().previous(),
                 document.findBlockByNumber(99)):
      self.assertFalse(none.isValid())
      self.assertEqual((none.text(), none.position()), ('', 0))
      self.assertEqual([*none], [])
      self.assertTrue(none.begin().atEnd())
    self.assertEqual(last.next().previous(), last)

  def test_handed_to_qt(self) -> None:
    """Tests a block that is gone as an argument."""
    document = self._createDocument()
    block = document.findBlockByNumber(3)
    made = QTextCursor(document).createList(QTextListFormat.Style.ListDisc)
    self._remove(block)
    for what in (QTextCursor, QTextLayout, made.add,
                 document.documentLayout().blockBoundingRect):
      self._refuses('went with it', what, block)

  def test_list_of_blocks(self) -> None:
    """Tests 'blockList()' read after the text was changed."""
    document = QTextDocument('\n'.join(map(str, range(300))))
    made = QTextCursor(document.lastBlock()).createList(
        QTextListFormat.Style.ListDisc)
    blocks = made.blockList()
    self.assertEqual([each.text() for each in blocks], ['299'])
    document.setPlainText('other')
    self.assertEqual([each.isValid() for each in blocks], [False])
    self.assertEqual(blocks[0].text(), '')
    document.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self._refuses('removed', lambda: blocks[0])

  def test_layout_of_own(self) -> None:
    """Tests 'QTextLayout(block)', which reads the text in the block."""
    document = QTextDocument('\n'.join(map(str, range(3000))))
    own = QTextLayout(document.lastBlock())
    own.beginLayout()
    line = own.createLine()
    line.setLineWidth(100)
    own.endLayout()
    self.assertEqual(line.textLength(), 4)
    QTextCursor(document).insertText('above\n')
    self.assertEqual(own.lineCount(), 1)
    document.setPlainText('other')
    for what in (own.beginLayout, own.lineCount, line.textLength,
                 lambda: line.cursorToX(2)):
      self._refuses('went with it', what)

  def test_kept_from_a_call(self) -> None:
    """Tests a block Qt lends a function of Python, which keeps it, and one
    that function has removed itself."""
    kept = []


    class Own(QPlainTextDocumentLayout):
      """A layout of Python, which keeps the blocks it is asked for."""

      def blockBoundingRect(self, block: QTextBlock) -> Any:
        """Qt asks where a block is."""
        out = super().blockBoundingRect(block)
        kept.append(block)
        if len(kept) > 1:
          document.clear()
        return out


    document = QTextDocument('\n'.join(map(str, range(3000))))
    own = Own(document)
    document.setDocumentLayout(own)
    #  A block C++ alone knows, as Qt hands one over.
    last = document.lastBlock()
    lent = Rituals.callFrom('QtGui', 'ritual_ZN10QTextBlockC1ERKS_',
                            last.uglySide.getAddress())
    ask = 'ritual_ZNK27QAbstractTextDocumentLayout17blockBoundingRectERK' \
          '10QTextBlock'
    own.uglySide.call(ask, lent)
    self.assertEqual((kept[0].text(), kept[0].blockNumber()), ('2999', 2999))
    own.uglySide.call(ask, lent)
    Rituals.callFrom('QtGui', 'ritual_ZN10QTextBlockD1Ev', lent)
    self._isGone(*kept)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  FRAGMENTS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_fragment_removed(self) -> None:
    """Tests a fragment whose text is taken out, and those beside it. Asking
    its length went on for ever."""
    document = self._createDocument()
    pieces = [*document.findBlockByNumber(3)]
    self._select(document, pieces[1].position(), pieces[2].position()
                 ).removeSelectedText()
    self._isGone(pieces[1])
    for what in (pieces[1].length, pieces[1].charFormat,
                 pieces[1].glyphRuns):
      self._refuses('went with it', what)
    self.assertEqual(pieces[2].text(), ' three3')
    #  The first one ended where the second began, which is nowhere now.
    self._isGone(pieces[0])

  def test_fragment_moved(self) -> None:
    """Tests fragments held while their block moves, and is joined with the
    one before it."""
    document = self._createDocument()
    block = document.findBlockByNumber(3)
    pieces = [*block]
    QTextCursor(document).insertText('a\nb\n')
    self.assertEqual([each.text() for each in pieces],
                     ['one3 ', 'two3', ' three3'])
    start = block.position()
    self.assertEqual(pieces[1].position(), start + 5)
    self._select(document, start - 1, start).removeSelectedText()
    self.assertFalse(block.isValid())
    self.assertEqual(pieces[1].text(), 'two3')
    self.assertTrue(pieces[1] == QTextFragment(pieces[1]))

  def test_fragments_formatted(self) -> None:
    """Tests fragments held while each is given one format: Qt joins those
    that are alike, after the one that comes next was read."""
    document = self._createDocument()
    read = []
    for piece in [*document.firstBlock()]:
      read.append(piece.text())
      start = piece.position()
      self._select(document, start, start + piece.length()).setCharFormat(
          self._bold())
    self.assertEqual(read, ['one0 ', 'two0', ' three0'])
    self.assertEqual([each.text() for each in document.firstBlock()],
                     ['one0 two0 three0'])

  def test_fragment_joined(self) -> None:
    """Tests a fragment Qt has joined with the one before it."""
    document = self._createDocument()
    first, second, third = document.firstBlock()
    start = second.position()
    self._select(document, start, start + second.length()).setCharFormat(
        first.charFormat())
    self._isGone(first, second)
    self.assertEqual(third.text(), ' three0')

  def test_fragment_parted(self) -> None:
    """Tests a fragment whose middle is given another format: it still lies
    between the same two places."""
    document = self._createDocument()
    piece = [*document.firstBlock()][1]
    start = piece.position()
    self._select(document, start + 1, start + 3).setCharFormat(
        QTextCharFormat())
    self.assertEqual((piece.text(), piece.length()), ('two0', 4))
    self.assertEqual([each.text() for each in document.firstBlock()],
                     ['one0 ', 't', 'wo', '0', ' three0'])

  def test_many_fragments(self) -> None:
    """Tests that every fragment of a long block is found."""
    document = QTextDocument()
    document.setHtml(''.join('a%d <b>b%d</b>' % (i, i) for i in range(150)))
    pieces = [*document.firstBlock()]
    self.assertEqual(len(pieces), 300)
    self.assertEqual(''.join(each.text() for each in pieces),
                     document.firstBlock().text())

  def test_glyph_runs(self) -> None:
    """Tests the glyphs of a fragment whose text was never laid out, which
    ended the program, and of one that was."""
    document = QTextDocument()
    document.setPlainText('one two')
    piece = next(iter(document.firstBlock()))
    self.assertEqual([*piece.glyphRuns()], [])
    document.size()
    self.assertEqual(sum(len(run.glyphIndexes())
                         for run in piece.glyphRuns()), 7)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  ITERATORS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_iterator_of_block(self) -> None:
    """Tests the iterator of a block that moves, and of one that goes."""
    document = self._createDocument()
    block = document.findBlockByNumber(3)
    at = block.begin()
    self.assertEqual(next(at).text(), 'one3 ')
    QTextCursor(document).insertText('a\nb\n')
    twin = copy.copy(at)
    self.assertTrue(twin == at and not twin != at)
    self.assertEqual([each.text() for each in twin], ['two3', ' three3'])
    self.assertTrue(twin.atEnd())
    self._remove(block)
    for what in (at.atEnd, at.fragment, lambda: next(at)):
      self._refuses("'for fragment in block' does", what)
    #  What ended the block that went ends the one before it now.
    self.assertTrue(twin.atEnd())

  def test_iterator_in_the_way_of_qt(self) -> None:
    """Tests 'it.fragment()' and the step after the change, as in C++: the
    piece the iterator stands at is joined with the one before."""
    document = self._createDocument()
    at = document.firstBlock().begin()
    with self.assertRaises(RuntimeError):
      while not at.atEnd():
        piece = at.fragment()
        start = piece.position()
        self._select(document, start, start + piece.length()
                     ).setCharFormat(self._bold())
        self._select(document, start, start + piece.length()
                     ).setCharFormat(QTextCharFormat())
        next(at)

  def test_end_of_block(self) -> None:
    """Tests 'fragment()' where there is none."""
    document = self._createDocument()
    for at in (document.firstBlock().end(), document.lastBlock().end(),
               QTextBlock.iterator(), QTextBlock().begin()):
      self.assertTrue(at.atEnd())
      self._refuses('at the end', at.fragment)
      self.assertEqual([*at], [])

  def test_iterator_of_frame(self) -> None:
    """Tests the iterator of a frame standing at a block that goes."""
    document = self._createDocument()
    at = document.rootFrame().begin()
    for _ in range(3):
      next(at)
    block = at.currentBlock()
    QTextCursor(document).insertText('a\nb\n')
    self.assertEqual(at.currentBlock(), block)
    self._remove(block)
    for what in (at.atEnd, at.currentBlock, lambda: next(at)):
      self._refuses('went with it', what)
    self.assertTrue(at == QTextFrame.iterator(at))

  def test_blocks_changed_on_the_way(self) -> None:
    """Tests going through a frame, each block changed or removed once the
    iterator is past it."""
    document = self._createDocument()
    for number, block in enumerate(document.rootFrame()):
      if number % 2:
        self._remove(block)
      else:
        QTextCursor(block).insertText('%d ' % number)
    self.assertEqual(document.toPlainText().split('\n'), [
        '%d one%d two%d three%d' % (i, i, i, i) for i in (0, 2, 4)])

  def test_frame_inside(self) -> None:
    """Tests the iterator standing at a frame that is removed."""
    document = QTextDocument()
    frame = QTextCursor(document).insertFrame(QTextFrameFormat())
    inner = frame.begin()
    at = document.rootFrame().begin()
    next(at)
    self.assertIs(at.currentFrame(), frame)
    self._select(document, frame.firstPosition() - 1,
                 frame.lastPosition() + 1).removeSelectedText()
    for what in (at.currentFrame, at.atEnd, lambda: next(at)):
      self._refuses('went with it', what)
    self._refuses('QTextFrame', inner.atEnd)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CELLS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _createTable(self) -> Any:
    """A table of four rows and three columns, each cell with its place."""
    document = QTextDocument()
    table = QTextCursor(document).insertTable(4, 3)
    for row in range(4):
      for column in range(3):
        table.cellAt(row, column).firstCursorPosition().insertText(
            '%d%d' % (row, column))
    return document, table

  def test_cell_moved(self) -> None:
    """Tests cells held while rows and columns come and go beside them."""
    document, table = self._createTable()
    cell = table.cellAt(2, 1)
    by = table.cellAt(cell.firstPosition())
    inside = cell.begin()
    table.insertRows(1, 2)
    table.insertColumns(0, 1)
    self.assertEqual((cell.row(), cell.column()), (4, 2))
    table.removeRows(0, 1)
    self.assertEqual((by.row(), by.column()), (3, 2))
    self.assertTrue(cell == by and cell.isValid())
    self.assertEqual([each.text() for each in inside], ['21'])

  def test_cell_removed(self) -> None:
    """Tests a cell whose row is removed, and the iterator through it."""
    document, table = self._createTable()
    cell, inside = table.cellAt(2, 1), table.cellAt(2, 1).begin()
    twin = QTextTableCell(cell)
    table.removeRows(2, 1)
    self._isGone(cell, twin)
    for what in (cell.column, cell.format, cell.begin, cell.rowSpan,
                 cell.firstPosition, cell.lastCursorPosition, inside.atEnd,
                 lambda: next(inside),
                 lambda: cell.setFormat(QTextCharFormat())):
      self._refuses('went with it', what)
    self.assertTrue(cell == twin)
    self.assertFalse(cell == table.cellAt(2, 1))

  def test_cell_that_is_none(self) -> None:
    """Tests a cell the table does not have, where Qt ended the program."""
    document, table = self._createTable()
    for none in (table.cellAt(9, 9), table.cellAt(-1, 0), QTextTableCell(),
                 table.cellAt(0)):
      self.assertFalse(none.isValid())
      for what in (none.row, none.format, none.begin, none.firstPosition):
        self._refuses('is none', what)
    self.assertTrue(table.cellAt(9, 9) == QTextTableCell())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT IS HELD # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_nothing_is_kept(self) -> None:
    """Tests that a document goes once the last part of it is let go."""
    gone = []
    document = QTextDocument()
    document.setHtml('<table><tr><td>a</td><td>b</td></tr></table>')
    table = document.rootFrame().childFrames()[0]
    document.destroyed.connect(lambda *_: gone.append(True))
    parts = [table.cellAt(0, 1), table.cellAt(0, 1).begin(),
             document.lastBlock().begin(), table.begin()]
    del document, table
    gc.collect()
    self.assertEqual(gone, [])
    self.assertTrue(parts[0].isValid())
    self.assertFalse(parts[1].atEnd())
    parts.clear()
    gc.collect()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.assertEqual(gone, [True])
