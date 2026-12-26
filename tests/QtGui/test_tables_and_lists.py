"""
TestTablesAndLists writes tables, lists and frames into a text, changes them
and takes that back. By hand: a cell, a list and a frame stand for nothing
until they lie in a text.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from cutienator.QtCore import QUrl, QVariant, Qt
from cutienator.QtGui import QColor, QFont, QGuiApplication, QImage
from cutienator.QtGui import QTextBlockGroup, QTextBlockUserData
from cutienator.QtGui import QTextCharFormat, QTextCursor, QTextDocument
from cutienator.QtGui import QTextFrame, QTextFrameFormat
from cutienator.QtGui import QTextFrameLayoutData, QTextListFormat
from cutienator.QtGui import QTextObject, QTextTable, QTextTableCell

from tests.in_folder import InFolder

RED = QColor(255, 0, 0)
KIND = QTextDocument.ResourceType


class Loading(QTextDocument):
  """Notes what it is to load, and hands it on."""

  def __init__(self) -> None:
    """Nothing is asked yet."""
    super().__init__()
    self.asked = []  # type: List[Any]

  def loadResource(self, kind: int, name: QUrl) -> QVariant:
    """Hands it on."""
    self.asked.append((kind, name.toString()))
    return super().loadResource(kind, name)


class TestTablesAndLists(InFolder):
  """QTextTable, QTextTableCell, QTextList, QTextBlockGroup, QTextObject,
  QTextFrame, QTextBlock and QTextDocument."""

  @classmethod
  def setUpClass(cls) -> None:
    """Fonts need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def table(self, rows: int = 3, columns: int = 3) -> QTextTable:
    """Gives a table whose cells say where they are."""
    self.document = QTextDocument()
    one = QTextCursor(self.document).insertTable(rows, columns)
    for row in range(rows):
      for column in range(columns):
        one.cellAt(row, column).firstCursorPosition().insertText(
            '%d%d' % (row, column))
    return one

  @staticmethod
  def words(cell: QTextTableCell) -> str:
    """Gives what a cell says."""
    cursor = cell.firstCursorPosition()
    cursor.setPosition(
        cell.lastPosition(), QTextCursor.MoveMode.KeepAnchor)
    return cursor.selectedText()

  def test_cells(self) -> None:
    """Where a cell lies, and what it looks like."""
    table = self.table()
    one, other = table.cellAt(1, 1), table.cellAt(1, 2)
    self.assertEqual((one.rowSpan(), one.columnSpan()), (1, 1))
    self.assertEqual(one.lastPosition() - one.firstPosition(), 2)
    self.assertEqual(one.lastCursorPosition().position(), one.lastPosition())
    #  Between two cells there is one sign, which begins the second.
    self.assertEqual(other.firstPosition(), one.lastPosition() + 1)
    self.assertTrue(one != other)
    self.assertFalse(one != table.cellAt(1, 1))
    self.assertTrue(one == table.cellAt(1, 1))
    blocks, at = [], one.begin()
    while at != one.end():
      blocks.append(at.currentBlock().text())
      next(at)
    self.assertEqual(blocks, ['11'])
    before = one.tableCellFormatIndex()
    form = QTextCharFormat()
    form.setBackground(RED)
    one.setFormat(form)
    self.assertEqual(one.format().background().color(), RED)
    self.assertNotEqual(one.tableCellFormatIndex(), before)
    self.assertEqual(self.document.allFormats()[
        one.tableCellFormatIndex()].background().color(), RED)
    self.assertNotEqual(other.format().background().color(), RED)
    self.assertEqual(self.words(one), '11')

  def test_changed_tables(self) -> None:
    """Made larger and smaller, joined and split."""
    table = self.table()
    table.appendColumns(2)
    self.assertEqual((table.rows(), table.columns()), (3, 5))
    self.assertEqual(self.words(table.cellAt(2, 2)), '22')
    self.assertEqual(self.words(table.cellAt(2, 4)), '')
    table.resize(4, 2)
    self.assertEqual((table.rows(), table.columns()), (4, 2))
    self.assertEqual(self.words(table.cellAt(2, 1)), '21')
    table.resize(2, 3)
    self.assertEqual((table.rows(), table.columns()), (2, 3))
    cursor = table.cellAt(0, 0).firstCursorPosition()
    cursor.setPosition(table.cellAt(1, 1).lastPosition(),
                       QTextCursor.MoveMode.KeepAnchor)
    table.mergeCells(cursor)
    one = table.cellAt(1, 1)
    self.assertEqual((one.row(), one.column()), (0, 0))
    self.assertEqual((one.rowSpan(), one.columnSpan()), (2, 2))
    for word in ('00', '01', '10', '11'):
      self.assertIn(word, self.words(one))
    self.assertEqual(table.cellAt(1, 2).rowSpan(), 1)
    table.splitCell(0, 0, 2, 1)
    self.assertEqual((table.cellAt(0, 0).rowSpan(),
                      table.cellAt(0, 0).columnSpan()), (2, 1))
    self.assertEqual(table.cellAt(1, 1).column(), 1)
    self.assertEqual(self.words(table.cellAt(1, 1)), '')

  def listed(self) -> Any:
    """Gives a list of three lines."""
    self.document = QTextDocument()
    cursor = QTextCursor(self.document)
    one = cursor.insertList(QTextListFormat.Style.ListDecimal)
    cursor.insertText('one\ntwo\nthree')
    return one

  def test_lists(self) -> None:
    """A list is written with other signs, and loses a line."""
    one, style = self.listed(), QTextListFormat.Style
    self.assertEqual(one.count(), 3)
    self.assertEqual(one.itemText(one.item(1)), '2.')
    form = one.format()
    form.setStyle(style.ListUpperRoman)
    one.setFormat(form)
    self.assertEqual(one.format().style(), style.ListUpperRoman)
    self.assertEqual(one.itemText(one.item(1)), 'II.')
    form.setStyle(style.ListLowerAlpha)
    #  The same, as what all things in a text have in common.
    QTextObject.setFormat(one, form)
    self.assertEqual(one.itemText(one.item(1)), 'b.')
    block = one.item(1)
    QTextBlockGroup.blockRemoved(one, block)
    self.assertEqual(one.count(), 2)
    self.assertEqual(
        [one.item(at).text() for at in range(2)], ['one', 'three'])
    self.assertEqual(one.itemNumber(block), -1)
    self.assertEqual(one.itemText(self.document.lastBlock()), 'b.')

  def test_blocks(self) -> None:
    """Which way a paragraph is written, and what a program keeps by it."""
    document = QTextDocument('hay\n\u05d0\u05d1')
    way = Qt.LayoutDirection
    self.assertEqual(
        [document.findBlockByNumber(at).textDirection() for at in range(2)],
        [way.LeftToRight, way.RightToLeft])

    class Note(QTextBlockUserData):
      """What the program keeps."""

    note, block = Note(), document.firstBlock()
    note.word = 'needle'
    self.assertIsNone(block.userData())
    block.setUserData(note)
    self.assertIs(document.firstBlock().userData(), note)
    self.assertEqual(document.firstBlock().userData().word, 'needle')
    self.assertIsNone(document.lastBlock().userData())

  def test_frames(self) -> None:
    """A frame keeps what a layout has to say of it, and is what a walk
    through it goes through."""

    class Place(QTextFrameLayoutData):
      """What a layout keeps."""

    document = QTextDocument('before')
    document.setLayoutEnabled(False)
    frame = QTextCursor(document).insertFrame(QTextFrameFormat())
    data = Place()
    self.assertIsNone(frame.layoutData())
    frame.setLayoutData(data)
    self.assertIs(frame.layoutData(), data)
    root = document.rootFrame()
    self.assertIs(frame.begin().parentFrame(), frame)
    self.assertIs(root.begin().parentFrame(), root)
    self.assertIsNone(QTextFrame.iterator().parentFrame())
    self.assertIn(frame, [at for at in root if isinstance(at, QTextFrame)])

  def test_taken_back(self) -> None:
    """A change is taken back and made again, and the cursor goes where it
    was made."""
    document, places = QTextDocument('hay stack'), []
    other = QTextCursor(document)
    document.cursorPositionChanged.connect(
        lambda cursor: places.append(cursor.position()))
    writer = QTextCursor(document)
    writer.setPosition(4)
    writer.insertText('needle ')
    self.assertEqual(document.toPlainText(), 'hay needle stack')
    self.assertIn(11, places)
    document.undo(other)
    self.assertEqual(document.toPlainText(), 'hay stack')
    self.assertEqual(other.position(), 4)
    other.setPosition(0)
    document.redo(other)
    self.assertEqual(document.toPlainText(), 'hay needle stack')
    self.assertEqual(other.position(), 11)

  def test_told_of_a_cursor(self) -> None:
    """The signal of a cursor hands over one at the same place."""
    document, told = QTextDocument('hay'), []
    document.cursorPositionChanged.connect(
        lambda cursor: told.append((cursor.position(), cursor.anchor())))
    cursor = QTextCursor(document)
    cursor.setPosition(1)
    cursor.setPosition(3, QTextCursor.MoveMode.KeepAnchor)
    document.cursorPositionChanged.emit(cursor)
    self.assertEqual(told, [(3, 1)])

  def test_loaded(self) -> None:
    """What a text needs from elsewhere: a text of a program is asked, and
    has Qt read the file; so does a text Qt made."""
    self.write('hay.css', b'p { color: red }')
    small = QImage(5, 4, QImage.Format.Format_RGB32)
    small.fill(RED)
    self.assertTrue(small.save('hay.png'))
    one = Loading()
    one.setBaseUrl(QUrl.fromLocalFile('%s/' % self.folder))
    name = QUrl.fromLocalFile('%s/hay.png' % self.folder)
    given = one.resource(KIND.ImageResource.value, QUrl('hay.png')).value()
    self.assertEqual(
        one.asked, [(KIND.ImageResource.value, name.toString())])
    self.assertEqual((given.width(), given.height()), (5, 4))
    made = QTextDocument('hay').clone()
    sheet = QUrl.fromLocalFile('%s/hay.css' % self.folder)
    self.assertEqual(bytes(made.loadResource(
        KIND.StyleSheetResource.value, sheet).value()), b'p { color: red }')
    self.assertFalse(made.loadResource(
        KIND.StyleSheetResource.value, QUrl('none.css')).isValid())
    self.assertEqual(made.loadResource(
        KIND.ImageResource.value, name).value().width(), 5)

  def test_drawn_in_a_font(self) -> None:
    """The format of a cell is the one its words are written in."""
    table, form = self.table(1, 2), QTextCharFormat()
    form.setFont(QFont('Serif', 33))
    table.cellAt(0, 1).setFormat(form)
    self.assertEqual(table.cellAt(0, 1).format().fontPointSize(), 33.0)
    self.assertNotEqual(table.cellAt(0, 0).format().fontPointSize(), 33.0)
