"""
TestQCanDbcFileParser asks each function of QCanDbcFileParser what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringList
from cutienator.QtSerialBus import QCanDbcFileParser, QCanUniqueIdDescription

from tests.charon_test import CharonTest


class TestQCanDbcFileParser(CharonTest):
  """The functions of QCanDbcFileParser."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanDbcFileParser()
    self.other = QCanDbcFileParser()

  def test_unique_id_description(self) -> None:
    """What 'uniqueIdDescription' answers."""
    #  QCanUniqueIdDescription QCanDbcFileParser::uniqueIdDescription()
    given = QCanDbcFileParser.uniqueIdDescription()
    self.assertIs(type(given), QCanUniqueIdDescription)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.bitLength(), 29)

  def test_message_descriptions(self) -> None:
    """What 'messageDescriptions' answers."""
    one, other = self.one, self.other
    #  QList<QCanMessageDescription> QCanDbcFileParser::messageDescriptions()
    #      const
    self.assertEqual(len(one.messageDescriptions()), 0)
    self.assertEqual(len(other.messageDescriptions()), 0)

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  Error QCanDbcFileParser::error() const
    self.assertAnswer(one.error(), QCanDbcFileParser.Error.NULL)
    self.assertAnswer(other.error(), QCanDbcFileParser.Error.NULL)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QCanDbcFileParser::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')

  def test_warnings(self) -> None:
    """What 'warnings' answers."""
    one, other = self.one, self.other
    #  QStringList QCanDbcFileParser::warnings() const
    self.assertAnswer(one.warnings(), QStringList([]))
    self.assertAnswer(other.warnings(), QStringList([]))

  def test_made(self) -> None:
    """What a new QCanDbcFileParser answers."""
    #  QCanDbcFileParser::QCanDbcFileParser()
    made = QCanDbcFileParser()

  def test_parse(self) -> None:
    """What 'parse' answers."""
    one, other = self.one, self.other
    #  bool QCanDbcFileParser::parse(const QString &fileName)
    self.assertAnswer(one.parse('Hello World'), False)
    self.assertAnswer(one.error(), QCanDbcFileParser.Error.FileReading)
    self.assertAnswer(one.errorString(), 'No such file or directory')
    self.assertAnswer(other.parse('abcdefgh'), False)
    self.assertAnswer(other.error(), QCanDbcFileParser.Error.FileReading)
    self.assertAnswer(other.errorString(), 'No such file or directory')
    self.assertAnswer(one.parse('x=1; y=2'), False)
    self.assertAnswer(other.parse('Hello World'), False)
    #  bool QCanDbcFileParser::parse(const QStringList &fileNames)
    self.assertAnswer(
        one.parse(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])),
        False)
    self.assertAnswer(
        other.parse(
            QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e'])),
        False)
    self.assertAnswer(
        one.parse(QStringList(['p', 'q', 'r', 's', 't', 'u', 'v', 'w'])),
        False)
    self.assertAnswer(
        other.parse(
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])),
        False)

  def test_parse_data(self) -> None:
    """What 'parseData' answers."""
    one, other = self.one, self.other
    #  bool QCanDbcFileParser::parseData(QStringView data)
    self.assertAnswer(one.parseData('Hello World'), True)
    self.assertAnswer(other.parseData('abcdefgh'), True)
    self.assertAnswer(one.parseData('x=1; y=2'), True)
    self.assertAnswer(other.parseData('Hello World'), True)
