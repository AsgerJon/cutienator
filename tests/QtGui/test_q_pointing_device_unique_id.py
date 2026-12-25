"""
TestQPointingDeviceUniqueId asks each function of QPointingDeviceUniqueId
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QPointingDeviceUniqueId

from tests.charon_test import CharonTest


class TestQPointingDeviceUniqueId(CharonTest):
  """The functions of QPointingDeviceUniqueId."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPointingDeviceUniqueId()
    self.other = QPointingDeviceUniqueId()

  def test_from_numeric_id(self) -> None:
    """What 'fromNumericId' answers."""
    #  QPointingDeviceUniqueId QPointingDeviceUniqueId::fromNumericId(qint64
    #      id)
    given = QPointingDeviceUniqueId.fromNumericId(2)
    self.assertIs(type(given), QPointingDeviceUniqueId)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.numericId(), 2)
    given = QPointingDeviceUniqueId.fromNumericId(3)
    self.assertIs(type(given), QPointingDeviceUniqueId)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(given.numericId(), 3)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QPointingDeviceUniqueId::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_numeric_id(self) -> None:
    """What 'numericId' answers."""
    one, other = self.one, self.other
    #  qint64 QPointingDeviceUniqueId::numericId() const
    self.assertAnswer(one.numericId(), -1)
    self.assertAnswer(other.numericId(), -1)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(QPointingDeviceUniqueId lhs, QPointingDeviceUniqueId
    #      rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPointingDeviceUniqueId(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(QPointingDeviceUniqueId lhs, QPointingDeviceUniqueId
    #      rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPointingDeviceUniqueId(), False)

  def test_made(self) -> None:
    """What a new QPointingDeviceUniqueId answers."""
    one, other = self.one, self.other
    #  QPointingDeviceUniqueId::QPointingDeviceUniqueId()
    made = QPointingDeviceUniqueId()
    #  QPointingDeviceUniqueId::QPointingDeviceUniqueId(const
    #      QPointingDeviceUniqueId &other)
    made = QPointingDeviceUniqueId(other)
    made = QPointingDeviceUniqueId(one)
