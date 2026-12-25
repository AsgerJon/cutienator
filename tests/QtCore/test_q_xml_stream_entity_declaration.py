"""
TestQXmlStreamEntityDeclaration asks each function of
QXmlStreamEntityDeclaration what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QXmlStreamEntityDeclaration

from tests.charon_test import CharonTest


class TestQXmlStreamEntityDeclaration(CharonTest):
  """The functions of QXmlStreamEntityDeclaration."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXmlStreamEntityDeclaration()
    self.other = QXmlStreamEntityDeclaration()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamEntityDeclaration::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_notation_name(self) -> None:
    """What 'notationName' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamEntityDeclaration::notationName() const
    self.assertAnswer(one.notationName(), '')
    self.assertAnswer(other.notationName(), '')

  def test_system_id(self) -> None:
    """What 'systemId' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamEntityDeclaration::systemId() const
    self.assertAnswer(one.systemId(), '')
    self.assertAnswer(other.systemId(), '')

  def test_public_id(self) -> None:
    """What 'publicId' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamEntityDeclaration::publicId() const
    self.assertAnswer(one.publicId(), '')
    self.assertAnswer(other.publicId(), '')

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QStringView QXmlStreamEntityDeclaration::value() const
    self.assertAnswer(one.value(), '')
    self.assertAnswer(other.value(), '')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QXmlStreamEntityDeclaration &lhs, const
    #      QXmlStreamEntityDeclaration &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QXmlStreamEntityDeclaration(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QXmlStreamEntityDeclaration &lhs, const
    #      QXmlStreamEntityDeclaration &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QXmlStreamEntityDeclaration(), False)

  def test_made(self) -> None:
    """What a new QXmlStreamEntityDeclaration answers."""
    one, other = self.one, self.other
    #  QXmlStreamEntityDeclaration::QXmlStreamEntityDeclaration()
    made = QXmlStreamEntityDeclaration()
    #  QXmlStreamEntityDeclaration::QXmlStreamEntityDeclaration(const
    #      QXmlStreamEntityDeclaration &other)
    made = QXmlStreamEntityDeclaration(other)
    made = QXmlStreamEntityDeclaration(one)
