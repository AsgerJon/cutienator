"""
TestQPlaceUser asks each function of QPlaceUser what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceUser

from tests.charon_test import CharonTest


class TestQPlaceUser(CharonTest):
  """The functions of QPlaceUser."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceUser()
    self.other = QPlaceUser()

  def test_user_id(self) -> None:
    """What 'userId' answers."""
    one, other = self.one, self.other
    #  QString QPlaceUser::userId() const
    self.assertAnswer(one.userId(), '')
    self.assertAnswer(other.userId(), '')

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QPlaceUser::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_set_user_id(self) -> None:
    """What 'setUserId' answers."""
    one, other = self.one, self.other
    #  void QPlaceUser::setUserId(const QString &identifier)
    one.setUserId('Hello World')
    self.assertAnswer(one.userId(), 'Hello World')
    other.setUserId('abcdefgh')
    self.assertAnswer(other.userId(), 'abcdefgh')

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QPlaceUser::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPlaceUser &lhs, const QPlaceUser &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPlaceUser(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPlaceUser &lhs, const QPlaceUser &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPlaceUser(), False)

  def test_made(self) -> None:
    """What a new QPlaceUser answers."""
    one, other = self.one, self.other
    #  QPlaceUser::QPlaceUser()
    made = QPlaceUser()
    #  QPlaceUser::QPlaceUser(const QPlaceUser &other)
    made = QPlaceUser(other)
    made = QPlaceUser(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPlaceUser::swap(QPlaceUser &other)
    one.swap(other)
    other.swap(one)
