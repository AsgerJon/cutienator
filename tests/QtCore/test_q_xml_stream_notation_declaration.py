"""
TestQXmlStreamNotationDeclaration asks each function of
QXmlStreamNotationDeclaration what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QXmlStreamNotationDeclaration

from tests.charon_test import CharonTest


class TestQXmlStreamNotationDeclaration(CharonTest):
  """The functions of QXmlStreamNotationDeclaration."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlStreamNotationDeclaration()
    self.other = QXmlStreamNotationDeclaration()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamNotationDeclaration::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_system_id(self) -> None:
    """What 'systemId' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamNotationDeclaration::systemId() const
    self.assertAnswer(one.systemId(), '')
    self.assertAnswer(other.systemId(), '')

  def test_public_id(self) -> None:
    """What 'publicId' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamNotationDeclaration::publicId() const
    self.assertAnswer(one.publicId(), '')
    self.assertAnswer(other.publicId(), '')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QXmlStreamNotationDeclaration &lhs, const
    #      QXmlStreamNotationDeclaration &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QXmlStreamNotationDeclaration(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QXmlStreamNotationDeclaration &lhs, const
    #      QXmlStreamNotationDeclaration &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QXmlStreamNotationDeclaration(), False)

  def test_made(self) -> None:
    """What a new QXmlStreamNotationDeclaration answers."""
    one, other = self.one, self.other
    #  QXmlStreamNotationDeclaration::QXmlStreamNotationDeclaration()
    made = QXmlStreamNotationDeclaration()
    #  QXmlStreamNotationDeclaration::QXmlStreamNotationDeclaration(const
    #      QXmlStreamNotationDeclaration &other)
    made = QXmlStreamNotationDeclaration(other)
    made = QXmlStreamNotationDeclaration(one)
