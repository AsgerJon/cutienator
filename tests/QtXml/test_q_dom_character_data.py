"""
TestQDomCharacterData asks each function of QDomCharacterData what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomCharacterData, QDomNode

from tests.charon_test import CharonTest


class TestQDomCharacterData(CharonTest):
  """The functions of QDomCharacterData."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomCharacterData()
    self.other = QDomCharacterData()

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  int QDomCharacterData::length() const
    self.assertAnswer(one.length(), 0)
    self.assertAnswer(other.length(), 0)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QString QDomCharacterData::data() const
    self.assertAnswer(one.data(), '')
    self.assertAnswer(other.data(), '')

  def test_node_type(self) -> None:
    """What 'nodeType' answers."""
    one, other = self.one, self.other
    #  QDomNode::NodeType QDomCharacterData::nodeType() const
    self.assertAnswer(one.nodeType(), QDomNode.NodeType.CharacterDataNode)
    self.assertAnswer(other.nodeType(), QDomNode.NodeType.CharacterDataNode)

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QDomCharacterData::setData(const QString &data)
    one.setData('Hello World')
    other.setData('abcdefgh')

  def test_made(self) -> None:
    """What a new QDomCharacterData answers."""
    one, other = self.one, self.other
    #  QDomCharacterData::QDomCharacterData()
    made = QDomCharacterData()
    #  QDomCharacterData::QDomCharacterData(const QDomCharacterData
    #      &characterData)
    made = QDomCharacterData(other)
    made = QDomCharacterData(one)

  def test_substring_data(self) -> None:
    """What 'substringData' answers."""
    one, other = self.one, self.other
    #  QString QDomCharacterData::substringData(unsigned long offset,
    #      unsigned long count)
    self.assertAnswer(one.substringData(2, 3), '')
    self.assertAnswer(other.substringData(3, 5), '')

  def test_append_data(self) -> None:
    """What 'appendData' answers."""
    one, other = self.one, self.other
    #  void QDomCharacterData::appendData(const QString &arg)
    one.appendData('Hello World')
    other.appendData('abcdefgh')

  def test_insert_data(self) -> None:
    """What 'insertData' answers."""
    one, other = self.one, self.other
    #  void QDomCharacterData::insertData(unsigned long offset, const QString
    #      &arg)
    one.insertData(2, 'Hello World')
    other.insertData(3, 'abcdefgh')

  def test_delete_data(self) -> None:
    """What 'deleteData' answers."""
    one, other = self.one, self.other
    #  void QDomCharacterData::deleteData(unsigned long offset, unsigned long
    #      count)
    one.deleteData(2, 3)
    other.deleteData(3, 5)

  def test_replace_data(self) -> None:
    """What 'replaceData' answers."""
    one, other = self.one, self.other
    #  void QDomCharacterData::replaceData(unsigned long offset, unsigned
    #      long count, const QString &arg)
    one.replaceData(2, 3, 'Hello World')
    other.replaceData(3, 5, 'abcdefgh')
