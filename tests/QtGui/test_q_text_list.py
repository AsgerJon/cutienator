"""
TestQTextList asks each function of QTextList what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QVariant
from cutienator.QtGui import QGuiApplication, QTextBlock, QTextDocument
from cutienator.QtGui import QTextList, QTextListFormat

from tests.charon_test import CharonTest


class TestQTextList(CharonTest):
  """The functions of QTextList."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextList(QTextDocument())
    self.other = QTextList(QTextDocument())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTextList::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTextList.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTextList.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTextList.tr('Hello World'), 'Hello World')
    self.assertAnswer(QTextList.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTextList::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QTextList::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_item(self) -> None:
    """What 'item' answers."""
    one, other = self.one, self.other
    #  QTextBlock QTextList::item(int i) const
    given = one.item(2)
    self.assertIs(type(given), QTextBlock)
    given = other.item(3)
    self.assertIs(type(given), QTextBlock)

  def test_item_number(self) -> None:
    """What 'itemNumber' answers."""
    one, other = self.one, self.other
    #  int QTextList::itemNumber(const QTextBlock &a0) const
    self.assertAnswer(one.itemNumber(QTextBlock()), -1)
    self.assertAnswer(other.itemNumber(QTextBlock()), -1)

  def test_item_text(self) -> None:
    """What 'itemText' answers."""
    one, other = self.one, self.other
    #  QString QTextList::itemText(const QTextBlock &a0) const
    self.assertAnswer(one.itemText(QTextBlock()), '')
    self.assertAnswer(other.itemText(QTextBlock()), '')

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QTextListFormat QTextList::format() const
    given = one.format()
    self.assertIs(type(given), QTextListFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.indent(), 0)
    self.assertAnswer(given.start(), 0)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.type(), -1)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.isListFormat(), False)
    given = other.format()
    self.assertIs(type(given), QTextListFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.indent(), 0)
    self.assertAnswer(given.start(), 0)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.type(), -1)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.isListFormat(), False)

  def test_made(self) -> None:
    """What a new QTextList answers."""
    #  QTextList::QTextList(QTextDocument *doc)
    doc3 = QTextDocument()
    made = QTextList(doc3)
    doc4 = QTextDocument()
    made = QTextList(doc4)

  def test_remove_item(self) -> None:
    """What 'removeItem' answers."""
    one, other = self.one, self.other
    #  void QTextList::removeItem(int i)
    one.removeItem(2)
    other.removeItem(3)
