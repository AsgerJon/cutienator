"""
TestQWaylandOutputMode asks each function of QWaylandOutputMode what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSize
from cutienator.QtGui import QGuiApplication
from cutienator.QtWaylandCompositor import QWaylandOutputMode

from tests.charon_test import CharonTest


class TestQWaylandOutputMode(CharonTest):
  """The functions of QWaylandOutputMode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWaylandOutputMode(QSize(30, 20), 2)
    self.other = QWaylandOutputMode()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QWaylandOutputMode::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  QSize QWaylandOutputMode::size() const
    self.assertAnswer(one.size(), QSize(30, 20))
    self.assertAnswer(other.size(), QSize(-1, -1))

  def test_refresh_rate(self) -> None:
    """What 'refreshRate' answers."""
    one, other = self.one, self.other
    #  int QWaylandOutputMode::refreshRate() const
    self.assertAnswer(one.refreshRate(), 2)
    self.assertAnswer(other.refreshRate(), 60000)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QWaylandOutputMode::operator==(const QWaylandOutputMode &other)
    #      const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QWaylandOutputMode(QSize(30, 20), 2), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QWaylandOutputMode::operator!=(const QWaylandOutputMode &other)
    #      const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QWaylandOutputMode(QSize(30, 20), 2), True)

  def test_made(self) -> None:
    """What a new QWaylandOutputMode answers."""
    one, other = self.one, self.other
    #  QWaylandOutputMode::QWaylandOutputMode()
    made = QWaylandOutputMode()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.size(), QSize(-1, -1))
    self.assertAnswer(made.refreshRate(), 60000)
    #  QWaylandOutputMode::QWaylandOutputMode(const QSize &size, int
    #      refreshRate)
    made = QWaylandOutputMode(QSize(30, 20), 2)
    made = QWaylandOutputMode(QSize(7, 45), 3)
    self.assertAnswer(made.size(), QSize(7, 45))
    self.assertAnswer(made.refreshRate(), 3)
    #  QWaylandOutputMode::QWaylandOutputMode(const QWaylandOutputMode
    #      &other)
    made = QWaylandOutputMode(other)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(made.size(), QSize(-1, -1))
    self.assertAnswer(made.refreshRate(), 60000)
    made = QWaylandOutputMode(one)
