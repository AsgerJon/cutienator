"""
TestQSqlQueryModel asks each function of QSqlQueryModel what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSql import QSqlError, QSqlQueryModel

from tests.charon_test import CharonTest


class TestQSqlQueryModel(CharonTest):
  """The functions of QSqlQueryModel."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSqlQueryModel()
    self.other = QSqlQueryModel()

  def test_last_error(self) -> None:
    """What 'lastError' answers."""
    one, other = self.one, self.other
    #  QSqlError QSqlQueryModel::lastError() const
    given = one.lastError()
    self.assertIs(type(given), QSqlError)
    given = other.lastError()
    self.assertIs(type(given), QSqlError)

  def test_set_last_error(self) -> None:
    """What 'setLastError' answers."""
    one, other = self.one, self.other
    #  void QSqlQueryModel::setLastError(const QSqlError &error)
    one.setLastError(
        QSqlError(
            'Hello World',
            'abcdefgh',
            QSqlError.ErrorType.ConnectionError,
            'x=1; y=2'))
    other.setLastError(QSqlError())

  def test_made(self) -> None:
    """What a new QSqlQueryModel answers."""
    #  QSqlQueryModel::QSqlQueryModel(QObject *parent)
    parent = QObject()
    made = QSqlQueryModel(parent)
    parent2 = QObject()
    made = QSqlQueryModel(parent2)
    made = QSqlQueryModel()

class TestQSqlQueryModelOfQt(TestQSqlQueryModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
