"""
TestQPlaceSearchRequest asks each function of QPlaceSearchRequest what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QLocation, QPlaceCategory
from cutienator.QtLocation import QPlaceSearchRequest
from cutienator.QtPositioning import QGeoShape

from tests.charon_test import CharonTest


class TestQPlaceSearchRequest(CharonTest):
  """The functions of QPlaceSearchRequest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceSearchRequest()
    self.other = QPlaceSearchRequest()

  def test_search_term(self) -> None:
    """What 'searchTerm' answers."""
    one, other = self.one, self.other
    #  QString QPlaceSearchRequest::searchTerm() const
    self.assertAnswer(one.searchTerm(), '')
    self.assertAnswer(other.searchTerm(), '')

  def test_categories(self) -> None:
    """What 'categories' answers."""
    one, other = self.one, self.other
    #  QList<QPlaceCategory> QPlaceSearchRequest::categories() const
    self.assertEqual(len(one.categories()), 0)
    self.assertEqual(len(other.categories()), 0)

  def test_search_area(self) -> None:
    """What 'searchArea' answers."""
    one, other = self.one, self.other
    #  QGeoShape QPlaceSearchRequest::searchArea() const
    given = one.searchArea()
    self.assertIs(type(given), QGeoShape)
    given = other.searchArea()
    self.assertIs(type(given), QGeoShape)

  def test_recommendation_id(self) -> None:
    """What 'recommendationId' answers."""
    one, other = self.one, self.other
    #  QString QPlaceSearchRequest::recommendationId() const
    self.assertAnswer(one.recommendationId(), '')
    self.assertAnswer(other.recommendationId(), '')

  def test_search_context(self) -> None:
    """What 'searchContext' answers."""
    one, other = self.one, self.other
    #  QVariant QPlaceSearchRequest::searchContext() const
    self.assertAnswer(one.searchContext(), QVariant())
    self.assertAnswer(other.searchContext(), QVariant())

  def test_visibility_scope(self) -> None:
    """What 'visibilityScope' answers."""
    one, other = self.one, self.other
    #  QLocation::VisibilityScope QPlaceSearchRequest::visibilityScope()
    #      const
    self.assertAnswer(
        one.visibilityScope(),
        QLocation.VisibilityScope.UnspecifiedVisibility)
    self.assertAnswer(
        other.visibilityScope(),
        QLocation.VisibilityScope.UnspecifiedVisibility)

  def test_relevance_hint(self) -> None:
    """What 'relevanceHint' answers."""
    one, other = self.one, self.other
    #  RelevanceHint QPlaceSearchRequest::relevanceHint() const
    self.assertAnswer(
        one.relevanceHint(),
        QPlaceSearchRequest.RelevanceHint.UnspecifiedHint)
    self.assertAnswer(
        other.relevanceHint(),
        QPlaceSearchRequest.RelevanceHint.UnspecifiedHint)

  def test_limit(self) -> None:
    """What 'limit' answers."""
    one, other = self.one, self.other
    #  int QPlaceSearchRequest::limit() const
    self.assertAnswer(one.limit(), -1)
    self.assertAnswer(other.limit(), -1)

  def test_set_search_term(self) -> None:
    """What 'setSearchTerm' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchRequest::setSearchTerm(const QString &term)
    one.setSearchTerm('Hello World')
    self.assertAnswer(one.searchTerm(), 'Hello World')
    other.setSearchTerm('abcdefgh')
    self.assertAnswer(other.searchTerm(), 'abcdefgh')

  def test_set_category(self) -> None:
    """What 'setCategory' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchRequest::setCategory(const QPlaceCategory &category)
    one.setCategory(QPlaceCategory())
    other.setCategory(QPlaceCategory())

  def test_set_categories(self) -> None:
    """What 'setCategories' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchRequest::setCategories(const QList<QPlaceCategory>
    #      &categories)
    one.setCategories(
        QList[QPlaceCategory](
            [QPlaceCategory(), QPlaceCategory(), QPlaceCategory()]))
    self.assertEqual(len(one.categories()), 3)
    other.setCategories(
        QList[QPlaceCategory](
            [QPlaceCategory(), QPlaceCategory(), QPlaceCategory()]))
    self.assertEqual(len(other.categories()), 3)

  def test_set_search_area(self) -> None:
    """What 'setSearchArea' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchRequest::setSearchArea(const QGeoShape &area)
    one.setSearchArea(QGeoShape())
    other.setSearchArea(QGeoShape())

  def test_set_recommendation_id(self) -> None:
    """What 'setRecommendationId' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchRequest::setRecommendationId(const QString
    #      &recommendationId)
    one.setRecommendationId('Hello World')
    self.assertAnswer(one.recommendationId(), 'Hello World')
    other.setRecommendationId('abcdefgh')
    self.assertAnswer(other.recommendationId(), 'abcdefgh')

  def test_set_search_context(self) -> None:
    """What 'setSearchContext' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchRequest::setSearchContext(const QVariant &context)
    one.setSearchContext(QVariant(5))
    self.assertAnswer(one.searchContext(), QVariant(5))
    other.setSearchContext(QVariant('12'))
    self.assertAnswer(other.searchContext(), QVariant('12'))

  def test_set_visibility_scope(self) -> None:
    """What 'setVisibilityScope' answers."""
    one, other = self.one, self.other
    #  void
    #      QPlaceSearchRequest::setVisibilityScope(QLocation::VisibilityScope
    #      visibilityScopes)
    one.setVisibilityScope(QLocation.VisibilityScope.DeviceVisibility)
    self.assertAnswer(
        one.visibilityScope(), QLocation.VisibilityScope.DeviceVisibility)
    other.setVisibilityScope(QLocation.VisibilityScope.PublicVisibility)
    self.assertAnswer(
        other.visibilityScope(), QLocation.VisibilityScope.PublicVisibility)

  def test_set_relevance_hint(self) -> None:
    """What 'setRelevanceHint' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchRequest::setRelevanceHint(RelevanceHint hint)
    one.setRelevanceHint(QPlaceSearchRequest.RelevanceHint.DistanceHint)
    self.assertAnswer(
        one.relevanceHint(), QPlaceSearchRequest.RelevanceHint.DistanceHint)
    other.setRelevanceHint(
        QPlaceSearchRequest.RelevanceHint.LexicalPlaceNameHint)
    self.assertAnswer(
        other.relevanceHint(),
        QPlaceSearchRequest.RelevanceHint.LexicalPlaceNameHint)

  def test_set_limit(self) -> None:
    """What 'setLimit' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchRequest::setLimit(int limit)
    one.setLimit(2)
    self.assertAnswer(one.limit(), 2)
    other.setLimit(3)
    self.assertAnswer(other.limit(), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPlaceSearchRequest &lhs, const
    #      QPlaceSearchRequest &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPlaceSearchRequest(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPlaceSearchRequest &lhs, const
    #      QPlaceSearchRequest &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPlaceSearchRequest(), False)

  def test_made(self) -> None:
    """What a new QPlaceSearchRequest answers."""
    one, other = self.one, self.other
    #  QPlaceSearchRequest::QPlaceSearchRequest()
    made = QPlaceSearchRequest()
    #  QPlaceSearchRequest::QPlaceSearchRequest(const QPlaceSearchRequest
    #      &other)
    made = QPlaceSearchRequest(other)
    made = QPlaceSearchRequest(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchRequest::swap(QPlaceSearchRequest &other)
    one.swap(other)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchRequest::clear()
    one.clear()
    other.clear()
