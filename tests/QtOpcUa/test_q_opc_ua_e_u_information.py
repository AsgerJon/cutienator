"""
TestQOpcUaEUInformation asks each function of QOpcUaEUInformation what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaEUInformation, QOpcUaLocalizedText

from tests.charon_test import CharonTest


class TestQOpcUaEUInformation(CharonTest):
  """The functions of QOpcUaEUInformation."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaEUInformation()
    self.other = QOpcUaEUInformation()

  def test_namespace_uri(self) -> None:
    """What 'namespaceUri' answers."""
    one, other = self.one, self.other
    #  QString QOpcUaEUInformation::namespaceUri() const
    self.assertAnswer(one.namespaceUri(), '')
    self.assertAnswer(other.namespaceUri(), '')

  def test_unit_id(self) -> None:
    """What 'unitId' answers."""
    one, other = self.one, self.other
    #  qint32 QOpcUaEUInformation::unitId() const
    self.assertAnswer(one.unitId(), 0)
    self.assertAnswer(other.unitId(), 0)

  def test_display_name(self) -> None:
    """What 'displayName' answers."""
    one, other = self.one, self.other
    #  QOpcUaLocalizedText QOpcUaEUInformation::displayName() const
    given = one.displayName()
    self.assertIs(type(given), QOpcUaLocalizedText)
    given = other.displayName()
    self.assertIs(type(given), QOpcUaLocalizedText)

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QOpcUaLocalizedText QOpcUaEUInformation::description() const
    given = one.description()
    self.assertIs(type(given), QOpcUaLocalizedText)
    given = other.description()
    self.assertIs(type(given), QOpcUaLocalizedText)

  def test_set_namespace_uri(self) -> None:
    """What 'setNamespaceUri' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEUInformation::setNamespaceUri(const QString &namespaceUri)
    one.setNamespaceUri('Hello World')
    self.assertAnswer(one.namespaceUri(), 'Hello World')
    other.setNamespaceUri('abcdefgh')
    self.assertAnswer(other.namespaceUri(), 'abcdefgh')

  def test_set_unit_id(self) -> None:
    """What 'setUnitId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEUInformation::setUnitId(qint32 unitId)
    one.setUnitId(2)
    self.assertAnswer(one.unitId(), 2)
    other.setUnitId(3)
    self.assertAnswer(other.unitId(), 3)

  def test_set_display_name(self) -> None:
    """What 'setDisplayName' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEUInformation::setDisplayName(const QOpcUaLocalizedText
    #      &displayName)
    one.setDisplayName(QOpcUaLocalizedText('Hello World', 'abcdefgh'))
    other.setDisplayName(QOpcUaLocalizedText())

  def test_set_description(self) -> None:
    """What 'setDescription' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEUInformation::setDescription(const QOpcUaLocalizedText
    #      &description)
    one.setDescription(QOpcUaLocalizedText('Hello World', 'abcdefgh'))
    other.setDescription(QOpcUaLocalizedText())

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaEUInformation::operator==(const QOpcUaEUInformation &rhs)
    #      const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaEUInformation(), True)

  def test_made(self) -> None:
    """What a new QOpcUaEUInformation answers."""
    one, other = self.one, self.other
    #  QOpcUaEUInformation::QOpcUaEUInformation()
    made = QOpcUaEUInformation()
    #  QOpcUaEUInformation::QOpcUaEUInformation(const QOpcUaEUInformation
    #      &a0)
    made = QOpcUaEUInformation(other)
    made = QOpcUaEUInformation(one)
    #  QOpcUaEUInformation::QOpcUaEUInformation(const QString &namespaceUri,
    #      qint32 unitId, const QOpcUaLocalizedText &displayName, const
    #      QOpcUaLocalizedText &description)
    made = QOpcUaEUInformation(
        'Hello World',
        2,
        QOpcUaLocalizedText('Hello World', 'abcdefgh'),
        QOpcUaLocalizedText())
    self.assertAnswer(made.namespaceUri(), 'Hello World')
    self.assertAnswer(made.unitId(), 2)
    made = QOpcUaEUInformation(
        'abcdefgh',
        3,
        QOpcUaLocalizedText(),
        QOpcUaLocalizedText('Hello World', 'abcdefgh'))
    self.assertAnswer(made.namespaceUri(), 'abcdefgh')
    self.assertAnswer(made.unitId(), 3)
