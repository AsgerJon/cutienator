"""
TestQXmlStreamEntityResolver asks each function of QXmlStreamEntityResolver
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QXmlStreamEntityResolver

from tests.charon_test import CharonTest


class TestQXmlStreamEntityResolver(CharonTest):
  """The functions of QXmlStreamEntityResolver."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlStreamEntityResolver()
    self.other = QXmlStreamEntityResolver()

  def test_made(self) -> None:
    """What a new QXmlStreamEntityResolver answers."""
    #  QXmlStreamEntityResolver::QXmlStreamEntityResolver()
    made = QXmlStreamEntityResolver()

  def test_resolve_entity(self) -> None:
    """What 'resolveEntity' answers."""
    one, other = self.one, self.other
    #  QString QXmlStreamEntityResolver::resolveEntity(const QString
    #      &publicId, const QString &systemId)
    self.assertAnswer(one.resolveEntity('Hello World', 'abcdefgh'), '')
    self.assertAnswer(other.resolveEntity('abcdefgh', 'x=1; y=2'), '')

  def test_resolve_undeclared_entity(self) -> None:
    """What 'resolveUndeclaredEntity' answers."""
    one, other = self.one, self.other
    #  QString QXmlStreamEntityResolver::resolveUndeclaredEntity(const
    #      QString &name)
    self.assertAnswer(one.resolveUndeclaredEntity('Hello World'), '')
    self.assertAnswer(other.resolveUndeclaredEntity('abcdefgh'), '')

class TestQXmlStreamEntityResolverOfQt(TestQXmlStreamEntityResolver):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
