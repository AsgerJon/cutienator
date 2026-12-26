"""
TestQXmlDTDHandler asks each function of QXmlDTDHandler what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore5Compat import QXmlDTDHandler, QXmlDefaultHandler

from tests.charon_test import CharonTest


class TestQXmlDTDHandler(CharonTest):
  """The functions of QXmlDTDHandler."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlDefaultHandler()
    self.other = QXmlDefaultHandler()

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QXmlDTDHandler::errorString() const
    self.assertAnswer(one.errorString(), 'error triggered by consumer')
    self.assertAnswer(other.errorString(), 'error triggered by consumer')

  def test_notation_decl(self) -> None:
    """What 'notationDecl' answers."""
    one, other = self.one, self.other
    #  bool QXmlDTDHandler::notationDecl(const QString &name, const QString
    #      &publicId, const QString &systemId)
    self.assertAnswer(
        one.notationDecl('Hello World', 'abcdefgh', 'x=1; y=2'), True)
    self.assertAnswer(
        other.notationDecl('abcdefgh', 'x=1; y=2', 'Hello World'), True)
    self.assertAnswer(
        one.notationDecl('x=1; y=2', 'Hello World', 'abcdefgh'), True)
    self.assertAnswer(
        other.notationDecl('Hello World', 'abcdefgh', 'x=1; y=2'), True)

  def test_unparsed_entity_decl(self) -> None:
    """What 'unparsedEntityDecl' answers."""
    one, other = self.one, self.other
    #  bool QXmlDTDHandler::unparsedEntityDecl(const QString &name, const
    #      QString &publicId, const QString &systemId, const QString
    #      &notationName)
    self.assertAnswer(
        one.unparsedEntityDecl(
            'Hello World', 'abcdefgh', 'x=1; y=2', 'Hello World'),
        True)
    self.assertAnswer(
        other.unparsedEntityDecl(
            'abcdefgh', 'x=1; y=2', 'Hello World', 'abcdefgh'),
        True)
    self.assertAnswer(
        one.unparsedEntityDecl(
            'x=1; y=2', 'Hello World', 'abcdefgh', 'x=1; y=2'),
        True)
    self.assertAnswer(
        other.unparsedEntityDecl(
            'Hello World', 'abcdefgh', 'x=1; y=2', 'Hello World'),
        True)

class TestQXmlDTDHandlerOfQt(TestQXmlDTDHandler):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
