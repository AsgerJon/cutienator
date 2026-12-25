"""
TestQHttpMultiPart asks each function of QHttpMultiPart what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QObject
from cutienator.QtNetwork import QHttpMultiPart, QHttpPart

from tests.charon_test import CharonTest


class TestQHttpMultiPart(CharonTest):
  """The functions of QHttpMultiPart."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHttpMultiPart()
    self.other = QHttpMultiPart()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHttpMultiPart::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QHttpMultiPart.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QHttpMultiPart.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QHttpMultiPart.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHttpMultiPart.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHttpMultiPart::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_set_content_type(self) -> None:
    """What 'setContentType' answers."""
    one, other = self.one, self.other
    #  void QHttpMultiPart::setContentType(ContentType contentType)
    one.setContentType(QHttpMultiPart.ContentType.RelatedType)
    other.setContentType(QHttpMultiPart.ContentType.AlternativeType)

  def test_set_boundary(self) -> None:
    """What 'setBoundary' answers."""
    one, other = self.one, self.other
    #  void QHttpMultiPart::setBoundary(const QByteArray &boundary)
    one.setBoundary(QByteArray(b'Hello World'))
    self.assertAnswer(one.boundary(), QByteArray(b'Hello World'))
    other.setBoundary(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.boundary(), QByteArray(b'abcdefgh'))

  def test_made(self) -> None:
    """What a new QHttpMultiPart answers."""
    #  QHttpMultiPart::QHttpMultiPart(QObject *parent)
    parent = QObject()
    made = QHttpMultiPart(parent)
    parent2 = QObject()
    made = QHttpMultiPart(parent2)
    made = QHttpMultiPart()
    #  QHttpMultiPart::QHttpMultiPart(ContentType contentType, QObject
    #      *parent)
    parent3 = QObject()
    made = QHttpMultiPart(QHttpMultiPart.ContentType.RelatedType, parent3)
    parent4 = QObject()
    made = QHttpMultiPart(
        QHttpMultiPart.ContentType.AlternativeType, parent4)
    made = QHttpMultiPart(QHttpMultiPart.ContentType.RelatedType)

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QHttpMultiPart::append(const QHttpPart &httpPart)
    one.append(QHttpPart())
    other.append(QHttpPart())
