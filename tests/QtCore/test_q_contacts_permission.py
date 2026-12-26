"""
TestQContactsPermission asks each function of QContactsPermission what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QContactsPermission

from tests.charon_test import CharonTest


class TestQContactsPermission(CharonTest):
  """The functions of QContactsPermission."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QContactsPermission()
    self.other = QContactsPermission()

  def test_access_mode(self) -> None:
    """What 'accessMode' answers."""
    one, other = self.one, self.other
    #  AccessMode QContactsPermission::accessMode() const
    self.assertAnswer(
        one.accessMode(), QContactsPermission.AccessMode.ReadOnly)
    self.assertAnswer(
        other.accessMode(), QContactsPermission.AccessMode.ReadOnly)

  def test_set_access_mode(self) -> None:
    """What 'setAccessMode' answers."""
    one, other = self.one, self.other
    #  void QContactsPermission::setAccessMode(AccessMode mode)
    one.setAccessMode(QContactsPermission.AccessMode.ReadWrite)
    self.assertAnswer(
        one.accessMode(), QContactsPermission.AccessMode.ReadWrite)
    other.setAccessMode(QContactsPermission.AccessMode.ReadWrite)
    self.assertAnswer(
        other.accessMode(), QContactsPermission.AccessMode.ReadWrite)

  def test_made(self) -> None:
    """What a new QContactsPermission answers."""
    one, other = self.one, self.other
    #  QContactsPermission::QContactsPermission()
    made = QContactsPermission()
    #  QContactsPermission::QContactsPermission(const QContactsPermission
    #      &other)
    made = QContactsPermission(other)
    made = QContactsPermission(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QContactsPermission::swap(QContactsPermission &other)
    one.swap(other)
    other.swap(one)
