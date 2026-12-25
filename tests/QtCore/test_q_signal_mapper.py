"""
TestQSignalMapper asks each function of QSignalMapper what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSignalMapper

from tests.charon_test import CharonTest


class TestQSignalMapper(CharonTest):
  """The functions of QSignalMapper."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSignalMapper()
    self.other = QSignalMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSignalMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSignalMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSignalMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSignalMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSignalMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_map(self) -> None:
    """What 'map' answers."""
    one, other = self.one, self.other
    #  void QSignalMapper::map()
    one.map()
    other.map()
