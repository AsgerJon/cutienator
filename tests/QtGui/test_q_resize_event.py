"""
TestQResizeEvent asks each function of QResizeEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSize
from cutienator.QtGui import QGuiApplication, QResizeEvent

from tests.charon_test import CharonTest


class TestQResizeEvent(CharonTest):
  """The functions of QResizeEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QResizeEvent(QSize(40, 30), QSize(20, 10))
    self.other = QResizeEvent(QSize(25, 15), QSize(40, 30))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QResizeEvent *QResizeEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  const QSize &QResizeEvent::size() const
    self.assertAnswer(one.size(), QSize(40, 30))
    self.assertAnswer(other.size(), QSize(25, 15))

  def test_old_size(self) -> None:
    """What 'oldSize' answers."""
    one, other = self.one, self.other
    #  const QSize &QResizeEvent::oldSize() const
    self.assertAnswer(one.oldSize(), QSize(20, 10))
    self.assertAnswer(other.oldSize(), QSize(40, 30))

  def test_made(self) -> None:
    """What a new QResizeEvent answers."""
    one, other = self.one, self.other
    #  QResizeEvent::QResizeEvent(const QResizeEvent &a0)
    made = QResizeEvent(other)
    self.assertAnswer(made.size(), QSize(25, 15))
    self.assertAnswer(made.oldSize(), QSize(40, 30))
    made = QResizeEvent(one)
    #  QResizeEvent::QResizeEvent(const QSize &size, const QSize &oldSize)
    made = QResizeEvent(QSize(30, 20), QSize(7, 45))
    self.assertAnswer(made.size(), QSize(30, 20))
    self.assertAnswer(made.oldSize(), QSize(7, 45))
    made = QResizeEvent(QSize(7, 45), QSize(16, 12))
    self.assertAnswer(made.size(), QSize(7, 45))
    self.assertAnswer(made.oldSize(), QSize(16, 12))

class TestQResizeEventOfQt(TestQResizeEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
