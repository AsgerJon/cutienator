"""
TestQOAuthOobReplyHandler asks each function of QOAuthOobReplyHandler what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtNetworkAuth import QOAuthOobReplyHandler

from tests.charon_test import CharonTest


class TestQOAuthOobReplyHandler(CharonTest):
  """The functions of QOAuthOobReplyHandler."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOAuthOobReplyHandler()
    self.other = QOAuthOobReplyHandler()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QOAuthOobReplyHandler::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QOAuthOobReplyHandler.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QOAuthOobReplyHandler.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QOAuthOobReplyHandler.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QOAuthOobReplyHandler.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QOAuthOobReplyHandler::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_callback(self) -> None:
    """What 'callback' answers."""
    one, other = self.one, self.other
    #  QString QOAuthOobReplyHandler::callback() const
    self.assertAnswer(one.callback(), 'oob')
    self.assertAnswer(other.callback(), 'oob')

  def test_made(self) -> None:
    """What a new QOAuthOobReplyHandler answers."""
    #  QOAuthOobReplyHandler::QOAuthOobReplyHandler(QObject *parent)
    parent = QObject()
    made = QOAuthOobReplyHandler(parent)
    parent2 = QObject()
    made = QOAuthOobReplyHandler(parent2)
    made = QOAuthOobReplyHandler()

class TestQOAuthOobReplyHandlerOfQt(TestQOAuthOobReplyHandler):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
