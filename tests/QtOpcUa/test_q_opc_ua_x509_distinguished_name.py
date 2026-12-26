"""
TestQOpcUaX509DistinguishedName asks each function of
QOpcUaX509DistinguishedName what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaX509DistinguishedName

from tests.charon_test import CharonTest


class TestQOpcUaX509DistinguishedName(CharonTest):
  """The functions of QOpcUaX509DistinguishedName."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaX509DistinguishedName()
    self.other = QOpcUaX509DistinguishedName()

  def test_type_to_oid(self) -> None:
    """What 'typeToOid' answers."""
    #  QString QOpcUaX509DistinguishedName::typeToOid(Type type)
    self.assertAnswer(
        QOpcUaX509DistinguishedName.typeToOid(
            QOpcUaX509DistinguishedName.Type.CountryName),
        '2.5.4.6')
    self.assertAnswer(
        QOpcUaX509DistinguishedName.typeToOid(
            QOpcUaX509DistinguishedName.Type.OrganizationName),
        '2.5.4.10')

  def test_entry(self) -> None:
    """What 'entry' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaX509DistinguishedName::entry(Type type) const
    self.assertAnswer(
        one.entry(QOpcUaX509DistinguishedName.Type.CountryName), '')
    self.assertAnswer(
        other.entry(QOpcUaX509DistinguishedName.Type.OrganizationName), '')

  def test_set_entry(self) -> None:
    """What 'setEntry' answers."""
    one, other = self.one, self.other
    #  void QOpcUaX509DistinguishedName::setEntry(Type type, const QString
    #      &value)
    one.setEntry(QOpcUaX509DistinguishedName.Type.CountryName, 'Hello World')
    other.setEntry(
        QOpcUaX509DistinguishedName.Type.OrganizationName, 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaX509DistinguishedName::operator==(const
    #      QOpcUaX509DistinguishedName &rhs) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaX509DistinguishedName(), True)

  def test_made(self) -> None:
    """What a new QOpcUaX509DistinguishedName answers."""
    one, other = self.one, self.other
    #  QOpcUaX509DistinguishedName::QOpcUaX509DistinguishedName()
    made = QOpcUaX509DistinguishedName()
    #  QOpcUaX509DistinguishedName::QOpcUaX509DistinguishedName(const
    #      QOpcUaX509DistinguishedName &a0)
    made = QOpcUaX509DistinguishedName(other)
    made = QOpcUaX509DistinguishedName(one)
