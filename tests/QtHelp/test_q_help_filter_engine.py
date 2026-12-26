"""
TestQHelpFilterEngine asks each function of QHelpFilterEngine what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtHelp import QHelpEngine, QHelpFilterEngine
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHelpFilterEngine(CharonTest):
  """The functions of QHelpFilterEngine."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QHelpEngine('a.qhc')
    otherHolder = self.otherHolder = QHelpEngine('a.qhc')
    self.one = oneHolder.filterEngine()
    self.other = otherHolder.filterEngine()

  def test_active_filter(self) -> None:
    """What 'activeFilter' answers."""
    one, other = self.one, self.other
    #  QString QHelpFilterEngine::activeFilter() const
    self.assertAnswer(one.activeFilter(), '')
    self.assertAnswer(other.activeFilter(), '')

  def test_set_active_filter(self) -> None:
    """What 'setActiveFilter' answers."""
    one, other = self.one, self.other
    #  bool QHelpFilterEngine::setActiveFilter(const QString &filterName)
    self.assertAnswer(one.setActiveFilter('Hello World'), False)
    self.assertAnswer(other.setActiveFilter('abcdefgh'), False)
    self.assertAnswer(one.setActiveFilter('x=1; y=2'), False)
    self.assertAnswer(other.setActiveFilter('Hello World'), False)

  def test_filter_activated(self) -> None:
    """What 'filterActivated' answers."""
    one, other = self.one, self.other
    #  void QHelpFilterEngine::filterActivated(const QString &newFilter)
    self.assertEmits(one.filterActivated, ('Hello World',), ('Hello World',))
    self.assertEmits(other.filterActivated, ('abcdefgh',), ('abcdefgh',))
