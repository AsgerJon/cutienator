"""
TestQPlaceIdReply asks each function of QPlaceIdReply what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceIdReply, QPlaceReply

from tests.charon_test import CharonTest


class TestQPlaceIdReply(CharonTest):
  """The functions of QPlaceIdReply."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceIdReply(QPlaceIdReply.OperationType.SaveCategory)
    self.other = QPlaceIdReply(QPlaceIdReply.OperationType.RemoveCategory)

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPlaceIdReply::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPlaceIdReply.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPlaceIdReply.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPlaceIdReply.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPlaceIdReply.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPlaceIdReply::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QPlaceReply::Type QPlaceIdReply::type() const
    self.assertAnswer(one.type(), QPlaceReply.Type.IdReply)
    self.assertAnswer(other.type(), QPlaceReply.Type.IdReply)

  def test_operation_type(self) -> None:
    """What 'operationType' answers."""
    one, other = self.one, self.other
    #  OperationType QPlaceIdReply::operationType() const
    self.assertAnswer(
        one.operationType(), QPlaceIdReply.OperationType.SaveCategory)
    self.assertAnswer(
        other.operationType(), QPlaceIdReply.OperationType.RemoveCategory)

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other = self.one, self.other
    #  QString QPlaceIdReply::id() const
    self.assertAnswer(one.id(), '')
    self.assertAnswer(other.id(), '')

  def test_set_id(self) -> None:
    """What 'setId' answers."""
    one, other = self.one, self.other
    #  void QPlaceIdReply::setId(const QString &identifier)
    one.setId('Hello World')
    self.assertAnswer(one.id(), 'Hello World')
    other.setId('abcdefgh')
    self.assertAnswer(other.id(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QPlaceIdReply answers."""
    #  QPlaceIdReply::QPlaceIdReply(OperationType operationType, QObject
    #      *parent)
    parent = QObject()
    made = QPlaceIdReply(QPlaceIdReply.OperationType.SaveCategory, parent)
    parent2 = QObject()
    made = QPlaceIdReply(QPlaceIdReply.OperationType.RemoveCategory, parent2)
    self.assertAnswer(
        made.operationType(), QPlaceIdReply.OperationType.RemoveCategory)
    made = QPlaceIdReply(QPlaceIdReply.OperationType.SaveCategory)

class TestQPlaceIdReplyOfQt(TestQPlaceIdReply):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
