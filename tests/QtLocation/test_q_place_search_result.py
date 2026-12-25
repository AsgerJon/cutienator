"""
TestQPlaceSearchResult asks each function of QPlaceSearchResult what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceIcon, QPlaceSearchResult

from tests.charon_test import CharonTest


class TestQPlaceSearchResult(CharonTest):
  """The functions of QPlaceSearchResult."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceSearchResult()
    self.other = QPlaceSearchResult()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  SearchResultType QPlaceSearchResult::type() const
    self.assertAnswer(
        one.type(), QPlaceSearchResult.SearchResultType.UnknownSearchResult)
    self.assertAnswer(
        other.type(),
        QPlaceSearchResult.SearchResultType.UnknownSearchResult)

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QString QPlaceSearchResult::title() const
    self.assertAnswer(one.title(), '')
    self.assertAnswer(other.title(), '')

  def test_icon(self) -> None:
    """What 'icon' answers."""
    one, other = self.one, self.other
    #  QPlaceIcon QPlaceSearchResult::icon() const
    given = one.icon()
    self.assertIs(type(given), QPlaceIcon)
    given = other.icon()
    self.assertIs(type(given), QPlaceIcon)

  def test_set_title(self) -> None:
    """What 'setTitle' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchResult::setTitle(const QString &title)
    one.setTitle('Hello World')
    self.assertAnswer(one.title(), 'Hello World')
    other.setTitle('abcdefgh')
    self.assertAnswer(other.title(), 'abcdefgh')

  def test_set_icon(self) -> None:
    """What 'setIcon' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchResult::setIcon(const QPlaceIcon &icon)
    one.setIcon(QPlaceIcon())
    other.setIcon(QPlaceIcon())

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QPlaceSearchResult::operator==(const QPlaceSearchResult &other)
    #      const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPlaceSearchResult(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QPlaceSearchResult::operator!=(const QPlaceSearchResult &other)
    #      const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPlaceSearchResult(), False)

  def test_made(self) -> None:
    """What a new QPlaceSearchResult answers."""
    one, other = self.one, self.other
    #  QPlaceSearchResult::QPlaceSearchResult()
    made = QPlaceSearchResult()
    #  QPlaceSearchResult::QPlaceSearchResult(const QPlaceSearchResult
    #      &other)
    made = QPlaceSearchResult(other)
    made = QPlaceSearchResult(one)
