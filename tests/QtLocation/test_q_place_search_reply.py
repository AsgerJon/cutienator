"""
TestQPlaceSearchReply asks each function of QPlaceSearchReply what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceReply, QPlaceSearchReply
from cutienator.QtLocation import QPlaceSearchRequest, QPlaceSearchResult

from tests.charon_test import CharonTest


class TestQPlaceSearchReply(CharonTest):
  """The functions of QPlaceSearchReply."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceSearchReply()
    self.other = QPlaceSearchReply()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPlaceSearchReply::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPlaceSearchReply.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPlaceSearchReply.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPlaceSearchReply.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPlaceSearchReply.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPlaceSearchReply::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QPlaceReply::Type QPlaceSearchReply::type() const
    self.assertAnswer(one.type(), QPlaceReply.Type.SearchReply)
    self.assertAnswer(other.type(), QPlaceReply.Type.SearchReply)

  def test_results(self) -> None:
    """What 'results' answers."""
    one, other = self.one, self.other
    #  QList<QPlaceSearchResult> QPlaceSearchReply::results() const
    self.assertEqual(len(one.results()), 0)
    self.assertEqual(len(other.results()), 0)

  def test_request(self) -> None:
    """What 'request' answers."""
    one, other = self.one, self.other
    #  QPlaceSearchRequest QPlaceSearchReply::request() const
    given = one.request()
    self.assertIs(type(given), QPlaceSearchRequest)
    given = other.request()
    self.assertIs(type(given), QPlaceSearchRequest)

  def test_previous_page_request(self) -> None:
    """What 'previousPageRequest' answers."""
    one, other = self.one, self.other
    #  QPlaceSearchRequest QPlaceSearchReply::previousPageRequest() const
    given = one.previousPageRequest()
    self.assertIs(type(given), QPlaceSearchRequest)
    given = other.previousPageRequest()
    self.assertIs(type(given), QPlaceSearchRequest)

  def test_next_page_request(self) -> None:
    """What 'nextPageRequest' answers."""
    one, other = self.one, self.other
    #  QPlaceSearchRequest QPlaceSearchReply::nextPageRequest() const
    given = one.nextPageRequest()
    self.assertIs(type(given), QPlaceSearchRequest)
    given = other.nextPageRequest()
    self.assertIs(type(given), QPlaceSearchRequest)

  def test_set_results(self) -> None:
    """What 'setResults' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchReply::setResults(const QList<QPlaceSearchResult>
    #      &results)
    one.setResults(
        QList[QPlaceSearchResult](
            [
                QPlaceSearchResult(),
                QPlaceSearchResult(),
                QPlaceSearchResult()]))
    self.assertEqual(len(one.results()), 3)
    other.setResults(
        QList[QPlaceSearchResult](
            [
                QPlaceSearchResult(),
                QPlaceSearchResult(),
                QPlaceSearchResult()]))
    self.assertEqual(len(other.results()), 3)

  def test_set_request(self) -> None:
    """What 'setRequest' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchReply::setRequest(const QPlaceSearchRequest &request)
    one.setRequest(QPlaceSearchRequest())
    other.setRequest(QPlaceSearchRequest())

  def test_set_previous_page_request(self) -> None:
    """What 'setPreviousPageRequest' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchReply::setPreviousPageRequest(const
    #      QPlaceSearchRequest &previous)
    one.setPreviousPageRequest(QPlaceSearchRequest())
    other.setPreviousPageRequest(QPlaceSearchRequest())

  def test_set_next_page_request(self) -> None:
    """What 'setNextPageRequest' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchReply::setNextPageRequest(const QPlaceSearchRequest
    #      &next)
    one.setNextPageRequest(QPlaceSearchRequest())
    other.setNextPageRequest(QPlaceSearchRequest())

  def test_made(self) -> None:
    """What a new QPlaceSearchReply answers."""
    #  QPlaceSearchReply::QPlaceSearchReply(QObject *parent)
    parent = QObject()
    made = QPlaceSearchReply(parent)
    parent2 = QObject()
    made = QPlaceSearchReply(parent2)
    made = QPlaceSearchReply()

class TestQPlaceSearchReplyOfQt(TestQPlaceSearchReply):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
