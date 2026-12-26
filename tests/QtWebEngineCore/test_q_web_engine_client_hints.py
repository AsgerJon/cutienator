"""
TestQWebEngineClientHints asks each function of QWebEngineClientHints what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QStringList, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtWebEngineCore import QWebEngineClientHints
from cutienator.QtWebEngineCore import QWebEngineProfile

from tests.charon_test import CharonTest


class TestQWebEngineClientHints(CharonTest):
  """The functions of QWebEngineClientHints."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QWebEngineProfile()
    otherHolder = self.otherHolder = QWebEngineProfile()
    self.one = oneHolder.clientHints()
    self.other = otherHolder.clientHints()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWebEngineClientHints::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWebEngineClientHints.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QWebEngineClientHints.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWebEngineClientHints.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWebEngineClientHints.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QWebEngineClientHints::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_arch(self) -> None:
    """What 'arch' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineClientHints::arch() const
    self.assertAnswer(one.arch(), 'x86')
    self.assertAnswer(other.arch(), 'x86')

  def test_platform(self) -> None:
    """What 'platform' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineClientHints::platform() const
    self.assertAnswer(one.platform(), 'Linux')
    self.assertAnswer(other.platform(), 'Linux')

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineClientHints::model() const
    self.assertAnswer(one.model(), '')
    self.assertAnswer(other.model(), '')

  def test_is_mobile(self) -> None:
    """What 'isMobile' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineClientHints::isMobile() const
    self.assertAnswer(one.isMobile(), False)
    self.assertAnswer(other.isMobile(), False)

  def test_full_version(self) -> None:
    """What 'fullVersion' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineClientHints::fullVersion() const
    self.assertAnswer(one.fullVersion(), '140.0.7339.225')
    self.assertAnswer(other.fullVersion(), '140.0.7339.225')

  def test_platform_version(self) -> None:
    """What 'platformVersion' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineClientHints::platformVersion() const
    self.assertAnswer(one.platformVersion(), '7.3.5')
    self.assertAnswer(other.platformVersion(), '7.3.5')

  def test_bitness(self) -> None:
    """What 'bitness' answers."""
    one, other = self.one, self.other
    #  QString QWebEngineClientHints::bitness() const
    self.assertAnswer(one.bitness(), '64')
    self.assertAnswer(other.bitness(), '64')

  def test_full_version_list(self) -> None:
    """What 'fullVersionList' answers."""
    one, other = self.one, self.other
    #  QVariantMap QWebEngineClientHints::fullVersionList() const
    self.assertAnswer(
        one.fullVersionList(),
        QMap[str, QVariant](
            {
                'Chromium': QVariant('140.0.7339.225'),
                'Not=A?Brand': QVariant('24.0.0.0')}))
    self.assertAnswer(
        other.fullVersionList(),
        QMap[str, QVariant](
            {
                'Chromium': QVariant('140.0.7339.225'),
                'Not=A?Brand': QVariant('24.0.0.0')}))

  def test_is_wow64(self) -> None:
    """What 'isWow64' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineClientHints::isWow64() const
    self.assertAnswer(one.isWow64(), False)
    self.assertAnswer(other.isWow64(), False)

  def test_form_factors(self) -> None:
    """What 'formFactors' answers."""
    one, other = self.one, self.other
    #  QStringList QWebEngineClientHints::formFactors() const
    self.assertAnswer(one.formFactors(), QStringList(['Desktop']))
    self.assertAnswer(other.formFactors(), QStringList(['Desktop']))

  def test_set_arch(self) -> None:
    """What 'setArch' answers."""
    one, other = self.one, self.other
    #  void QWebEngineClientHints::setArch(const QString &a0)
    one.setArch('Hello World')
    self.assertAnswer(one.arch(), 'Hello World')
    other.setArch('abcdefgh')
    self.assertAnswer(other.arch(), 'abcdefgh')

  def test_set_platform(self) -> None:
    """What 'setPlatform' answers."""
    one, other = self.one, self.other
    #  void QWebEngineClientHints::setPlatform(const QString &a0)
    one.setPlatform('Hello World')
    self.assertAnswer(one.platform(), 'Hello World')
    other.setPlatform('abcdefgh')
    self.assertAnswer(other.platform(), 'abcdefgh')

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QWebEngineClientHints::setModel(const QString &a0)
    one.setModel('Hello World')
    self.assertAnswer(one.model(), 'Hello World')
    other.setModel('abcdefgh')
    self.assertAnswer(other.model(), 'abcdefgh')

  def test_set_is_mobile(self) -> None:
    """What 'setIsMobile' answers."""
    one, other = self.one, self.other
    #  void QWebEngineClientHints::setIsMobile(bool a0)
    one.setIsMobile(True)
    self.assertAnswer(one.isMobile(), True)
    other.setIsMobile(False)

  def test_set_full_version(self) -> None:
    """What 'setFullVersion' answers."""
    one, other = self.one, self.other
    #  void QWebEngineClientHints::setFullVersion(const QString &a0)
    one.setFullVersion('Hello World')
    self.assertAnswer(one.fullVersion(), 'Hello World')
    other.setFullVersion('abcdefgh')
    self.assertAnswer(other.fullVersion(), 'abcdefgh')

  def test_set_platform_version(self) -> None:
    """What 'setPlatformVersion' answers."""
    one, other = self.one, self.other
    #  void QWebEngineClientHints::setPlatformVersion(const QString &a0)
    one.setPlatformVersion('Hello World')
    self.assertAnswer(one.platformVersion(), 'Hello World')
    other.setPlatformVersion('abcdefgh')
    self.assertAnswer(other.platformVersion(), 'abcdefgh')

  def test_set_bitness(self) -> None:
    """What 'setBitness' answers."""
    one, other = self.one, self.other
    #  void QWebEngineClientHints::setBitness(const QString &a0)
    one.setBitness('Hello World')
    self.assertAnswer(one.bitness(), 'Hello World')
    other.setBitness('abcdefgh')
    self.assertAnswer(other.bitness(), 'abcdefgh')

  def test_set_full_version_list(self) -> None:
    """What 'setFullVersionList' answers."""
    one, other = self.one, self.other
    #  void QWebEngineClientHints::setFullVersionList(const QVariantMap &a0)
    one.setFullVersionList(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.assertAnswer(
        one.fullVersionList(),
        QMap[str, QVariant](
            {'Hello World': QVariant('5'), 'abcdefgh': QVariant('12')}))
    other.setFullVersionList(
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))
    self.assertAnswer(
        other.fullVersionList(),
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant('2.5')}))

  def test_set_is_wow64(self) -> None:
    """What 'setIsWow64' answers."""
    one, other = self.one, self.other
    #  void QWebEngineClientHints::setIsWow64(bool a0)
    one.setIsWow64(True)
    self.assertAnswer(one.isWow64(), True)
    other.setIsWow64(False)

  def test_set_form_factors(self) -> None:
    """What 'setFormFactors' answers."""
    one, other = self.one, self.other
    #  void QWebEngineClientHints::setFormFactors(const QStringList &a0)
    one.setFormFactors(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.formFactors(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setFormFactors(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.formFactors(),
        QStringList(['a', 'bb', 'ccc', 'd', 'e', 'gh', 'x', 'yz']))

  def test_set_all_client_hints_enabled(self) -> None:
    """What 'setAllClientHintsEnabled' answers."""
    one, other = self.one, self.other
    #  void QWebEngineClientHints::setAllClientHintsEnabled(bool enabled)
    one.setAllClientHintsEnabled(True)
    other.setAllClientHintsEnabled(False)

  def test_is_all_client_hints_enabled(self) -> None:
    """What 'isAllClientHintsEnabled' answers."""
    one, other = self.one, self.other
    #  bool QWebEngineClientHints::isAllClientHintsEnabled()
    self.assertAnswer(one.isAllClientHintsEnabled(), True)
    self.assertAnswer(other.isAllClientHintsEnabled(), True)

  def test_reset_all(self) -> None:
    """What 'resetAll' answers."""
    one, other = self.one, self.other
    #  void QWebEngineClientHints::resetAll()
    one.resetAll()
    other.resetAll()
