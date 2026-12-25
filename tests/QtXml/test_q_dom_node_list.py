"""
TestQDomNodeList asks each function of QDomNodeList what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtXml import QDomNode, QDomNodeList

from tests.charon_test import CharonTest


class TestQDomNodeList(CharonTest):
  """The functions of QDomNodeList."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDomNodeList()
    self.other = QDomNodeList()

  def test_item(self) -> None:
    """What 'item' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNodeList::item(int index) const
    given = one.item(2)
    self.assertIs(type(given), QDomNode)
    given = other.item(3)
    self.assertIs(type(given), QDomNode)

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  QDomNode QDomNodeList::at(int index) const
    given = one.at(2)
    self.assertIs(type(given), QDomNode)
    given = other.at(3)
    self.assertIs(type(given), QDomNode)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  int QDomNodeList::length() const
    self.assertAnswer(one.length(), 0)
    self.assertAnswer(other.length(), 0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QDomNodeList::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  int QDomNodeList::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QDomNodeList::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QDomNodeList &lhs, const QDomNodeList &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QDomNodeList(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QDomNodeList &lhs, const QDomNodeList &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QDomNodeList(), False)

  def test_made(self) -> None:
    """What a new QDomNodeList answers."""
    one, other = self.one, self.other
    #  QDomNodeList::QDomNodeList()
    made = QDomNodeList()
    #  QDomNodeList::QDomNodeList(const QDomNodeList &nodeList)
    made = QDomNodeList(other)
    made = QDomNodeList(one)
