"""
TestQCalendarPermission asks each function of QCalendarPermission what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCalendarPermission

from tests.charon_test import CharonTest


class TestQCalendarPermission(CharonTest):
  """The functions of QCalendarPermission."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCalendarPermission()
    self.other = QCalendarPermission()

  def test_access_mode(self) -> None:
    """What 'accessMode' answers."""
    one, other = self.one, self.other
    #  AccessMode QCalendarPermission::accessMode() const
    self.assertAnswer(
        one.accessMode(), QCalendarPermission.AccessMode.ReadOnly)
    self.assertAnswer(
        other.accessMode(), QCalendarPermission.AccessMode.ReadOnly)

  def test_set_access_mode(self) -> None:
    """What 'setAccessMode' answers."""
    one, other = self.one, self.other
    #  void QCalendarPermission::setAccessMode(AccessMode mode)
    one.setAccessMode(QCalendarPermission.AccessMode.ReadWrite)
    self.assertAnswer(
        one.accessMode(), QCalendarPermission.AccessMode.ReadWrite)
    other.setAccessMode(QCalendarPermission.AccessMode.WriteOnly)
    self.assertAnswer(
        other.accessMode(), QCalendarPermission.AccessMode.WriteOnly)

  def test_made(self) -> None:
    """What a new QCalendarPermission answers."""
    one, other = self.one, self.other
    #  QCalendarPermission::QCalendarPermission()
    made = QCalendarPermission()
    #  QCalendarPermission::QCalendarPermission(const QCalendarPermission
    #      &other)
    made = QCalendarPermission(other)
    made = QCalendarPermission(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCalendarPermission::swap(QCalendarPermission &other)
    one.swap(other)
    other.swap(one)
