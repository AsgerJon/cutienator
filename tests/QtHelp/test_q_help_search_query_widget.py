"""
TestQHelpSearchQueryWidget asks each function of QHelpSearchQueryWidget what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEvent, QList, QRect, QSize, QStringList, Qt
from cutienator.QtGui import QFocusEvent
from cutienator.QtHelp import QHelpEngine, QHelpSearchQuery
from cutienator.QtHelp import QHelpSearchQueryWidget
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQHelpSearchQueryWidget(CharonTest):
  """The functions of QHelpSearchQueryWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QHelpEngine('a.qhc')
    otherHolder = self.otherHolder = QHelpEngine('a.qhc')
    self.one = oneHolder.searchEngine().queryWidget()
    self.other = otherHolder.searchEngine().queryWidget()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHelpSearchQueryWidget::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QHelpSearchQueryWidget.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QHelpSearchQueryWidget.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QHelpSearchQueryWidget.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHelpSearchQueryWidget.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHelpSearchQueryWidget::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_query(self) -> None:
    """What 'query' answers."""
    one, other = self.one, self.other
    #  QList<QHelpSearchQuery> QHelpSearchQueryWidget::query() const
    self.assertEqual(len(one.query()), 1)
    self.assertEqual(len(other.query()), 1)

  def test_search_input(self) -> None:
    """What 'searchInput' answers."""
    one, other = self.one, self.other
    #  QString QHelpSearchQueryWidget::searchInput() const
    self.assertAnswer(one.searchInput(), '')
    self.assertAnswer(other.searchInput(), '')

  def test_is_compact_mode(self) -> None:
    """What 'isCompactMode' answers."""
    one, other = self.one, self.other
    #  bool QHelpSearchQueryWidget::isCompactMode() const
    self.assertAnswer(one.isCompactMode(), True)
    self.assertAnswer(other.isCompactMode(), True)

  def test_set_query(self) -> None:
    """What 'setQuery' answers."""
    one, other = self.one, self.other
    #  void QHelpSearchQueryWidget::setQuery(const QList<QHelpSearchQuery>
    #      &queryList)
    one.setQuery(
        QList[QHelpSearchQuery](
            [
                QHelpSearchQuery(
                    QHelpSearchQuery.FieldName.FUZZY,
                    QStringList(
                        ['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])),
                QHelpSearchQuery(),
                QHelpSearchQuery(
                    QHelpSearchQuery.FieldName.FUZZY,
                    QStringList(
                        ['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))]))
    self.assertAnswer(one.searchInput(), 'a bc def gh i jk lmn op')
    other.setQuery(
        QList[QHelpSearchQuery](
            [
                QHelpSearchQuery(),
                QHelpSearchQuery(
                    QHelpSearchQuery.FieldName.FUZZY,
                    QStringList(
                        ['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])),
                QHelpSearchQuery()]))

  def test_set_search_input(self) -> None:
    """What 'setSearchInput' answers."""
    one, other = self.one, self.other
    #  void QHelpSearchQueryWidget::setSearchInput(const QString
    #      &searchInput)
    one.setSearchInput('Hello World')
    self.assertAnswer(one.searchInput(), 'Hello World')
    other.setSearchInput('abcdefgh')
    self.assertAnswer(other.searchInput(), 'abcdefgh')

  def test_set_compact_mode(self) -> None:
    """What 'setCompactMode' answers."""
    one, other = self.one, self.other
    #  void QHelpSearchQueryWidget::setCompactMode(bool on)
    one.setCompactMode(True)
    other.setCompactMode(False)
    self.assertAnswer(other.isCompactMode(), False)

  def test_made(self) -> None:
    """What a new QHelpSearchQueryWidget answers."""
    #  QHelpSearchQueryWidget::QHelpSearchQueryWidget(QWidget *parent)
    parent = QWidget()
    made = QHelpSearchQueryWidget(parent)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    parent2 = QWidget()
    made = QHelpSearchQueryWidget(parent2)
    self.assertAnswer(made.isTopLevel(), False)
    self.assertAnswer(made.isWindow(), False)
    self.assertAnswer(made.frameGeometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.geometry(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.normalGeometry(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.frameSize(), QSize(100, 30))
    self.assertAnswer(made.size(), QSize(100, 30))
    self.assertAnswer(made.width(), 100)
    self.assertAnswer(made.height(), 30)
    self.assertAnswer(made.rect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.isHidden(), False)
    self.assertAnswer(made.contentsRect(), QRect(0, 0, 100, 30))
    self.assertAnswer(made.windowFlags(), Qt.WindowFlags(-2013204480))
    self.assertAnswer(made.windowType(), Qt.WindowType.Widget)
    made = QHelpSearchQueryWidget()

  def test_expand_extended_search(self) -> None:
    """What 'expandExtendedSearch' answers."""
    one, other = self.one, self.other
    #  void QHelpSearchQueryWidget::expandExtendedSearch()
    one.expandExtendedSearch()
    other.expandExtendedSearch()

  def test_collapse_extended_search(self) -> None:
    """What 'collapseExtendedSearch' answers."""
    one, other = self.one, self.other
    #  void QHelpSearchQueryWidget::collapseExtendedSearch()
    one.collapseExtendedSearch()
    other.collapseExtendedSearch()

  def test_search(self) -> None:
    """What 'search' answers."""
    one, other = self.one, self.other
    #  void QHelpSearchQueryWidget::search()
    self.assertEmits(one.search, (), ())
    self.assertEmits(other.search, (), ())

  def test_focus_in_event(self) -> None:
    """What 'focusInEvent' answers."""
    one, other = self.one, self.other
    #  void QHelpSearchQueryWidget::focusInEvent(QFocusEvent *focusEvent)
    focusEvent = QFocusEvent(
        QEvent.Type.FocusIn, Qt.FocusReason.MouseFocusReason)
    one.focusInEvent(focusEvent)
    focusEvent = QFocusEvent(
        QEvent.Type.FocusOut, Qt.FocusReason.TabFocusReason)
    other.focusInEvent(focusEvent)

  def test_change_event(self) -> None:
    """What 'changeEvent' answers."""
    one, other = self.one, self.other
    #  void QHelpSearchQueryWidget::changeEvent(QEvent *event)
    event = QEvent(QEvent.Type.EnabledChange)
    one.changeEvent(event)
    event = QEvent(QEvent.Type.Leave)
    other.changeEvent(event)
