"""
TestQHelpSearchResult asks each function of QHelpSearchResult what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtHelp import QHelpSearchResult
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHelpSearchResult(CharonTest):
  """The functions of QHelpSearchResult."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHelpSearchResult(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        'Hello World',
        'abcdefgh')
    self.other = QHelpSearchResult()

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QString QHelpSearchResult::title() const
    self.assertAnswer(one.title(), 'Hello World')
    self.assertAnswer(other.title(), '')

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QHelpSearchResult::url() const
    self.assertAnswer(
        one.url(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(other.url(), QUrl())

  def test_snippet(self) -> None:
    """What 'snippet' answers."""
    one, other = self.one, self.other
    #  QString QHelpSearchResult::snippet() const
    self.assertAnswer(one.snippet(), 'abcdefgh')
    self.assertAnswer(other.snippet(), '')

  def test_made(self) -> None:
    """What a new QHelpSearchResult answers."""
    one, other = self.one, self.other
    #  QHelpSearchResult::QHelpSearchResult()
    made = QHelpSearchResult()
    self.assertAnswer(made.title(), '')
    self.assertAnswer(made.url(), QUrl())
    self.assertAnswer(made.snippet(), '')
    #  QHelpSearchResult::QHelpSearchResult(const QHelpSearchResult &other)
    made = QHelpSearchResult(other)
    self.assertAnswer(made.title(), '')
    self.assertAnswer(made.url(), QUrl())
    self.assertAnswer(made.snippet(), '')
    made = QHelpSearchResult(one)
    #  QHelpSearchResult::QHelpSearchResult(const QUrl &url, const QString
    #      &title, const QString &snippet)
    made = QHelpSearchResult(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        'Hello World',
        'abcdefgh')
    made = QHelpSearchResult(
        QUrl('file:///home/me/notes.txt'), 'abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.title(), 'abcdefgh')
    self.assertAnswer(made.url(), QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(made.snippet(), 'x=1; y=2')
