"""
TestQXmlLexicalHandler asks each function of QXmlLexicalHandler what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore5Compat import QXmlDefaultHandler, QXmlLexicalHandler

from tests.charon_test import CharonTest


class TestQXmlLexicalHandler(CharonTest):
  """The functions of QXmlLexicalHandler."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlDefaultHandler()
    self.other = QXmlDefaultHandler()

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QXmlLexicalHandler::errorString() const
    self.assertAnswer(one.errorString(), 'error triggered by consumer')
    self.assertAnswer(other.errorString(), 'error triggered by consumer')

  def test_end_dtd(self) -> None:
    """What 'endDTD' answers."""
    one, other = self.one, self.other
    #  bool QXmlLexicalHandler::endDTD()
    self.assertAnswer(one.endDTD(), True)
    self.assertAnswer(other.endDTD(), True)

  def test_end_entity(self) -> None:
    """What 'endEntity' answers."""
    one, other = self.one, self.other
    #  bool QXmlLexicalHandler::endEntity(const QString &name)
    self.assertAnswer(one.endEntity('Hello World'), True)
    self.assertAnswer(other.endEntity('abcdefgh'), True)
    self.assertAnswer(one.endEntity('x=1; y=2'), True)
    self.assertAnswer(other.endEntity('Hello World'), True)

  def test_start_cdata(self) -> None:
    """What 'startCDATA' answers."""
    one, other = self.one, self.other
    #  bool QXmlLexicalHandler::startCDATA()
    self.assertAnswer(one.startCDATA(), True)
    self.assertAnswer(other.startCDATA(), True)

  def test_end_cdata(self) -> None:
    """What 'endCDATA' answers."""
    one, other = self.one, self.other
    #  bool QXmlLexicalHandler::endCDATA()
    self.assertAnswer(one.endCDATA(), True)
    self.assertAnswer(other.endCDATA(), True)

  def test_comment(self) -> None:
    """What 'comment' answers."""
    one, other = self.one, self.other
    #  bool QXmlLexicalHandler::comment(const QString &ch)
    self.assertAnswer(one.comment('Hello World'), True)
    self.assertAnswer(other.comment('abcdefgh'), True)
    self.assertAnswer(one.comment('x=1; y=2'), True)
    self.assertAnswer(other.comment('Hello World'), True)

class TestQXmlLexicalHandlerOfQt(TestQXmlLexicalHandler):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
