"""
TestQQmlIncubationController asks each function of QQmlIncubationController
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQml import QQmlIncubationController

from tests.charon_test import CharonTest


class TestQQmlIncubationController(CharonTest):
  """The functions of QQmlIncubationController."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlIncubationController()
    self.other = QQmlIncubationController()

  def test_incubating_object_count(self) -> None:
    """What 'incubatingObjectCount' answers."""
    one, other = self.one, self.other
    #  int QQmlIncubationController::incubatingObjectCount() const
    self.assertAnswer(one.incubatingObjectCount(), 0)
    self.assertAnswer(other.incubatingObjectCount(), 0)

  def test_made(self) -> None:
    """What a new QQmlIncubationController answers."""
    #  QQmlIncubationController::QQmlIncubationController()
    made = QQmlIncubationController()

  def test_incubate_for(self) -> None:
    """What 'incubateFor' answers."""
    one, other = self.one, self.other
    #  void QQmlIncubationController::incubateFor(int msecs)
    one.incubateFor(2)
    other.incubateFor(3)

  def test_incubating_object_count_changed(self) -> None:
    """What 'incubatingObjectCountChanged' answers."""
    one, other = self.one, self.other
    #  void QQmlIncubationController::incubatingObjectCountChanged(int a0)
    one.incubatingObjectCountChanged(2)
    other.incubatingObjectCountChanged(3)

class TestQQmlIncubationControllerOfQt(TestQQmlIncubationController):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
