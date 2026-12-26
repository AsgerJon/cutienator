"""
TestQPlaceSearchSuggestionReply asks each function of
QPlaceSearchSuggestionReply what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceReply, QPlaceSearchSuggestionReply

from tests.charon_test import CharonTest


class TestQPlaceSearchSuggestionReply(CharonTest):
  """The functions of QPlaceSearchSuggestionReply."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceSearchSuggestionReply()
    self.other = QPlaceSearchSuggestionReply()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPlaceSearchSuggestionReply::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QPlaceSearchSuggestionReply.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QPlaceSearchSuggestionReply.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QPlaceSearchSuggestionReply.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPlaceSearchSuggestionReply.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPlaceSearchSuggestionReply::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_suggestions(self) -> None:
    """What 'suggestions' answers."""
    one, other = self.one, self.other
    #  QStringList QPlaceSearchSuggestionReply::suggestions() const
    self.assertAnswer(one.suggestions(), QStringList([]))
    self.assertAnswer(other.suggestions(), QStringList([]))

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QPlaceSearchSuggestionReply::type() const
    self.assertAnswer(one.type(), QPlaceReply.Type.SearchSuggestionReply)
    self.assertAnswer(other.type(), QPlaceReply.Type.SearchSuggestionReply)

  def test_set_suggestions(self) -> None:
    """What 'setSuggestions' answers."""
    one, other = self.one, self.other
    #  void QPlaceSearchSuggestionReply::setSuggestions(const QStringList
    #      &suggestions)
    one.setSuggestions(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.suggestions(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setSuggestions(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.suggestions(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_made(self) -> None:
    """What a new QPlaceSearchSuggestionReply answers."""
    #  QPlaceSearchSuggestionReply::QPlaceSearchSuggestionReply(QObject
    #      *parent)
    parent = QObject()
    made = QPlaceSearchSuggestionReply(parent)
    parent2 = QObject()
    made = QPlaceSearchSuggestionReply(parent2)
    made = QPlaceSearchSuggestionReply()

class TestQPlaceSearchSuggestionReplyOfQt(TestQPlaceSearchSuggestionReply):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
