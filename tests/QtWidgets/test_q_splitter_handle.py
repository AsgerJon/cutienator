"""
TestQSplitterHandle asks each function of QSplitterHandle what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import Qt
from cutienator.QtWidgets import QApplication, QSplitter, QSplitterHandle

from tests.charon_test import CharonTest


class TestQSplitterHandle(CharonTest):
  """The functions of QSplitterHandle."""

  __needed_application__ = QApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QSplitterHandle::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSplitterHandle.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSplitterHandle.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSplitterHandle.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSplitterHandle.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_made(self) -> None:
    """What a new QSplitterHandle answers."""
    #  QSplitterHandle::QSplitterHandle(Qt::Orientation o, QSplitter *parent)
    parent3 = QSplitter()
    QSplitterHandle(Qt.Orientation.Horizontal, parent3)
    parent4 = QSplitter()
    QSplitterHandle(Qt.Orientation.Vertical, parent4)
