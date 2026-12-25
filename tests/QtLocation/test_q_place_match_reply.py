"""
TestQPlaceMatchReply asks each function of QPlaceMatchReply what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceMatchReply, QPlaceMatchRequest
from cutienator.QtLocation import QPlaceReply

from tests.charon_test import CharonTest


class TestQPlaceMatchReply(CharonTest):
  """The functions of QPlaceMatchReply."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceMatchReply()
    self.other = QPlaceMatchReply()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPlaceMatchReply::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPlaceMatchReply.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPlaceMatchReply.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPlaceMatchReply.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPlaceMatchReply.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPlaceMatchReply::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QPlaceReply::Type QPlaceMatchReply::type() const
    self.assertAnswer(one.type(), QPlaceReply.Type.MatchReply)
    self.assertAnswer(other.type(), QPlaceReply.Type.MatchReply)

  def test_request(self) -> None:
    """What 'request' answers."""
    one, other = self.one, self.other
    #  QPlaceMatchRequest QPlaceMatchReply::request() const
    given = one.request()
    self.assertIs(type(given), QPlaceMatchRequest)
    given = other.request()
    self.assertIs(type(given), QPlaceMatchRequest)

  def test_made(self) -> None:
    """What a new QPlaceMatchReply answers."""
    #  QPlaceMatchReply::QPlaceMatchReply(QObject *parent)
    parent = QObject()
    made = QPlaceMatchReply(parent)
    parent2 = QObject()
    made = QPlaceMatchReply(parent2)
    made = QPlaceMatchReply()
