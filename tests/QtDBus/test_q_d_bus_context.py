"""
TestQDBusContext asks each function of QDBusContext what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDBus import QDBusContext

from tests.charon_test import CharonTest


class TestQDBusContext(CharonTest):
  """The functions of QDBusContext."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDBusContext()
    self.other = QDBusContext()

  def test_called_from_dbus(self) -> None:
    """What 'calledFromDBus' answers."""
    one, other = self.one, self.other
    #  bool QDBusContext::calledFromDBus() const
    self.assertAnswer(one.calledFromDBus(), False)
    self.assertAnswer(other.calledFromDBus(), False)

  def test_made(self) -> None:
    """What a new QDBusContext answers."""
    one, other = self.one, self.other
    #  QDBusContext::QDBusContext()
    made = QDBusContext()
    #  QDBusContext::QDBusContext(const QDBusContext &other)
    made = QDBusContext(other)
    made = QDBusContext(one)
