"""
TestQXmlDeclHandler asks each function of QXmlDeclHandler what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore5Compat import QXmlDeclHandler, QXmlDefaultHandler

from tests.charon_test import CharonTest


class TestQXmlDeclHandler(CharonTest):
  """The functions of QXmlDeclHandler."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlDefaultHandler()
    self.other = QXmlDefaultHandler()

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QXmlDeclHandler::errorString() const
    self.assertAnswer(one.errorString(), 'error triggered by consumer')
    self.assertAnswer(other.errorString(), 'error triggered by consumer')

  def test_attribute_decl(self) -> None:
    """What 'attributeDecl' answers."""
    one, other = self.one, self.other
    #  bool QXmlDeclHandler::attributeDecl(const QString &eName, const
    #      QString &aName, const QString &type, const QString &valueDefault,
    #      const QString &value)
    self.assertAnswer(
        one.attributeDecl(
            'Hello World',
            'abcdefgh',
            'x=1; y=2',
            'Hello World',
            'abcdefgh'),
        True)
    self.assertAnswer(
        other.attributeDecl(
            'abcdefgh', 'x=1; y=2', 'Hello World', 'abcdefgh', 'x=1; y=2'),
        True)
    self.assertAnswer(
        one.attributeDecl(
            'x=1; y=2',
            'Hello World',
            'abcdefgh',
            'x=1; y=2',
            'Hello World'),
        True)
    self.assertAnswer(
        other.attributeDecl(
            'Hello World',
            'abcdefgh',
            'x=1; y=2',
            'Hello World',
            'abcdefgh'),
        True)

  def test_internal_entity_decl(self) -> None:
    """What 'internalEntityDecl' answers."""
    one, other = self.one, self.other
    #  bool QXmlDeclHandler::internalEntityDecl(const QString &name, const
    #      QString &value)
    self.assertAnswer(
        one.internalEntityDecl('Hello World', 'abcdefgh'), True)
    self.assertAnswer(other.internalEntityDecl('abcdefgh', 'x=1; y=2'), True)
    self.assertAnswer(
        one.internalEntityDecl('x=1; y=2', 'Hello World'), True)
    self.assertAnswer(
        other.internalEntityDecl('Hello World', 'abcdefgh'), True)

  def test_external_entity_decl(self) -> None:
    """What 'externalEntityDecl' answers."""
    one, other = self.one, self.other
    #  bool QXmlDeclHandler::externalEntityDecl(const QString &name, const
    #      QString &publicId, const QString &systemId)
    self.assertAnswer(
        one.externalEntityDecl('Hello World', 'abcdefgh', 'x=1; y=2'), True)
    self.assertAnswer(
        other.externalEntityDecl('abcdefgh', 'x=1; y=2', 'Hello World'),
        True)
    self.assertAnswer(
        one.externalEntityDecl('x=1; y=2', 'Hello World', 'abcdefgh'), True)
    self.assertAnswer(
        other.externalEntityDecl('Hello World', 'abcdefgh', 'x=1; y=2'),
        True)

class TestQXmlDeclHandlerOfQt(TestQXmlDeclHandler):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
