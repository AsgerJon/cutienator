"""
TestQExposeEvent asks each function of QExposeEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRect
from cutienator.QtGui import QExposeEvent, QGuiApplication, QRegion

from tests.charon_test import CharonTest


class TestQExposeEvent(CharonTest):
  """The functions of QExposeEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QExposeEvent(QRegion(QRect(2, 3, 40, 30)))
    self.other = QExposeEvent(QRegion(QRect(-5, 10, 25, 15)))

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QExposeEvent *QExposeEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_region(self) -> None:
    """What 'region' answers."""
    one, other = self.one, self.other
    #  const QRegion &QExposeEvent::region() const
    self.assertAnswer(one.region(), QRegion(QRect(2, 3, 40, 30)))
    self.assertAnswer(other.region(), QRegion(QRect(-5, 10, 25, 15)))

  def test_made(self) -> None:
    """What a new QExposeEvent answers."""
    one, other = self.one, self.other
    #  QExposeEvent::QExposeEvent(const QExposeEvent &a0)
    made = QExposeEvent(other)
    self.assertAnswer(made.region(), QRegion(QRect(-5, 10, 25, 15)))
    made = QExposeEvent(one)
    #  QExposeEvent::QExposeEvent(const QRegion &m_region)
    made = QExposeEvent(QRegion(QRect(2, 3, 40, 30)))
    made = QExposeEvent(QRegion(QRect(-5, 10, 25, 15)))
    self.assertAnswer(made.region(), QRegion(QRect(-5, 10, 25, 15)))

class TestQExposeEventOfQt(TestQExposeEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
