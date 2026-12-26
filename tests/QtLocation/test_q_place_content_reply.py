"""
TestQPlaceContentReply asks each function of QPlaceContentReply what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceContentReply, QPlaceContentRequest
from cutienator.QtLocation import QPlaceReply

from tests.charon_test import CharonTest


class TestQPlaceContentReply(CharonTest):
  """The functions of QPlaceContentReply."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceContentReply()
    self.other = QPlaceContentReply()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPlaceContentReply::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPlaceContentReply.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPlaceContentReply.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPlaceContentReply.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPlaceContentReply.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPlaceContentReply::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QPlaceReply::Type QPlaceContentReply::type() const
    self.assertAnswer(one.type(), QPlaceReply.Type.ContentReply)
    self.assertAnswer(other.type(), QPlaceReply.Type.ContentReply)

  def test_total_count(self) -> None:
    """What 'totalCount' answers."""
    one, other = self.one, self.other
    #  int QPlaceContentReply::totalCount() const
    self.assertAnswer(one.totalCount(), 0)
    self.assertAnswer(other.totalCount(), 0)

  def test_request(self) -> None:
    """What 'request' answers."""
    one, other = self.one, self.other
    #  QPlaceContentRequest QPlaceContentReply::request() const
    given = one.request()
    self.assertIs(type(given), QPlaceContentRequest)
    given = other.request()
    self.assertIs(type(given), QPlaceContentRequest)

  def test_previous_page_request(self) -> None:
    """What 'previousPageRequest' answers."""
    one, other = self.one, self.other
    #  QPlaceContentRequest QPlaceContentReply::previousPageRequest() const
    given = one.previousPageRequest()
    self.assertIs(type(given), QPlaceContentRequest)
    given = other.previousPageRequest()
    self.assertIs(type(given), QPlaceContentRequest)

  def test_next_page_request(self) -> None:
    """What 'nextPageRequest' answers."""
    one, other = self.one, self.other
    #  QPlaceContentRequest QPlaceContentReply::nextPageRequest() const
    given = one.nextPageRequest()
    self.assertIs(type(given), QPlaceContentRequest)
    given = other.nextPageRequest()
    self.assertIs(type(given), QPlaceContentRequest)

  def test_set_total_count(self) -> None:
    """What 'setTotalCount' answers."""
    one, other = self.one, self.other
    #  void QPlaceContentReply::setTotalCount(int total)
    one.setTotalCount(2)
    self.assertAnswer(one.totalCount(), 2)
    other.setTotalCount(3)
    self.assertAnswer(other.totalCount(), 3)

  def test_set_request(self) -> None:
    """What 'setRequest' answers."""
    one, other = self.one, self.other
    #  void QPlaceContentReply::setRequest(const QPlaceContentRequest
    #      &request)
    one.setRequest(QPlaceContentRequest())
    other.setRequest(QPlaceContentRequest())

  def test_set_previous_page_request(self) -> None:
    """What 'setPreviousPageRequest' answers."""
    one, other = self.one, self.other
    #  void QPlaceContentReply::setPreviousPageRequest(const
    #      QPlaceContentRequest &previous)
    one.setPreviousPageRequest(QPlaceContentRequest())
    other.setPreviousPageRequest(QPlaceContentRequest())

  def test_set_next_page_request(self) -> None:
    """What 'setNextPageRequest' answers."""
    one, other = self.one, self.other
    #  void QPlaceContentReply::setNextPageRequest(const QPlaceContentRequest
    #      &next)
    one.setNextPageRequest(QPlaceContentRequest())
    other.setNextPageRequest(QPlaceContentRequest())

  def test_made(self) -> None:
    """What a new QPlaceContentReply answers."""
    #  QPlaceContentReply::QPlaceContentReply(QObject *parent)
    parent = QObject()
    made = QPlaceContentReply(parent)
    parent2 = QObject()
    made = QPlaceContentReply(parent2)
    made = QPlaceContentReply()

class TestQPlaceContentReplyOfQt(TestQPlaceContentReply):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
