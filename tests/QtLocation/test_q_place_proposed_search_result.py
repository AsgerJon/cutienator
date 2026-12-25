"""
TestQPlaceProposedSearchResult asks each function of
QPlaceProposedSearchResult what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceProposedSearchResult
from cutienator.QtLocation import QPlaceSearchRequest, QPlaceSearchResult

from tests.charon_test import CharonTest


class TestQPlaceProposedSearchResult(CharonTest):
  """The functions of QPlaceProposedSearchResult."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceProposedSearchResult()
    self.other = QPlaceProposedSearchResult()

  def test_search_request(self) -> None:
    """What 'searchRequest' answers."""
    one, other = self.one, self.other
    #  QPlaceSearchRequest QPlaceProposedSearchResult::searchRequest() const
    given = one.searchRequest()
    self.assertIs(type(given), QPlaceSearchRequest)
    given = other.searchRequest()
    self.assertIs(type(given), QPlaceSearchRequest)

  def test_set_search_request(self) -> None:
    """What 'setSearchRequest' answers."""
    one, other = self.one, self.other
    #  void QPlaceProposedSearchResult::setSearchRequest(const
    #      QPlaceSearchRequest &request)
    one.setSearchRequest(QPlaceSearchRequest())
    other.setSearchRequest(QPlaceSearchRequest())

  def test_made(self) -> None:
    """What a new QPlaceProposedSearchResult answers."""
    one, other = self.one, self.other
    #  QPlaceProposedSearchResult::QPlaceProposedSearchResult()
    made = QPlaceProposedSearchResult()
    #  QPlaceProposedSearchResult::QPlaceProposedSearchResult(const
    #      QPlaceProposedSearchResult &other)
    made = QPlaceProposedSearchResult(other)
    made = QPlaceProposedSearchResult(one)
    #  QPlaceProposedSearchResult::QPlaceProposedSearchResult(const
    #      QPlaceSearchResult &other)
    made = QPlaceProposedSearchResult(QPlaceSearchResult())
    made = QPlaceProposedSearchResult(QPlaceSearchResult())
