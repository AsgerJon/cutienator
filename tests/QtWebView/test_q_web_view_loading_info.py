"""
TestQWebViewLoadingInfo asks each function of QWebViewLoadingInfo what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebView import QWebViewLoadingInfo

from tests.charon_test import CharonTest


class TestQWebViewLoadingInfo(CharonTest):
  """The functions of QWebViewLoadingInfo."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebViewLoadingInfo()
    self.other = QWebViewLoadingInfo()

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QWebViewLoadingInfo::url() const
    self.assertAnswer(one.url(), QUrl())
    self.assertAnswer(other.url(), QUrl())

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  LoadStatus QWebViewLoadingInfo::status() const
    self.assertAnswer(one.status(), QWebViewLoadingInfo.LoadStatus.Started)
    self.assertAnswer(other.status(), QWebViewLoadingInfo.LoadStatus.Started)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QWebViewLoadingInfo::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug ds, const QWebViewLoadingInfo &info)
    self.assertAnswer(
        self.debugged(one),
        'QWebViewLoadingInfo{QUrl(""), QWebViewLoadingInfo::LoadStatus::Sta'
        'rted, ""} ')
    self.assertAnswer(
        self.debugged(other),
        'QWebViewLoadingInfo{QUrl(""), QWebViewLoadingInfo::LoadStatus::Sta'
        'rted, ""} ')

  def test_made(self) -> None:
    """What a new QWebViewLoadingInfo answers."""
    one, other = self.one, self.other
    #  QWebViewLoadingInfo::QWebViewLoadingInfo()
    made = QWebViewLoadingInfo()
    #  QWebViewLoadingInfo::QWebViewLoadingInfo(const QWebViewLoadingInfo
    #      &other)
    made = QWebViewLoadingInfo(other)
    made = QWebViewLoadingInfo(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QWebViewLoadingInfo::swap(QWebViewLoadingInfo &other)
    one.swap(other)
    other.swap(one)
