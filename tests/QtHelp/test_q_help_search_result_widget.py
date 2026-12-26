"""
TestQHelpSearchResultWidget asks each function of QHelpSearchResultWidget
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QPoint, QUrl
from cutienator.QtHelp import QHelpEngine, QHelpSearchResultWidget
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHelpSearchResultWidget(CharonTest):
  """The functions of QHelpSearchResultWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QHelpEngine('a.qhc')
    otherHolder = self.otherHolder = QHelpEngine('a.qhc')
    self.one = oneHolder.searchEngine().resultWidget()
    self.other = otherHolder.searchEngine().resultWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHelpSearchResultWidget::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QHelpSearchResultWidget.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QHelpSearchResultWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QHelpSearchResultWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHelpSearchResultWidget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHelpSearchResultWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_link_at(self) -> None:
    """What 'linkAt' answers."""
    one, other = self.one, self.other
    #  QUrl QHelpSearchResultWidget::linkAt(const QPoint &point)
    self.assertAnswer(one.linkAt(QPoint(3, -4)), QUrl())
    self.assertAnswer(other.linkAt(QPoint(-7, 5)), QUrl())

  def test_request_show_link(self) -> None:
    """What 'requestShowLink' answers."""
    one, other = self.one, self.other
    #  void QHelpSearchResultWidget::requestShowLink(const QUrl &url)
    self.assertEmits(
        one.requestShowLink,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.requestShowLink,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QHelpSearchResultWidget::changeEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.changeEvent(event)
