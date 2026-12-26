"""
TestQQuickWebEngineProfile asks each function of QQuickWebEngineProfile what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineQuick import QQuickWebEngineProfile

from tests.charon_test import CharonTest


class TestQQuickWebEngineProfile(CharonTest):
  """The functions of QQuickWebEngineProfile."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuickWebEngineProfile()
    self.other = QQuickWebEngineProfile()

  def test_storage_name(self) -> None:
    """What 'storageName' answers."""
    one, other = self.one, self.other
    #  QString QQuickWebEngineProfile::storageName() const
    self.assertAnswer(one.storageName(), '')
    self.assertAnswer(other.storageName(), '')

  def test_is_off_the_record(self) -> None:
    """What 'isOffTheRecord' answers."""
    one, other = self.one, self.other
    #  bool QQuickWebEngineProfile::isOffTheRecord() const
    self.assertAnswer(one.isOffTheRecord(), True)
    self.assertAnswer(other.isOffTheRecord(), True)

  def test_cache_path(self) -> None:
    """What 'cachePath' answers."""
    one, other = self.one, self.other
    #  QString QQuickWebEngineProfile::cachePath() const
    self.assertAnswer(one.cachePath(), '')
    self.assertAnswer(other.cachePath(), '')

  def test_http_user_agent(self) -> None:
    """What 'httpUserAgent' answers."""
    one, other = self.one, self.other
    #  QString QQuickWebEngineProfile::httpUserAgent() const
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
    #  HttpCacheType QQuickWebEngineProfile::httpCacheType() const
    self.assertAnswer(
        one.httpCacheType(),
        QQuickWebEngineProfile.HttpCacheType.MemoryHttpCache)
    self.assertAnswer(
        other.httpCacheType(),
        QQuickWebEngineProfile.HttpCacheType.MemoryHttpCache)

  def test_persistent_cookies_policy(self) -> None:
    """What 'persistentCookiesPolicy' answers."""
    one, other = self.one, self.other
    #  PersistentCookiesPolicy
    #      QQuickWebEngineProfile::persistentCookiesPolicy() const
    self.assertAnswer(
        one.persistentCookiesPolicy(),
        QQuickWebEngineProfile.PersistentCookiesPolicy.NoPersistentCookies)
    self.assertAnswer(
        other.persistentCookiesPolicy(),
        QQuickWebEngineProfile.PersistentCookiesPolicy.NoPersistentCookies)

  def test_persistent_permissions_policy(self) -> None:
    """What 'persistentPermissionsPolicy' answers."""
    one, other = self.one, self.other
    #  PersistentPermissionsPolicy
    #      QQuickWebEngineProfile::persistentPermissionsPolicy() const
    self.assertAnswer(
        one.persistentPermissionsPolicy(),
        QQuickWebEngineProfile.PersistentPermissionsPolicy.StoreInMemory)
    self.assertAnswer(
        other.persistentPermissionsPolicy(),
        QQuickWebEngineProfile.PersistentPermissionsPolicy.StoreInMemory)

  def test_http_cache_maximum_size(self) -> None:
    """What 'httpCacheMaximumSize' answers."""
    one, other = self.one, self.other
    #  int QQuickWebEngineProfile::httpCacheMaximumSize() const
    self.assertAnswer(one.httpCacheMaximumSize(), 0)
    self.assertAnswer(other.httpCacheMaximumSize(), 0)

  def test_http_accept_language(self) -> None:
    """What 'httpAcceptLanguage' answers."""
    one, other = self.one, self.other
    #  QString QQuickWebEngineProfile::httpAcceptLanguage() const
    self.assertAnswer(one.httpAcceptLanguage(), '')
    self.assertAnswer(other.httpAcceptLanguage(), '')

  def test_spell_check_languages(self) -> None:
    """What 'spellCheckLanguages' answers."""
    one, other = self.one, self.other
    #  QStringList QQuickWebEngineProfile::spellCheckLanguages() const
    self.assertAnswer(one.spellCheckLanguages(), QStringList([]))
    self.assertAnswer(other.spellCheckLanguages(), QStringList([]))

  def test_is_spell_check_enabled(self) -> None:
    """What 'isSpellCheckEnabled' answers."""
    one, other = self.one, self.other
    #  bool QQuickWebEngineProfile::isSpellCheckEnabled() const
    self.assertAnswer(one.isSpellCheckEnabled(), False)
    self.assertAnswer(other.isSpellCheckEnabled(), False)

  def test_is_push_service_enabled(self) -> None:
    """What 'isPushServiceEnabled' answers."""
    one, other = self.one, self.other
    #  bool QQuickWebEngineProfile::isPushServiceEnabled() const
    self.assertAnswer(one.isPushServiceEnabled(), False)
    self.assertAnswer(other.isPushServiceEnabled(), False)

  def test_set_storage_name(self) -> None:
    """What 'setStorageName' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::setStorageName(const QString &name)
    one.setStorageName('Hello World')
    self.assertAnswer(one.storageName(), 'Hello World')
    other.setStorageName('abcdefgh')
    self.assertAnswer(other.storageName(), 'abcdefgh')

  def test_set_off_the_record(self) -> None:
    """What 'setOffTheRecord' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::setOffTheRecord(bool offTheRecord)
    one.setOffTheRecord(True)
    other.setOffTheRecord(False)

  def test_set_persistent_storage_path(self) -> None:
    """What 'setPersistentStoragePath' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::setPersistentStoragePath(const QString
    #      &path)
    one.setPersistentStoragePath('Hello World')
    self.assertAnswer(one.persistentStoragePath(), 'Hello World')
    other.setPersistentStoragePath('abcdefgh')
    self.assertAnswer(other.persistentStoragePath(), 'abcdefgh')

  def test_set_cache_path(self) -> None:
    """What 'setCachePath' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::setCachePath(const QString &path)
    one.setCachePath('Hello World')
    other.setCachePath('abcdefgh')

  def test_set_http_user_agent(self) -> None:
    """What 'setHttpUserAgent' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::setHttpUserAgent(const QString
    #      &userAgent)
    one.setHttpUserAgent('Hello World')
    self.assertAnswer(one.httpUserAgent(), 'Hello World')
    other.setHttpUserAgent('abcdefgh')
    self.assertAnswer(other.httpUserAgent(), 'abcdefgh')

  def test_set_http_cache_type(self) -> None:
    """What 'setHttpCacheType' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::setHttpCacheType(QQuickWebEngineProfile::
    #      HttpCacheType a0)
    one.setHttpCacheType(QQuickWebEngineProfile.HttpCacheType.DiskHttpCache)
    other.setHttpCacheType(QQuickWebEngineProfile.HttpCacheType.NoCache)
    self.assertAnswer(
        other.httpCacheType(), QQuickWebEngineProfile.HttpCacheType.NoCache)

  def test_set_persistent_cookies_policy(self) -> None:
    """What 'setPersistentCookiesPolicy' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::setPersistentCookiesPolicy(
    #      QQuickWebEngineProfile::PersistentCookiesPolicy a0)
    one.setPersistentCookiesPolicy(
        QQuickWebEngineProfile.PersistentCookiesPolicy
        .AllowPersistentCookies)
    other.setPersistentCookiesPolicy(
        QQuickWebEngineProfile.PersistentCookiesPolicy.OnlyPersistentCookies)

  def test_set_persistent_permissions_policy(self) -> None:
    """What 'setPersistentPermissionsPolicy' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::setPersistentPermissionsPolicy(
    #      QQuickWebEngineProfile::PersistentPermissionsPolicy a0)
    one.setPersistentPermissionsPolicy(
        QQuickWebEngineProfile.PersistentPermissionsPolicy.StoreInMemory)
    other.setPersistentPermissionsPolicy(
        QQuickWebEngineProfile.PersistentPermissionsPolicy.StoreOnDisk)

  def test_set_http_cache_maximum_size(self) -> None:
    """What 'setHttpCacheMaximumSize' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::setHttpCacheMaximumSize(int maxSize)
    one.setHttpCacheMaximumSize(2)
    self.assertAnswer(one.httpCacheMaximumSize(), 2)
    other.setHttpCacheMaximumSize(3)
    self.assertAnswer(other.httpCacheMaximumSize(), 3)

  def test_set_http_accept_language(self) -> None:
    """What 'setHttpAcceptLanguage' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::setHttpAcceptLanguage(const QString
    #      &httpAcceptLanguage)
    one.setHttpAcceptLanguage('Hello World')
    self.assertAnswer(one.httpAcceptLanguage(), 'Hello World')
    other.setHttpAcceptLanguage('abcdefgh')
    self.assertAnswer(other.httpAcceptLanguage(), 'abcdefgh')

  def test_set_spell_check_languages(self) -> None:
    """What 'setSpellCheckLanguages' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::setSpellCheckLanguages(const QStringList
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
    #  void QQuickWebEngineProfile::setSpellCheckEnabled(bool enabled)
    one.setSpellCheckEnabled(True)
    other.setSpellCheckEnabled(False)

  def test_set_download_path(self) -> None:
    """What 'setDownloadPath' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::setDownloadPath(const QString &path)
    one.setDownloadPath('Hello World')
    self.assertAnswer(one.downloadPath(), 'Hello World')
    other.setDownloadPath('abcdefgh')
    self.assertAnswer(other.downloadPath(), 'abcdefgh')

  def test_set_push_service_enabled(self) -> None:
    """What 'setPushServiceEnabled' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::setPushServiceEnabled(bool enable)
    one.setPushServiceEnabled(True)
    self.assertAnswer(one.isPushServiceEnabled(), True)
    other.setPushServiceEnabled(False)

  def test_made(self) -> None:
    """What a new QQuickWebEngineProfile answers."""
    #  QQuickWebEngineProfile::QQuickWebEngineProfile(QObject *parent)
    parent = QObject()
    made = QQuickWebEngineProfile(parent)
    parent2 = QObject()
    made = QQuickWebEngineProfile(parent2)
    made = QQuickWebEngineProfile()
    #  QQuickWebEngineProfile::QQuickWebEngineProfile(const QString
    #      &storageName, QObject *parent)
    parent3 = QObject()
    made = QQuickWebEngineProfile('Hello World', parent3)
    self.assertAnswer(made.storageName(), 'Hello World')
    self.assertAnswer(made.isOffTheRecord(), False)
    self.assertAnswer(
        made.httpCacheType(),
        QQuickWebEngineProfile.HttpCacheType.DiskHttpCache)
    self.assertAnswer(
        made.persistentCookiesPolicy(),
        QQuickWebEngineProfile.PersistentCookiesPolicy
        .AllowPersistentCookies)
    self.assertAnswer(
        made.persistentPermissionsPolicy(),
        QQuickWebEngineProfile.PersistentPermissionsPolicy.StoreOnDisk)
    parent4 = QObject()
    made = QQuickWebEngineProfile('abcdefgh', parent4)
    self.assertAnswer(made.storageName(), 'abcdefgh')
    self.assertAnswer(made.isOffTheRecord(), False)
    self.assertAnswer(
        made.httpCacheType(),
        QQuickWebEngineProfile.HttpCacheType.DiskHttpCache)
    self.assertAnswer(
        made.persistentCookiesPolicy(),
        QQuickWebEngineProfile.PersistentCookiesPolicy
        .AllowPersistentCookies)
    self.assertAnswer(
        made.persistentPermissionsPolicy(),
        QQuickWebEngineProfile.PersistentPermissionsPolicy.StoreOnDisk)
    made = QQuickWebEngineProfile('Hello World')
    self.assertAnswer(made.storageName(), 'Hello World')
    self.assertAnswer(made.isOffTheRecord(), False)
    self.assertAnswer(
        made.httpCacheType(),
        QQuickWebEngineProfile.HttpCacheType.DiskHttpCache)
    self.assertAnswer(
        made.persistentCookiesPolicy(),
        QQuickWebEngineProfile.PersistentCookiesPolicy
        .AllowPersistentCookies)
    self.assertAnswer(
        made.persistentPermissionsPolicy(),
        QQuickWebEngineProfile.PersistentPermissionsPolicy.StoreOnDisk)

  def test_storage_name_changed(self) -> None:
    """What 'storageNameChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::storageNameChanged()
    self.assertEmits(one.storageNameChanged, (), ())
    self.assertEmits(other.storageNameChanged, (), ())

  def test_off_the_record_changed(self) -> None:
    """What 'offTheRecordChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::offTheRecordChanged()
    self.assertEmits(one.offTheRecordChanged, (), ())
    self.assertEmits(other.offTheRecordChanged, (), ())

  def test_persistent_storage_path_changed(self) -> None:
    """What 'persistentStoragePathChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::persistentStoragePathChanged()
    self.assertEmits(one.persistentStoragePathChanged, (), ())
    self.assertEmits(other.persistentStoragePathChanged, (), ())

  def test_cache_path_changed(self) -> None:
    """What 'cachePathChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::cachePathChanged()
    self.assertEmits(one.cachePathChanged, (), ())
    self.assertEmits(other.cachePathChanged, (), ())

  def test_http_user_agent_changed(self) -> None:
    """What 'httpUserAgentChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::httpUserAgentChanged()
    self.assertEmits(one.httpUserAgentChanged, (), ())
    self.assertEmits(other.httpUserAgentChanged, (), ())

  def test_http_cache_type_changed(self) -> None:
    """What 'httpCacheTypeChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::httpCacheTypeChanged()
    self.assertEmits(one.httpCacheTypeChanged, (), ())
    self.assertEmits(other.httpCacheTypeChanged, (), ())

  def test_persistent_cookies_policy_changed(self) -> None:
    """What 'persistentCookiesPolicyChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::persistentCookiesPolicyChanged()
    self.assertEmits(one.persistentCookiesPolicyChanged, (), ())
    self.assertEmits(other.persistentCookiesPolicyChanged, (), ())

  def test_http_cache_maximum_size_changed(self) -> None:
    """What 'httpCacheMaximumSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::httpCacheMaximumSizeChanged()
    self.assertEmits(one.httpCacheMaximumSizeChanged, (), ())
    self.assertEmits(other.httpCacheMaximumSizeChanged, (), ())

  def test_http_accept_language_changed(self) -> None:
    """What 'httpAcceptLanguageChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::httpAcceptLanguageChanged()
    self.assertEmits(one.httpAcceptLanguageChanged, (), ())
    self.assertEmits(other.httpAcceptLanguageChanged, (), ())

  def test_spell_check_languages_changed(self) -> None:
    """What 'spellCheckLanguagesChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::spellCheckLanguagesChanged()
    self.assertEmits(one.spellCheckLanguagesChanged, (), ())
    self.assertEmits(other.spellCheckLanguagesChanged, (), ())

  def test_spell_check_enabled_changed(self) -> None:
    """What 'spellCheckEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::spellCheckEnabledChanged()
    self.assertEmits(one.spellCheckEnabledChanged, (), ())
    self.assertEmits(other.spellCheckEnabledChanged, (), ())

  def test_download_path_changed(self) -> None:
    """What 'downloadPathChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::downloadPathChanged()
    self.assertEmits(one.downloadPathChanged, (), ())
    self.assertEmits(other.downloadPathChanged, (), ())

  def test_push_service_enabled_changed(self) -> None:
    """What 'pushServiceEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::pushServiceEnabledChanged()
    self.assertEmits(one.pushServiceEnabledChanged, (), ())
    self.assertEmits(other.pushServiceEnabledChanged, (), ())

  def test_clear_http_cache_completed(self) -> None:
    """What 'clearHttpCacheCompleted' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::clearHttpCacheCompleted()
    self.assertEmits(one.clearHttpCacheCompleted, (), ())
    self.assertEmits(other.clearHttpCacheCompleted, (), ())

  def test_persistent_permissions_policy_changed(self) -> None:
    """What 'persistentPermissionsPolicyChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWebEngineProfile::persistentPermissionsPolicyChanged()
    self.assertEmits(one.persistentPermissionsPolicyChanged, (), ())
    self.assertEmits(other.persistentPermissionsPolicyChanged, (), ())
