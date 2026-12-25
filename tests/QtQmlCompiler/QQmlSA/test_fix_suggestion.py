"""
TestFixSuggestion asks each function of FixSuggestion what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQmlCompiler.QQmlSA import FixSuggestion, SourceLocation

from tests.charon_test import CharonTest


class TestFixSuggestion(CharonTest):
  """The functions of FixSuggestion."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = FixSuggestion('Hello World', SourceLocation(2, 3, 5, 7))
    self.other = FixSuggestion('abcdefgh', SourceLocation())

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QString QQmlSA::FixSuggestion::description() const
    self.assertAnswer(one.description(), 'Hello World')
    self.assertAnswer(other.description(), 'abcdefgh')

  def test_location(self) -> None:
    """What 'location' answers."""
    one, other = self.one, self.other
    #  QQmlSA::SourceLocation QQmlSA::FixSuggestion::location() const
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

  def test_document_edits(self) -> None:
    """What 'documentEdits' answers."""
    one, other = self.one, self.other
    #  QList<DocumentEdit> QQmlSA::FixSuggestion::documentEdits() const
    self.assertEqual(len(one.documentEdits()), 0)
    self.assertEqual(len(other.documentEdits()), 0)

  def test_file_name(self) -> None:
    """What 'fileName' answers."""
    one, other = self.one, self.other
    #  QString QQmlSA::FixSuggestion::fileName() const
    self.assertAnswer(one.fileName(), '')
    self.assertAnswer(other.fileName(), '')

  def test_is_auto_applicable(self) -> None:
    """What 'isAutoApplicable' answers."""
    one, other = self.one, self.other
    #  bool QQmlSA::FixSuggestion::isAutoApplicable() const
    self.assertAnswer(one.isAutoApplicable(), False)
    self.assertAnswer(other.isAutoApplicable(), False)

  def test_set_file_name(self) -> None:
    """What 'setFileName' answers."""
    one, other = self.one, self.other
    #  void QQmlSA::FixSuggestion::setFileName(const QString &a0)
    one.setFileName('Hello World')
    self.assertAnswer(one.fileName(), 'Hello World')
    other.setFileName('abcdefgh')
    self.assertAnswer(other.fileName(), 'abcdefgh')

  def test_set_auto_applicable(self) -> None:
    """What 'setAutoApplicable' answers."""
    one, other = self.one, self.other
    #  void QQmlSA::FixSuggestion::setAutoApplicable(bool autoApplicable)
    one.setAutoApplicable(True)
    self.assertAnswer(one.isAutoApplicable(), True)
    other.setAutoApplicable(False)
    one.setAutoApplicable()
