"""
TestQTextObject asks each function of QTextObject what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QTextBlockGroup, QTextDocument
from cutienator.QtGui import QTextFormat, QTextObject

from tests.charon_test import CharonTest


class TestQTextObject(CharonTest):
  """The functions of QTextObject."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextBlockGroup(QTextDocument())
    self.other = QTextBlockGroup(QTextDocument())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTextObject::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTextObject.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTextObject.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTextObject.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTextObject.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTextObject::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QTextFormat QTextObject::format() const
    given = one.format()
    self.assertIs(type(given), QTextFormat)
    given = other.format()
    self.assertIs(type(given), QTextFormat)

  def test_format_index(self) -> None:
    """What 'formatIndex' answers."""
    one, other = self.one, self.other
    #  int QTextObject::formatIndex() const
    self.assertAnswer(one.formatIndex(), -1)
    self.assertAnswer(other.formatIndex(), -1)

  def test_document(self) -> None:
    """What 'document' answers."""
    one, other = self.one, self.other
    #  QTextDocument *QTextObject::document() const
    self.assertIs(type(one.document()), QTextDocument)
    self.assertIs(type(other.document()), QTextDocument)

  def test_object_index(self) -> None:
    """What 'objectIndex' answers."""
    one, other = self.one, self.other
    #  int QTextObject::objectIndex() const
    self.assertAnswer(one.objectIndex(), -1)
    self.assertAnswer(other.objectIndex(), -1)

  def test_made(self) -> None:
    """What a new QTextObject answers."""
    #  QTextObject::QTextObject(QTextDocument *doc)
    doc3 = QTextDocument()
    made = QTextObject(doc3)
    doc4 = QTextDocument()
    made = QTextObject(doc4)
