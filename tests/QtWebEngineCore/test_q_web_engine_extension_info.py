"""
TestQWebEngineExtensionInfo asks each function of QWebEngineExtensionInfo
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineExtensionInfo

from tests.charon_test import CharonTest


class TestQWebEngineExtensionInfo(CharonTest):
  """The functions of QWebEngineExtensionInfo."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineExtensionInfo()
    self.other = QWebEngineExtensionInfo()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineExtensionInfo::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_id(self) -> None:
    """What 'id' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineExtensionInfo::id() const
    self.assertAnswer(one.id(), '')
    self.assertAnswer(other.id(), '')

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineExtensionInfo::description() const
    self.assertAnswer(one.description(), '')
    self.assertAnswer(other.description(), '')

  def test_path(self) -> None:
    """What 'path' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineExtensionInfo::path() const
    self.assertAnswer(one.path(), '')
    self.assertAnswer(other.path(), '')

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineExtensionInfo::error() const
    self.assertAnswer(one.error(), '')
    self.assertAnswer(other.error(), '')

  def test_action_popup_url(self) -> None:
    """What 'actionPopupUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QWebEngineExtensionInfo::actionPopupUrl() const
    self.assertAnswer(one.actionPopupUrl(), QUrl())
    self.assertAnswer(other.actionPopupUrl(), QUrl())

  def test_is_enabled(self) -> None:
    """What 'isEnabled' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineExtensionInfo::isEnabled() const
    self.assertAnswer(one.isEnabled(), False)
    self.assertAnswer(other.isEnabled(), False)

  def test_is_loaded(self) -> None:
    """What 'isLoaded' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineExtensionInfo::isLoaded() const
    self.assertAnswer(one.isLoaded(), False)
    self.assertAnswer(other.isLoaded(), False)

  def test_is_installed(self) -> None:
    """What 'isInstalled' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineExtensionInfo::isInstalled() const
    self.assertAnswer(one.isInstalled(), False)
    self.assertAnswer(other.isInstalled(), False)

  def test_made(self) -> None:
    """What a new QWebEngineExtensionInfo answers."""
    one, other = self.one, self.other
    #  QWebEngineExtensionInfo::QWebEngineExtensionInfo()
    made = QWebEngineExtensionInfo()
    #  QWebEngineExtensionInfo::QWebEngineExtensionInfo(const
    #      QWebEngineExtensionInfo &other)
    made = QWebEngineExtensionInfo(other)
    made = QWebEngineExtensionInfo(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QWebEngineExtensionInfo::swap(QWebEngineExtensionInfo &other)
    one.swap(other)
    other.swap(one)
