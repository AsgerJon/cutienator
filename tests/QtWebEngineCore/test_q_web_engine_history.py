"""
TestQWebEngineHistory asks each function of QWebEngineHistory what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QDateTime, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineHistory
from cutienator.QtWebEngineCore import QWebEngineHistoryItem
from cutienator.QtWebEngineCore import QWebEngineHistoryModel, QWebEnginePage

from tests.charon_test import CharonTest


class TestQWebEngineHistory(CharonTest):
  """The functions of QWebEngineHistory."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QWebEnginePage()
    otherHolder = self.otherHolder = QWebEnginePage()
    self.one = oneHolder.history()
    self.other = otherHolder.history()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWebEngineHistory::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWebEngineHistory.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QWebEngineHistory.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWebEngineHistory.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWebEngineHistory.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWebEngineHistory::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_items(self) -> None:
    """What 'items' answers."""
    one, other = self.one, self.other
    #  QList<QWebEngineHistoryItem> QWebEngineHistory::items() const
    self.assertEqual(len(one.items()), 0)
    self.assertEqual(len(other.items()), 0)

  def test_back_items(self) -> None:
    """What 'backItems' answers."""
    one, other = self.one, self.other
    #  QList<QWebEngineHistoryItem> QWebEngineHistory::backItems(int
    #      maxItems) const
    self.assertEqual(len(one.backItems(2)), 0)
    self.assertEqual(len(other.backItems(3)), 0)

  def test_forward_items(self) -> None:
    """What 'forwardItems' answers."""
    one, other = self.one, self.other
    #  QList<QWebEngineHistoryItem> QWebEngineHistory::forwardItems(int
    #      maxItems) const
    self.assertEqual(len(one.forwardItems(2)), 0)
    self.assertEqual(len(other.forwardItems(3)), 0)

  def test_can_go_back(self) -> None:
    """What 'canGoBack' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineHistory::canGoBack() const
    self.assertAnswer(one.canGoBack(), False)
    self.assertAnswer(other.canGoBack(), False)

  def test_can_go_forward(self) -> None:
    """What 'canGoForward' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineHistory::canGoForward() const
    self.assertAnswer(one.canGoForward(), False)
    self.assertAnswer(other.canGoForward(), False)

  def test_back_item(self) -> None:
    """What 'backItem' answers."""
    one, other = self.one, self.other
    #  QWebEngineHistoryItem QWebEngineHistory::backItem() const
    given = one.backItem()
    self.assertIs(type(given), QWebEngineHistoryItem)
    self.assertAnswer(given.originalUrl(), QUrl())
    self.assertAnswer(given.url(), QUrl())
    self.assertAnswer(given.title(), '')
    self.assertAnswer(given.lastVisited(), QDateTime())
    self.assertAnswer(given.iconUrl(), QUrl())
    self.assertAnswer(given.isValid(), False)
    given = other.backItem()
    self.assertIs(type(given), QWebEngineHistoryItem)
    self.assertAnswer(given.originalUrl(), QUrl())
    self.assertAnswer(given.url(), QUrl())
    self.assertAnswer(given.title(), '')
    self.assertAnswer(given.lastVisited(), QDateTime())
    self.assertAnswer(given.iconUrl(), QUrl())
    self.assertAnswer(given.isValid(), False)

  def test_current_item(self) -> None:
    """What 'currentItem' answers."""
    one, other = self.one, self.other
    #  QWebEngineHistoryItem QWebEngineHistory::currentItem() const
    given = one.currentItem()
    self.assertIs(type(given), QWebEngineHistoryItem)
    self.assertAnswer(given.originalUrl(), QUrl())
    self.assertAnswer(given.url(), QUrl())
    self.assertAnswer(given.title(), '')
    self.assertAnswer(given.lastVisited(), QDateTime())
    self.assertAnswer(given.iconUrl(), QUrl())
    self.assertAnswer(given.isValid(), False)
    given = other.currentItem()
    self.assertIs(type(given), QWebEngineHistoryItem)
    self.assertAnswer(given.originalUrl(), QUrl())
    self.assertAnswer(given.url(), QUrl())
    self.assertAnswer(given.title(), '')
    self.assertAnswer(given.lastVisited(), QDateTime())
    self.assertAnswer(given.iconUrl(), QUrl())
    self.assertAnswer(given.isValid(), False)

  def test_forward_item(self) -> None:
    """What 'forwardItem' answers."""
    one, other = self.one, self.other
    #  QWebEngineHistoryItem QWebEngineHistory::forwardItem() const
    given = one.forwardItem()
    self.assertIs(type(given), QWebEngineHistoryItem)
    self.assertAnswer(given.originalUrl(), QUrl())
    self.assertAnswer(given.url(), QUrl())
    self.assertAnswer(given.title(), '')
    self.assertAnswer(given.lastVisited(), QDateTime())
    self.assertAnswer(given.iconUrl(), QUrl())
    self.assertAnswer(given.isValid(), False)
    given = other.forwardItem()
    self.assertIs(type(given), QWebEngineHistoryItem)
    self.assertAnswer(given.originalUrl(), QUrl())
    self.assertAnswer(given.url(), QUrl())
    self.assertAnswer(given.title(), '')
    self.assertAnswer(given.lastVisited(), QDateTime())
    self.assertAnswer(given.iconUrl(), QUrl())
    self.assertAnswer(given.isValid(), False)

  def test_item_at(self) -> None:
    """What 'itemAt' answers."""
    one, other = self.one, self.other
    #  QWebEngineHistoryItem QWebEngineHistory::itemAt(int i) const
    given = one.itemAt(2)
    self.assertIs(type(given), QWebEngineHistoryItem)
    self.assertAnswer(given.originalUrl(), QUrl())
    self.assertAnswer(given.url(), QUrl())
    self.assertAnswer(given.title(), '')
    self.assertAnswer(given.lastVisited(), QDateTime())
    self.assertAnswer(given.iconUrl(), QUrl())
    self.assertAnswer(given.isValid(), False)
    given = other.itemAt(3)
    self.assertIs(type(given), QWebEngineHistoryItem)
    self.assertAnswer(given.originalUrl(), QUrl())
    self.assertAnswer(given.url(), QUrl())
    self.assertAnswer(given.title(), '')
    self.assertAnswer(given.lastVisited(), QDateTime())
    self.assertAnswer(given.iconUrl(), QUrl())
    self.assertAnswer(given.isValid(), False)

  def test_current_item_index(self) -> None:
    """What 'currentItemIndex' answers."""
    one, other = self.one, self.other
    #  int QWebEngineHistory::currentItemIndex() const
    self.assertAnswer(one.currentItemIndex(), -1)
    self.assertAnswer(other.currentItemIndex(), -1)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QWebEngineHistory::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_items_model(self) -> None:
    """What 'itemsModel' answers."""
    one, other = self.one, self.other
    #  QWebEngineHistoryModel *QWebEngineHistory::itemsModel() const
    self.assertIs(type(one.itemsModel()), QWebEngineHistoryModel)
    self.assertIs(type(other.itemsModel()), QWebEngineHistoryModel)

  def test_back_items_model(self) -> None:
    """What 'backItemsModel' answers."""
    one, other = self.one, self.other
    #  QWebEngineHistoryModel *QWebEngineHistory::backItemsModel() const
    self.assertIs(type(one.backItemsModel()), QWebEngineHistoryModel)
    self.assertIs(type(other.backItemsModel()), QWebEngineHistoryModel)

  def test_forward_items_model(self) -> None:
    """What 'forwardItemsModel' answers."""
    one, other = self.one, self.other
    #  QWebEngineHistoryModel *QWebEngineHistory::forwardItemsModel() const
    self.assertIs(type(one.forwardItemsModel()), QWebEngineHistoryModel)
    self.assertIs(type(other.forwardItemsModel()), QWebEngineHistoryModel)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &a0, const QWebEngineHistory &a1)
    self.assertAnswer(
        self.written(one),
        QByteArray(b'\x00\x00\x00\x04\x00\x00\x00\x00\xff\xff\xff\xff'))
    self.assertAnswer(
        self.written(other),
        QByteArray(b'\x00\x00\x00\x04\x00\x00\x00\x00\xff\xff\xff\xff'))

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QWebEngineHistory::clear()
    one.clear()
    other.clear()

  def test_back(self) -> None:
    """What 'back' answers."""
    one, other = self.one, self.other
    #  void QWebEngineHistory::back()
    one.back()
    other.back()

  def test_forward(self) -> None:
    """What 'forward' answers."""
    one, other = self.one, self.other
    #  void QWebEngineHistory::forward()
    one.forward()
    other.forward()
