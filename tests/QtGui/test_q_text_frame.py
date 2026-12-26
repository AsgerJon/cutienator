"""
TestQTextFrame asks each function of QTextFrame what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QVariant, Qt
from cutienator.QtGui import QBrush, QColor, QGuiApplication, QTextCursor
from cutienator.QtGui import QTextDocument, QTextFrame, QTextFrameFormat
from cutienator.QtGui import QTextTable

from tests.charon_test import CharonTest


class TestQTextFrame(CharonTest):
  """The functions of QTextFrame."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextTable(QTextDocument())
    self.other = QTextTable(QTextDocument())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTextFrame::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTextFrame.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTextFrame.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTextFrame.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTextFrame.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTextFrame::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_frame_format(self) -> None:
    """What 'frameFormat' answers."""
    one, other = self.one, self.other
    #  QTextFrameFormat QTextFrame::frameFormat() const
    given = one.frameFormat()
    self.assertIs(type(given), QTextFrameFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(
        given.borderBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        given.borderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_None)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.type(), -1)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.isFrameFormat(), False)
    given = other.frameFormat()
    self.assertIs(type(given), QTextFrameFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(
        given.borderBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        given.borderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_None)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.type(), -1)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.isFrameFormat(), False)

  def test_first_cursor_position(self) -> None:
    """What 'firstCursorPosition' answers."""
    one, other = self.one, self.other
    #  QTextCursor QTextFrame::firstCursorPosition() const
    given = one.firstCursorPosition()
    self.assertIs(type(given), QTextCursor)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.position(), 0)
    self.assertAnswer(given.anchor(), 0)
    self.assertAnswer(given.selectionStart(), 0)
    self.assertAnswer(given.selectionEnd(), 0)
    self.assertAnswer(given.atBlockStart(), True)
    self.assertAnswer(given.atBlockEnd(), True)
    self.assertAnswer(given.atStart(), True)
    self.assertAnswer(given.atEnd(), True)
    given = other.firstCursorPosition()
    self.assertIs(type(given), QTextCursor)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.position(), 0)
    self.assertAnswer(given.anchor(), 0)
    self.assertAnswer(given.selectionStart(), 0)
    self.assertAnswer(given.selectionEnd(), 0)
    self.assertAnswer(given.atBlockStart(), True)
    self.assertAnswer(given.atBlockEnd(), True)
    self.assertAnswer(given.atStart(), True)
    self.assertAnswer(given.atEnd(), True)

  def test_last_cursor_position(self) -> None:
    """What 'lastCursorPosition' answers."""
    one, other = self.one, self.other
    #  QTextCursor QTextFrame::lastCursorPosition() const
    given = one.lastCursorPosition()
    self.assertIs(type(given), QTextCursor)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.position(), 0)
    self.assertAnswer(given.anchor(), 0)
    self.assertAnswer(given.selectionStart(), 0)
    self.assertAnswer(given.selectionEnd(), 0)
    self.assertAnswer(given.atBlockStart(), True)
    self.assertAnswer(given.atBlockEnd(), True)
    self.assertAnswer(given.atStart(), True)
    self.assertAnswer(given.atEnd(), True)
    given = other.lastCursorPosition()
    self.assertIs(type(given), QTextCursor)
    self.assertAnswer(given.isNull(), False)
    self.assertAnswer(given.position(), 0)
    self.assertAnswer(given.anchor(), 0)
    self.assertAnswer(given.selectionStart(), 0)
    self.assertAnswer(given.selectionEnd(), 0)
    self.assertAnswer(given.atBlockStart(), True)
    self.assertAnswer(given.atBlockEnd(), True)
    self.assertAnswer(given.atStart(), True)
    self.assertAnswer(given.atEnd(), True)

  def test_first_position(self) -> None:
    """What 'firstPosition' answers."""
    one, other = self.one, self.other
    #  int QTextFrame::firstPosition() const
    self.assertAnswer(one.firstPosition(), 0)
    self.assertAnswer(other.firstPosition(), 0)

  def test_last_position(self) -> None:
    """What 'lastPosition' answers."""
    one, other = self.one, self.other
    #  int QTextFrame::lastPosition() const
    self.assertAnswer(one.lastPosition(), 0)
    self.assertAnswer(other.lastPosition(), 0)

  def test_layout_data(self) -> None:
    """What 'layoutData' answers."""
    one, other = self.one, self.other
    #  QTextFrameLayoutData *QTextFrame::layoutData() const
    self.assertIsNone(one.layoutData())
    self.assertIsNone(other.layoutData())

  def test_child_frames(self) -> None:
    """What 'childFrames' answers."""
    one, other = self.one, self.other
    #  QList<QTextFrame *> QTextFrame::childFrames() const
    self.assertEqual(len(one.childFrames()), 0)
    self.assertEqual(len(other.childFrames()), 0)

  def test_parent_frame(self) -> None:
    """What 'parentFrame' answers."""
    one, other = self.one, self.other
    #  QTextFrame *QTextFrame::parentFrame() const
    self.assertIsNone(one.parentFrame())
    self.assertIsNone(other.parentFrame())

  def test_made(self) -> None:
    """What a new QTextFrame answers."""
    #  QTextFrame::QTextFrame(QTextDocument *doc)
    doc3 = QTextDocument()
    made = QTextFrame(doc3)
    doc4 = QTextDocument()
    made = QTextFrame(doc4)
