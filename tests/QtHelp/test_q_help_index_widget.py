"""
TestQHelpIndexWidget asks each function of QHelpIndexWidget what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtHelp import QHelpEngine, QHelpIndexWidget
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHelpIndexWidget(CharonTest):
  """The functions of QHelpIndexWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QHelpEngine('a.qhc')
    otherHolder = self.otherHolder = QHelpEngine('a.qhc')
    self.one = oneHolder.indexWidget()
    self.other = otherHolder.indexWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHelpIndexWidget::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QHelpIndexWidget.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QHelpIndexWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QHelpIndexWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHelpIndexWidget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHelpIndexWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_filter_indices(self) -> None:
    """What 'filterIndices' answers."""
    one, other = self.one, self.other
    #  void QHelpIndexWidget::filterIndices(const QString &filter, const
    #      QString &wildcard)
    one.filterIndices('Hello World', 'abcdefgh')
    other.filterIndices('abcdefgh', 'x=1; y=2')
    one.filterIndices('Hello World')

  def test_activate_current_item(self) -> None:
    """What 'activateCurrentItem' answers."""
    one, other = self.one, self.other
    #  void QHelpIndexWidget::activateCurrentItem()
    one.activateCurrentItem()
    other.activateCurrentItem()
