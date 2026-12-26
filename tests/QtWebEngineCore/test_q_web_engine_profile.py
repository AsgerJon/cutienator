"""
TestQWebEngineProfile asks each function of QWebEngineProfile what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineProfile

from tests.charon_test import CharonTest


class TestQWebEngineProfile(CharonTest):
  """The functions of QWebEngineProfile."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QWebEngineProfile()
    self.other = QWebEngineProfile()

  def test_cache_path(self) -> None:
    """What 'cachePath' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineProfile::cachePath() const
    self.assertAnswer(one.cachePath(), '')
    self.assertAnswer(other.cachePath(), '')

  def test_http_user_agent(self) -> None:
    """What 'httpUserAgent' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineProfile::httpUserAgent() const
    self.assertAnswer(
        one.httpUserAgent(),
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Ge'
        'cko) QtWebEngine/6.12.0 Chrome/140.0.0.0 Safari/537.36')
    self.assertAnswer(
        other.httpUserAgent(),
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Ge'
        'cko) QtWebEngine/6.12.0 Chrome/140.0.0.0 Safari/537.36')

  def test_http_cache_type(self) -> None:
    """What 'httpCacheType' answers."""
    one, other = self.one, self.other
    #  HttpCacheType QWebEngineProfile::httpCacheType() const
    self.assertAnswer(
        one.httpCacheType(), QWebEngineProfile.HttpCacheType.MemoryHttpCache)
    self.assertAnswer(
        other.httpCacheType(),
        QWebEngineProfile.HttpCacheType.MemoryHttpCache)

  def test_http_accept_language(self) -> None:
    """What 'httpAcceptLanguage' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineProfile::httpAcceptLanguage() const
    self.assertAnswer(one.httpAcceptLanguage(), '')
    self.assertAnswer(other.httpAcceptLanguage(), '')

  def test_persistent_cookies_policy(self) -> None:
    """What 'persistentCookiesPolicy' answers."""
    one, other = self.one, self.other
    #  PersistentCookiesPolicy QWebEngineProfile::persistentCookiesPolicy()
    #      const
    self.assertAnswer(
        one.persistentCookiesPolicy(),
        QWebEngineProfile.PersistentCookiesPolicy.NoPersistentCookies)
    self.assertAnswer(
        other.persistentCookiesPolicy(),
        QWebEngineProfile.PersistentCookiesPolicy.NoPersistentCookies)

  def test_persistent_permissions_policy(self) -> None:
    """What 'persistentPermissionsPolicy' answers."""
    one, other = self.one, self.other
    #  PersistentPermissionsPolicy
    #      QWebEngineProfile::persistentPermissionsPolicy() const
    self.assertAnswer(
        one.persistentPermissionsPolicy(),
        QWebEngineProfile.PersistentPermissionsPolicy.StoreInMemory)
    self.assertAnswer(
        other.persistentPermissionsPolicy(),
        QWebEngineProfile.PersistentPermissionsPolicy.StoreInMemory)

  def test_http_cache_maximum_size(self) -> None:
    """What 'httpCacheMaximumSize' answers."""
    one, other = self.one, self.other
    #  int QWebEngineProfile::httpCacheMaximumSize() const
    self.assertAnswer(one.httpCacheMaximumSize(), 0)
    self.assertAnswer(other.httpCacheMaximumSize(), 0)

  def test_spell_check_languages(self) -> None:
    """What 'spellCheckLanguages' answers."""
    one, other = self.one, self.other
    #  QStringList QWebEngineProfile::spellCheckLanguages() const
    self.assertAnswer(one.spellCheckLanguages(), QStringList([]))
    self.assertAnswer(other.spellCheckLanguages(), QStringList([]))

  def test_is_spell_check_enabled(self) -> None:
    """What 'isSpellCheckEnabled' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineProfile::isSpellCheckEnabled() const
    self.assertAnswer(one.isSpellCheckEnabled(), False)
    self.assertAnswer(other.isSpellCheckEnabled(), False)

  def test_is_push_service_enabled(self) -> None:
    """What 'isPushServiceEnabled' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineProfile::isPushServiceEnabled() const
    self.assertAnswer(one.isPushServiceEnabled(), False)
    self.assertAnswer(other.isPushServiceEnabled(), False)

  def test_set_persistent_storage_path(self) -> None:
    """What 'setPersistentStoragePath' answers."""
    one, other = self.one, self.other
    #  void QWebEngineProfile::setPersistentStoragePath(const QString &path)
    one.setPersistentStoragePath('Hello World')
    self.assertAnswer(one.persistentStoragePath(), 'Hello World')
    other.setPersistentStoragePath('abcdefgh')
    self.assertAnswer(other.persistentStoragePath(), 'abcdefgh')

  def test_set_cache_path(self) -> None:
    """What 'setCachePath' answers."""
    one, other = self.one, self.other
    #  void QWebEngineProfile::setCachePath(const QString &path)
    one.setCachePath('Hello World')
    other.setCachePath('abcdefgh')

  def test_set_http_user_agent(self) -> None:
    """What 'setHttpUserAgent' answers."""
    one, other = self.one, self.other
    #  void QWebEngineProfile::setHttpUserAgent(const QString &userAgent)
    one.setHttpUserAgent('Hello World')
    self.assertAnswer(one.httpUserAgent(), 'Hello World')
    other.setHttpUserAgent('abcdefgh')
    self.assertAnswer(other.httpUserAgent(), 'abcdefgh')

  def test_set_http_cache_type(self) -> None:
    """What 'setHttpCacheType' answers."""
    one, other = self.one, self.other
    #  void
    #      QWebEngineProfile::setHttpCacheType(QWebEngineProfile::HttpCacheTy
    #      pe a0)
    one.setHttpCacheType(QWebEngineProfile.HttpCacheType.DiskHttpCache)
    other.setHttpCacheType(QWebEngineProfile.HttpCacheType.NoCache)
    self.assertAnswer(
        other.httpCacheType(), QWebEngineProfile.HttpCacheType.NoCache)

  def test_set_http_accept_language(self) -> None:
    """What 'setHttpAcceptLanguage' answers."""
    one, other = self.one, self.other
    #  void QWebEngineProfile::setHttpAcceptLanguage(const QString
    #      &httpAcceptLanguage)
    one.setHttpAcceptLanguage('Hello World')
    self.assertAnswer(one.httpAcceptLanguage(), 'Hello World')
    other.setHttpAcceptLanguage('abcdefgh')
    self.assertAnswer(other.httpAcceptLanguage(), 'abcdefgh')

  def test_set_persistent_cookies_policy(self) -> None:
    """What 'setPersistentCookiesPolicy' answers."""
    one, other = self.one, self.other
    #  void QWebEngineProfile::setPersistentCookiesPolicy(QWebEngineProfile::
    #      PersistentCookiesPolicy a0)
    one.setPersistentCookiesPolicy(
        QWebEngineProfile.PersistentCookiesPolicy.AllowPersistentCookies)
    other.setPersistentCookiesPolicy(
        QWebEngineProfile.PersistentCookiesPolicy.OnlyPersistentCookies)

  def test_set_persistent_permissions_policy(self) -> None:
    """What 'setPersistentPermissionsPolicy' answers."""
    one, other = self.one, self.other
    #  void QWebEngineProfile::setPersistentPermissionsPolicy(
    #      QWebEngineProfile::PersistentPermissionsPolicy a0)
    one.setPersistentPermissionsPolicy(
        QWebEngineProfile.PersistentPermissionsPolicy.StoreInMemory)
    other.setPersistentPermissionsPolicy(
        QWebEngineProfile.PersistentPermissionsPolicy.StoreOnDisk)

  def test_set_http_cache_maximum_size(self) -> None:
    """What 'setHttpCacheMaximumSize' answers."""
    one, other = self.one, self.other
    #  void QWebEngineProfile::setHttpCacheMaximumSize(int maxSize)
    one.setHttpCacheMaximumSize(2)
    self.assertAnswer(one.httpCacheMaximumSize(), 2)
    other.setHttpCacheMaximumSize(3)
    self.assertAnswer(other.httpCacheMaximumSize(), 3)

  def test_set_spell_check_languages(self) -> None:
    """What 'setSpellCheckLanguages' answers."""
    one, other = self.one, self.other
    #  void QWebEngineProfile::setSpellCheckLanguages(const QStringList
    #      &languages)
    one.setSpellCheckLanguages(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.spellCheckLanguages(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setSpellCheckLanguages(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.spellCheckLanguages(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_spell_check_enabled(self) -> None:
    """What 'setSpellCheckEnabled' answers."""
    one, other = self.one, self.other
    #  void QWebEngineProfile::setSpellCheckEnabled(bool enabled)
    one.setSpellCheckEnabled(True)
    other.setSpellCheckEnabled(False)

  def test_set_download_path(self) -> None:
    """What 'setDownloadPath' answers."""
    one, other = self.one, self.other
    #  void QWebEngineProfile::setDownloadPath(const QString &path)
    one.setDownloadPath('Hello World')
    self.assertAnswer(one.downloadPath(), 'Hello World')
    other.setDownloadPath('abcdefgh')
    self.assertAnswer(other.downloadPath(), 'abcdefgh')

  def test_set_push_service_enabled(self) -> None:
    """What 'setPushServiceEnabled' answers."""
    one, other = self.one, self.other
    #  void QWebEngineProfile::setPushServiceEnabled(bool enabled)
    one.setPushServiceEnabled(True)
    self.assertAnswer(one.isPushServiceEnabled(), True)
    other.setPushServiceEnabled(False)

  def test_made(self) -> None:
    """What a new QWebEngineProfile answers."""
    #  QWebEngineProfile::QWebEngineProfile(QObject *parent)
    parent = QObject()
    made = QWebEngineProfile(parent)
    parent2 = QObject()
    made = QWebEngineProfile(parent2)
    made = QWebEngineProfile()
    #  QWebEngineProfile::QWebEngineProfile(const QString &name, QObject
    #      *parent)
    parent3 = QObject()
    made = QWebEngineProfile('Hello World', parent3)
    self.assertAnswer(
        made.httpCacheType(), QWebEngineProfile.HttpCacheType.DiskHttpCache)
    self.assertAnswer(
        made.persistentCookiesPolicy(),
        QWebEngineProfile.PersistentCookiesPolicy.AllowPersistentCookies)
    self.assertAnswer(
        made.persistentPermissionsPolicy(),
        QWebEngineProfile.PersistentPermissionsPolicy.StoreOnDisk)
    parent4 = QObject()
    made = QWebEngineProfile('abcdefgh', parent4)
    self.assertAnswer(
        made.httpCacheType(), QWebEngineProfile.HttpCacheType.DiskHttpCache)
    self.assertAnswer(
        made.persistentCookiesPolicy(),
        QWebEngineProfile.PersistentCookiesPolicy.AllowPersistentCookies)
    self.assertAnswer(
        made.persistentPermissionsPolicy(),
        QWebEngineProfile.PersistentPermissionsPolicy.StoreOnDisk)
    made = QWebEngineProfile('Hello World')
    self.assertAnswer(
        made.httpCacheType(), QWebEngineProfile.HttpCacheType.DiskHttpCache)
    self.assertAnswer(
        made.persistentCookiesPolicy(),
        QWebEngineProfile.PersistentCookiesPolicy.AllowPersistentCookies)
    self.assertAnswer(
        made.persistentPermissionsPolicy(),
        QWebEngineProfile.PersistentPermissionsPolicy.StoreOnDisk)

  def test_clear_http_cache_completed(self) -> None:
    """What 'clearHttpCacheCompleted' answers."""
    one, other = self.one, self.other
    #  void QWebEngineProfile::clearHttpCacheCompleted()
    self.assertEmits(one.clearHttpCacheCompleted, (), ())
    self.assertEmits(other.clearHttpCacheCompleted, (), ())
