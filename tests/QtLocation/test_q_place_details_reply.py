"""
TestQPlaceDetailsReply asks each function of QPlaceDetailsReply what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlace, QPlaceDetailsReply, QPlaceReply

from tests.charon_test import CharonTest


class TestQPlaceDetailsReply(CharonTest):
  """The functions of QPlaceDetailsReply."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceDetailsReply()
    self.other = QPlaceDetailsReply()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPlaceDetailsReply::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPlaceDetailsReply.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPlaceDetailsReply.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPlaceDetailsReply.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPlaceDetailsReply.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPlaceDetailsReply::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QPlaceReply::Type QPlaceDetailsReply::type() const
    self.assertAnswer(one.type(), QPlaceReply.Type.DetailsReply)
    self.assertAnswer(other.type(), QPlaceReply.Type.DetailsReply)

  def test_place(self) -> None:
    """What 'place' answers."""
    one, other = self.one, self.other
    #  QPlace QPlaceDetailsReply::place() const
    given = one.place()
    self.assertIs(type(given), QPlace)
    given = other.place()
    self.assertIs(type(given), QPlace)

  def test_set_place(self) -> None:
    """What 'setPlace' answers."""
    one, other = self.one, self.other
    #  void QPlaceDetailsReply::setPlace(const QPlace &place)
    one.setPlace(QPlace())
    other.setPlace(QPlace())

  def test_made(self) -> None:
    """What a new QPlaceDetailsReply answers."""
    #  QPlaceDetailsReply::QPlaceDetailsReply(QObject *parent)
    parent = QObject()
    made = QPlaceDetailsReply(parent)
    parent2 = QObject()
    made = QPlaceDetailsReply(parent2)
    made = QPlaceDetailsReply()

class TestQPlaceDetailsReplyOfQt(TestQPlaceDetailsReply):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
