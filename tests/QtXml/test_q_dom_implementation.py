"""
TestQDomImplementation asks each function of QDomImplementation what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomDocument, QDomDocumentType
from cutienator.QtXml import QDomImplementation

from tests.charon_test import CharonTest


class TestQDomImplementation(CharonTest):
  """The functions of QDomImplementation."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomImplementation()
    self.other = QDomImplementation()

  def test_invalid_data_policy(self) -> None:
    """What 'invalidDataPolicy' answers."""
    #  InvalidDataPolicy QDomImplementation::invalidDataPolicy()
    self.assertAnswer(
        QDomImplementation.invalidDataPolicy(),
        QDomImplementation.InvalidDataPolicy.ReturnNullNode)

  def test_has_feature(self) -> None:
    """What 'hasFeature' answers."""
    one, other = self.one, self.other
    #  bool QDomImplementation::hasFeature(const QString &feature, const
    #      QString &version) const
    self.assertAnswer(one.hasFeature('Hello World', 'abcdefgh'), False)
    self.assertAnswer(other.hasFeature('abcdefgh', 'x=1; y=2'), False)
    self.assertAnswer(one.hasFeature('x=1; y=2', 'Hello World'), False)
    self.assertAnswer(other.hasFeature('Hello World', 'abcdefgh'), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QDomImplementation::operator==(const QDomImplementation &other)
    #      const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QDomImplementation(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QDomImplementation::operator!=(const QDomImplementation &other)
    #      const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QDomImplementation(), False)

  def test_made(self) -> None:
    """What a new QDomImplementation answers."""
    one, other = self.one, self.other
    #  QDomImplementation::QDomImplementation()
    made = QDomImplementation()
    #  QDomImplementation::QDomImplementation(const QDomImplementation
    #      &implementation)
    made = QDomImplementation(other)
    made = QDomImplementation(one)

  def test_create_document_type(self) -> None:
    """What 'createDocumentType' answers."""
    one, other = self.one, self.other
    #  QDomDocumentType QDomImplementation::createDocumentType(const QString
    #      &qName, const QString &publicId, const QString &systemId)
    given = one.createDocumentType('Hello World', 'abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDomDocumentType)
    given = other.createDocumentType('abcdefgh', 'x=1; y=2', 'Hello World')
    self.assertIs(type(given), QDomDocumentType)
    self.assertAnswer(given.name(), 'abcdefgh')
    self.assertAnswer(given.publicId(), 'x=1; y=2')
    self.assertAnswer(given.systemId(), 'Hello World')
    self.assertAnswer(given.nodeName(), 'abcdefgh')
    self.assertAnswer(given.isDocumentType(), True)
    self.assertAnswer(given.isNull(), False)

  def test_create_document(self) -> None:
    """What 'createDocument' answers."""
    one, other = self.one, self.other
    #  QDomDocument QDomImplementation::createDocument(const QString &nsURI,
    #      const QString &qName, const QDomDocumentType &doctype)
    given = one.createDocument('Hello World', 'abcdefgh', QDomDocumentType())
    self.assertIs(type(given), QDomDocument)
    self.assertAnswer(given.hasChildNodes(), True)
    self.assertAnswer(given.nodeName(), '#document')
    self.assertAnswer(given.isDocument(), True)
    self.assertAnswer(given.isNull(), False)
    given = other.createDocument('abcdefgh', 'x=1; y=2', QDomDocumentType())
    self.assertIs(type(given), QDomDocument)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QDomImplementation::isNull()
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)
