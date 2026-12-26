"""
TestQPermission asks each function of QPermission what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMetaType, QPermission, Qt

from tests.charon_test import CharonTest


class TestQPermission(CharonTest):
  """The functions of QPermission."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPermission()
    self.other = QPermission()

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  Qt::PermissionStatus QPermission::status() const
    self.assertAnswer(one.status(), Qt.PermissionStatus.Undetermined)
    self.assertAnswer(other.status(), Qt.PermissionStatus.Undetermined)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QMetaType QPermission::type() const
    self.assertAnswer(one.type(), QMetaType())
    self.assertAnswer(other.type(), QMetaType())

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QPermission &a1)
    self.assertAnswer(
        self.debugged(one), '(PermissionStatus::Undetermined) ')
    self.assertAnswer(
        self.debugged(other), '(PermissionStatus::Undetermined) ')

  def test_made(self) -> None:
    """What a new QPermission answers."""
    one, other = self.one, self.other
    #  QPermission::QPermission()
    made = QPermission()
    #  QPermission::QPermission(const QPermission &other)
    made = QPermission(other)
    made = QPermission(one)
