"""
TestQDBusObjectPath asks each function of QDBusObjectPath what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLatin1String
from cutienator.QtDBus import QDBusObjectPath

from tests.charon_test import CharonTest


class TestQDBusObjectPath(CharonTest):
  """The functions of QDBusObjectPath."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDBusObjectPath('Hello World')
    self.other = QDBusObjectPath()

  def test_path(self) -> None:
    """What 'path' answers."""
    one, other = self.one, self.other
    #  QString QDBusObjectPath::path() const
    self.assertAnswer(one.path(), '')
    self.assertAnswer(other.path(), '')

  def test_set_path(self) -> None:
    """What 'setPath' answers."""
    one, other = self.one, self.other
    #  void QDBusObjectPath::setPath(const QString &path)
    one.setPath('Hello World')
    other.setPath('abcdefgh')

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug a0, const QDBusObjectPath &a1)
    self.assertAnswer(self.debugged(one), 'QDBusObjectPath("") ')
    self.assertAnswer(self.debugged(other), 'QDBusObjectPath("") ')

  def test_made(self) -> None:
    """What a new QDBusObjectPath answers."""
    one, other = self.one, self.other
    #  QDBusObjectPath::QDBusObjectPath()
    made = QDBusObjectPath()
    #  QDBusObjectPath::QDBusObjectPath(const char *path)
    made = QDBusObjectPath('Hello World')
    made = QDBusObjectPath('abcdefgh')
    #  QDBusObjectPath::QDBusObjectPath(QLatin1StringView path)
    made = QDBusObjectPath(QLatin1String('Hello World'))
    made = QDBusObjectPath(QLatin1String('abcdefgh'))
    #  QDBusObjectPath::QDBusObjectPath(const QDBusObjectPath &other)
    made = QDBusObjectPath(other)
    made = QDBusObjectPath(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QDBusObjectPath::swap(QDBusObjectPath &other)
    one.swap(other)
    other.swap(one)
