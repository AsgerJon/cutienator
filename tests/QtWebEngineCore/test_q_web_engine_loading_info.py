"""
TestQWebEngineLoadingInfo asks each function of QWebEngineLoadingInfo what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineLoadingInfo

from tests.charon_test import CharonTest


class TestQWebEngineLoadingInfo(CharonTest):
  """The functions of QWebEngineLoadingInfo."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineLoadingInfo()
    self.other = QWebEngineLoadingInfo()

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEngineLoadingInfo::url() const
    self.assertAnswer(one.url(), QUrl())
    self.assertAnswer(other.url(), QUrl())

  def test_is_error_page(self) -> None:
    """What 'isErrorPage' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineLoadingInfo::isErrorPage() const
    self.assertAnswer(one.isErrorPage(), False)
    self.assertAnswer(other.isErrorPage(), False)

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  LoadStatus QWebEngineLoadingInfo::status() const
    self.assertAnswer(
        one.status(), QWebEngineLoadingInfo.LoadStatus.LoadStartedStatus)
    self.assertAnswer(
        other.status(), QWebEngineLoadingInfo.LoadStatus.LoadStartedStatus)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineLoadingInfo::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')

  def test_error_domain(self) -> None:
    """What 'errorDomain' answers."""
    one, other = self.one, self.other
    #  ErrorDomain QWebEngineLoadingInfo::errorDomain() const
    self.assertAnswer(
        one.errorDomain(), QWebEngineLoadingInfo.ErrorDomain.NoErrorDomain)
    self.assertAnswer(
        other.errorDomain(), QWebEngineLoadingInfo.ErrorDomain.NoErrorDomain)

  def test_error_code(self) -> None:
    """What 'errorCode' answers."""
    one, other = self.one, self.other
    #  int QWebEngineLoadingInfo::errorCode() const
    self.assertAnswer(one.errorCode(), 0)
    self.assertAnswer(other.errorCode(), 0)

  def test_is_download(self) -> None:
    """What 'isDownload' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineLoadingInfo::isDownload() const
    self.assertAnswer(one.isDownload(), False)
    self.assertAnswer(other.isDownload(), False)

  def test_made(self) -> None:
    """What a new QWebEngineLoadingInfo answers."""
    one, other = self.one, self.other
    #  QWebEngineLoadingInfo::QWebEngineLoadingInfo()
    made = QWebEngineLoadingInfo()
    #  QWebEngineLoadingInfo::QWebEngineLoadingInfo(const
    #      QWebEngineLoadingInfo &other)
    made = QWebEngineLoadingInfo(other)
    made = QWebEngineLoadingInfo(one)
