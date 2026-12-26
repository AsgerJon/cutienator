"""
TestQAspectEngine asks each function of QAspectEngine what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QAspectEngine
from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAspectEngine(CharonTest):
  """The functions of QAspectEngine."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAspectEngine()
    self.other = QAspectEngine()

  def test_run_mode(self) -> None:
    """What 'runMode' answers."""
    one, other = self.one, self.other
    #  RunMode Qt3DCore::QAspectEngine::runMode() const
    self.assertAnswer(one.runMode(), QAspectEngine.RunMode.Automatic)
    self.assertAnswer(other.runMode(), QAspectEngine.RunMode.Automatic)

  def test_set_run_mode(self) -> None:
    """What 'setRunMode' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QAspectEngine::setRunMode(RunMode mode)
    one.setRunMode(QAspectEngine.RunMode.Automatic)
    other.setRunMode(QAspectEngine.RunMode.Automatic)

  def test_made(self) -> None:
    """What a new QAspectEngine answers."""
    #  Qt3DCore::QAspectEngine::QAspectEngine(QObject *parent)
    parent = QObject()
    made = QAspectEngine(parent)
    parent2 = QObject()
    made = QAspectEngine(parent2)
    made = QAspectEngine()

class TestQAspectEngineOfQt(TestQAspectEngine):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
