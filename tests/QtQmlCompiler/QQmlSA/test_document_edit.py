"""
TestDocumentEdit asks each function of DocumentEdit what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQmlCompiler.QQmlSA import DocumentEdit, SourceLocation

from tests.charon_test import CharonTest


class TestDocumentEdit(CharonTest):
  """The functions of DocumentEdit."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = DocumentEdit(
        'Hello World', SourceLocation(2, 3, 5, 7), 'abcdefgh')
    self.other = DocumentEdit('abcdefgh', SourceLocation(), 'x=1; y=2')

  def test_filename(self) -> None:
    """What 'filename' answers."""
    one, other = self.one, self.other
    #  QString QQmlSA::DocumentEdit::filename() const
    self.assertAnswer(one.filename(), 'Hello World')
    self.assertAnswer(other.filename(), 'abcdefgh')

  def test_location(self) -> None:
    """What 'location' answers."""
    one, other = self.one, self.other
    #  SourceLocation QQmlSA::DocumentEdit::location() const
    given = one.location()
    self.assertIs(type(given), SourceLocation)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.begin(), 2)
    self.assertAnswer(given.end(), 5)
    self.assertAnswer(given.offset(), 2)
    self.assertAnswer(given.length(), 3)
    self.assertAnswer(given.startLine(), 5)
    self.assertAnswer(given.startColumn(), 7)
    given = other.location()
    self.assertIs(type(given), SourceLocation)

  def test_replacement(self) -> None:
    """What 'replacement' answers."""
    one, other = self.one, self.other
    #  QString QQmlSA::DocumentEdit::replacement() const
    self.assertAnswer(one.replacement(), 'abcdefgh')
    self.assertAnswer(other.replacement(), 'x=1; y=2')

  def test_made(self) -> None:
    """What a new DocumentEdit answers."""
    #  QQmlSA::DocumentEdit::DocumentEdit(const QString &filename, const
    #      SourceLocation &location, const QString &replacement)
    made = DocumentEdit(
        'Hello World', SourceLocation(2, 3, 5, 7), 'abcdefgh')
    made = DocumentEdit('abcdefgh', SourceLocation(), 'x=1; y=2')
    self.assertAnswer(made.filename(), 'abcdefgh')
    self.assertAnswer(made.replacement(), 'x=1; y=2')
