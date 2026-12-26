"""
TestQPlaceContentRequest asks each function of QPlaceContentRequest what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceContent, QPlaceContentRequest

from tests.charon_test import CharonTest


class TestQPlaceContentRequest(CharonTest):
  """The functions of QPlaceContentRequest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceContentRequest()
    self.other = QPlaceContentRequest()

  def test_content_type(self) -> None:
    """What 'contentType' answers."""
    one, other = self.one, self.other
    #  QPlaceContent::Type QPlaceContentRequest::contentType() const
    self.assertAnswer(one.contentType(), QPlaceContent.Type.NoType)
    self.assertAnswer(other.contentType(), QPlaceContent.Type.NoType)

  def test_place_id(self) -> None:
    """What 'placeId' answers."""
    one, other = self.one, self.other
    #  QString QPlaceContentRequest::placeId() const
    self.assertAnswer(one.placeId(), '')
    self.assertAnswer(other.placeId(), '')

  def test_content_context(self) -> None:
    """What 'contentContext' answers."""
    one, other = self.one, self.other
    #  QVariant QPlaceContentRequest::contentContext() const
    self.assertAnswer(one.contentContext(), QVariant())
    self.assertAnswer(other.contentContext(), QVariant())

  def test_limit(self) -> None:
    """What 'limit' answers."""
    one, other = self.one, self.other
    #  int QPlaceContentRequest::limit() const
    self.assertAnswer(one.limit(), -1)
    self.assertAnswer(other.limit(), -1)

  def test_set_content_type(self) -> None:
    """What 'setContentType' answers."""
    one, other = self.one, self.other
    #  void QPlaceContentRequest::setContentType(QPlaceContent::Type type)
    one.setContentType(QPlaceContent.Type.ImageType)
    self.assertAnswer(one.contentType(), QPlaceContent.Type.ImageType)
    other.setContentType(QPlaceContent.Type.CustomType)
    self.assertAnswer(other.contentType(), QPlaceContent.Type.CustomType)

  def test_set_place_id(self) -> None:
    """What 'setPlaceId' answers."""
    one, other = self.one, self.other
    #  void QPlaceContentRequest::setPlaceId(const QString &identifier)
    one.setPlaceId('Hello World')
    self.assertAnswer(one.placeId(), 'Hello World')
    other.setPlaceId('abcdefgh')
    self.assertAnswer(other.placeId(), 'abcdefgh')

  def test_set_content_context(self) -> None:
    """What 'setContentContext' answers."""
    one, other = self.one, self.other
    #  void QPlaceContentRequest::setContentContext(const QVariant &context)
    one.setContentContext(QVariant(5))
    self.assertAnswer(one.contentContext(), QVariant(5))
    other.setContentContext(QVariant('12'))
    self.assertAnswer(other.contentContext(), QVariant('12'))

  def test_set_limit(self) -> None:
    """What 'setLimit' answers."""
    one, other = self.one, self.other
    #  void QPlaceContentRequest::setLimit(int limit)
    one.setLimit(2)
    self.assertAnswer(one.limit(), 2)
    other.setLimit(3)
    self.assertAnswer(other.limit(), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPlaceContentRequest &lhs, const
    #      QPlaceContentRequest &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPlaceContentRequest(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPlaceContentRequest &lhs, const
    #      QPlaceContentRequest &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPlaceContentRequest(), False)

  def test_made(self) -> None:
    """What a new QPlaceContentRequest answers."""
    one, other = self.one, self.other
    #  QPlaceContentRequest::QPlaceContentRequest()
    made = QPlaceContentRequest()
    #  QPlaceContentRequest::QPlaceContentRequest(const QPlaceContentRequest
    #      &other)
    made = QPlaceContentRequest(other)
    made = QPlaceContentRequest(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPlaceContentRequest::swap(QPlaceContentRequest &other)
    one.swap(other)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QPlaceContentRequest::clear()
    one.clear()
    other.clear()
