"""
TestQOpcUaX509ExtensionSubjectAlternativeName asks each function of
QOpcUaX509ExtensionSubjectAlternativeName what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaX509ExtensionSubjectAlternativeName

from tests.charon_test import CharonTest


class TestQOpcUaX509ExtensionSubjectAlternativeName(CharonTest):
  """The functions of QOpcUaX509ExtensionSubjectAlternativeName."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaX509ExtensionSubjectAlternativeName()
    self.other = QOpcUaX509ExtensionSubjectAlternativeName()

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaX509ExtensionSubjectAlternativeName::operator==(const
    #      QOpcUaX509ExtensionSubjectAlternativeName &rhs) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QOpcUaX509ExtensionSubjectAlternativeName(), True)

  def test_made(self) -> None:
    """What a new QOpcUaX509ExtensionSubjectAlternativeName answers."""
    one, other = self.one, self.other
    #  QOpcUaX509ExtensionSubjectAlternativeName::QOpcUaX509ExtensionSubjectA
    #      lternativeName()
    made = QOpcUaX509ExtensionSubjectAlternativeName()
    #  QOpcUaX509ExtensionSubjectAlternativeName::QOpcUaX509ExtensionSubjectA
    #      lternativeName(const QOpcUaX509ExtensionSubjectAlternativeName
    #      &a0)
    made = QOpcUaX509ExtensionSubjectAlternativeName(other)
    made = QOpcUaX509ExtensionSubjectAlternativeName(one)

  def test_add_entry(self) -> None:
    """What 'addEntry' answers."""
    one, other = self.one, self.other
    #  void QOpcUaX509ExtensionSubjectAlternativeName::addEntry(Type type,
    #      const QString &value)
    one.addEntry(
        QOpcUaX509ExtensionSubjectAlternativeName.Type.URI, 'Hello World')
    other.addEntry(
        QOpcUaX509ExtensionSubjectAlternativeName.Type.IP, 'abcdefgh')

  def test_entries(self) -> None:
    """What 'entries' answers."""
    one, other = self.one, self.other
    #  const QList<std::pair<Type, QString>>
    #      &QOpcUaX509ExtensionSubjectAlternativeName::entries() const
    self.assertAnswer(one.entries(), [])
    self.assertAnswer(other.entries(), [])
