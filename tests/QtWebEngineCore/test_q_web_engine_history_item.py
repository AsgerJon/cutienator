"""
TestQWebEngineHistoryItem asks each function of QWebEngineHistoryItem what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDateTime, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineHistoryItem, QWebEnginePage

from tests.charon_test import CharonTest


class TestQWebEngineHistoryItem(CharonTest):
  """The functions of QWebEngineHistoryItem."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QWebEnginePage()
    otherHolder = self.otherHolder = QWebEnginePage()
    self.one = oneHolder.history().currentItem()
    self.other = otherHolder.history().currentItem()

  def test_original_url(self) -> None:
    """What 'originalUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEngineHistoryItem::originalUrl() const
    self.assertAnswer(one.originalUrl(), QUrl())
    self.assertAnswer(other.originalUrl(), QUrl())

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEngineHistoryItem::url() const
    self.assertAnswer(one.url(), QUrl())
    self.assertAnswer(other.url(), QUrl())

  def test_title(self) -> None:
    """What 'title' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineHistoryItem::title() const
    self.assertAnswer(one.title(), '')
    self.assertAnswer(other.title(), '')

  def test_last_visited(self) -> None:
    """What 'lastVisited' answers."""
    one, other = self.one, self.other
    #  QDateTime QWebEngineHistoryItem::lastVisited() const
    self.assertAnswer(one.lastVisited(), QDateTime())
    self.assertAnswer(other.lastVisited(), QDateTime())

  def test_icon_url(self) -> None:
    """What 'iconUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEngineHistoryItem::iconUrl() const
    self.assertAnswer(one.iconUrl(), QUrl())
    self.assertAnswer(other.iconUrl(), QUrl())

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineHistoryItem::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_made(self) -> None:
    """What a new QWebEngineHistoryItem answers."""
    one, other = self.one, self.other
    #  QWebEngineHistoryItem::QWebEngineHistoryItem(const
    #      QWebEngineHistoryItem &other)
    made = QWebEngineHistoryItem(other)
    made = QWebEngineHistoryItem(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QWebEngineHistoryItem::swap(QWebEngineHistoryItem &other)
    one.swap(other)
    other.swap(one)
