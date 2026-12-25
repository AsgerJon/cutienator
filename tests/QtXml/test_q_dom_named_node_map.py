"""
TestQDomNamedNodeMap asks each function of QDomNamedNodeMap what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomNamedNodeMap, QDomNode

from tests.charon_test import CharonTest


class TestQDomNamedNodeMap(CharonTest):
  """The functions of QDomNamedNodeMap."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomNamedNodeMap()
    self.other = QDomNamedNodeMap()

  def test_named_item(self) -> None:
    """What 'namedItem' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNamedNodeMap::namedItem(const QString &name) const
    given = one.namedItem('Hello World')
    self.assertIs(type(given), QDomNode)
    given = other.namedItem('abcdefgh')
    self.assertIs(type(given), QDomNode)

  def test_item(self) -> None:
    """What 'item' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNamedNodeMap::item(int index) const
    given = one.item(2)
    self.assertIs(type(given), QDomNode)
    given = other.item(3)
    self.assertIs(type(given), QDomNode)

  def test_named_item_ns(self) -> None:
    """What 'namedItemNS' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNamedNodeMap::namedItemNS(const QString &nsURI, const
    #      QString &localName) const
    given = one.namedItemNS('Hello World', 'abcdefgh')
    self.assertIs(type(given), QDomNode)
    given = other.namedItemNS('abcdefgh', 'x=1; y=2')
    self.assertIs(type(given), QDomNode)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  int QDomNamedNodeMap::length() const
    self.assertAnswer(one.length(), 0)
    self.assertAnswer(other.length(), 0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QDomNamedNodeMap::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  int QDomNamedNodeMap::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QDomNamedNodeMap::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QDomNamedNodeMap::contains(const QString &name) const
    self.assertAnswer(one.contains('Hello World'), False)
    self.assertAnswer(other.contains('abcdefgh'), False)
    self.assertAnswer(one.contains('x=1; y=2'), False)
    self.assertAnswer(other.contains('Hello World'), False)

  def test_set_named_item(self) -> None:
    """What 'setNamedItem' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNamedNodeMap::setNamedItem(const QDomNode &newNode)
    given = one.setNamedItem(QDomNode())
    self.assertIs(type(given), QDomNode)
    given = other.setNamedItem(QDomNode())
    self.assertIs(type(given), QDomNode)

  def test_set_named_item_ns(self) -> None:
    """What 'setNamedItemNS' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNamedNodeMap::setNamedItemNS(const QDomNode &newNode)
    given = one.setNamedItemNS(QDomNode())
    self.assertIs(type(given), QDomNode)
    given = other.setNamedItemNS(QDomNode())
    self.assertIs(type(given), QDomNode)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QDomNamedNodeMap::operator==(const QDomNamedNodeMap &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QDomNamedNodeMap(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QDomNamedNodeMap::operator!=(const QDomNamedNodeMap &other) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QDomNamedNodeMap(), False)

  def test_made(self) -> None:
    """What a new QDomNamedNodeMap answers."""
    one, other = self.one, self.other
    #  QDomNamedNodeMap::QDomNamedNodeMap()
    made = QDomNamedNodeMap()
    #  QDomNamedNodeMap::QDomNamedNodeMap(const QDomNamedNodeMap
    #      &namedNodeMap)
    made = QDomNamedNodeMap(other)
    made = QDomNamedNodeMap(one)
