"""
TestQTextBlockGroup asks each function of QTextBlockGroup what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QTextBlock, QTextBlockGroup
from cutienator.QtGui import QTextDocument, QTextList

from tests.charon_test import CharonTest


class TestQTextBlockGroup(CharonTest):
  """The functions of QTextBlockGroup."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextList(QTextDocument())
    self.other = QTextList(QTextDocument())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTextBlockGroup::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTextBlockGroup.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTextBlockGroup.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTextBlockGroup.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTextBlockGroup.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTextBlockGroup::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_block_list(self) -> None:
    """What 'blockList' answers."""
    one, other = self.one, self.other
    #  QList<QTextBlock> QTextBlockGroup::blockList() const
    self.assertEqual(len(one.blockList()), 0)
    self.assertEqual(len(other.blockList()), 0)

  def test_made(self) -> None:
    """What a new QTextBlockGroup answers."""
    #  QTextBlockGroup::QTextBlockGroup(QTextDocument *doc)
    doc3 = QTextDocument()
    made = QTextBlockGroup(doc3)
    doc4 = QTextDocument()
    made = QTextBlockGroup(doc4)

  def test_block_inserted(self) -> None:
    """What 'blockInserted' answers."""
    one, other = self.one, self.other
    #  void QTextBlockGroup::blockInserted(const QTextBlock &block)
    one.blockInserted(QTextBlock())
    self.assertEqual(len(one.blockList()), 1)
    other.blockInserted(QTextBlock())
    self.assertEqual(len(other.blockList()), 1)

  def test_block_format_changed(self) -> None:
    """What 'blockFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QTextBlockGroup::blockFormatChanged(const QTextBlock &block)
    one.blockFormatChanged(QTextBlock())
    other.blockFormatChanged(QTextBlock())

class TestQTextBlockGroupOfQt(TestQTextBlockGroup):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
