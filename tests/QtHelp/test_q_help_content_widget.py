"""
TestQHelpContentWidget asks each function of QHelpContentWidget what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QModelIndex, QUrl
from cutienator.QtHelp import QHelpContentWidget, QHelpEngine
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHelpContentWidget(CharonTest):
  """The functions of QHelpContentWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QHelpEngine('a.qhc')
    otherHolder = self.otherHolder = QHelpEngine('a.qhc')
    self.one = oneHolder.contentWidget()
    self.other = otherHolder.contentWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHelpContentWidget::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QHelpContentWidget.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QHelpContentWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QHelpContentWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHelpContentWidget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHelpContentWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_index_of(self) -> None:
    """What 'indexOf' answers."""
    one, other = self.one, self.other
    #  QModelIndex QHelpContentWidget::indexOf(const QUrl &link)
    self.assertAnswer(
        one.indexOf(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        QModelIndex())
    self.assertAnswer(
        other.indexOf(QUrl('file:///home/me/notes.txt')), QModelIndex())
