"""
TestQQmlEngine asks each function of QQmlEngine what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QEvent, QMetaProperty
from cutienator.QtCore import QObject, QStringList, QUrl
from cutienator.QtNetwork import QNetworkAccessManager
from cutienator.QtQml import QQmlAbstractUrlInterceptor, QQmlContext
from cutienator.QtQml import QQmlEngine

from tests.charon_test import CharonTest


class TestQQmlEngine(CharonTest):
  """The functions of QQmlEngine."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlEngine()
    self.other = QQmlEngine()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQmlEngine::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQmlEngine.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QQmlEngine.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQmlEngine.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQmlEngine.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_context_for_object(self) -> None:
    """What 'contextForObject' answers."""
    #  QQmlContext *QQmlEngine::contextForObject(const QObject *a0)
    a0 = QObject()
    self.assertIsNone(QQmlEngine.contextForObject(a0))
    a02 = QObject()
    self.assertIsNone(QQmlEngine.contextForObject(a02))

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QQmlEngine::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_root_context(self) -> None:
    """What 'rootContext' answers."""
    one, other = self.one, self.other
    #  QQmlContext *QQmlEngine::rootContext() const
    self.assertIs(type(one.rootContext()), QQmlContext)
    self.assertIs(type(other.rootContext()), QQmlContext)

  def test_plugin_path_list(self) -> None:
    """What 'pluginPathList' answers."""
    one, other = self.one, self.other
    #  QStringList QQmlEngine::pluginPathList() const
    self.assertAnswer(
        one.pluginPathList(),
        QStringList(['/home/builder/Qt/6.12.0/gcc_64/plugins', '.']))
    self.assertAnswer(
        other.pluginPathList(),
        QStringList(['/home/builder/Qt/6.12.0/gcc_64/plugins', '.']))

  def test_network_access_manager_factory(self) -> None:
    """What 'networkAccessManagerFactory' answers."""
    one, other = self.one, self.other
    #  QQmlNetworkAccessManagerFactory
    #      *QQmlEngine::networkAccessManagerFactory() const
    self.assertIsNone(one.networkAccessManagerFactory())
    self.assertIsNone(other.networkAccessManagerFactory())

  def test_network_access_manager(self) -> None:
    """What 'networkAccessManager' answers."""
    one, other = self.one, self.other
    #  QNetworkAccessManager *QQmlEngine::networkAccessManager() const
    self.assertIs(type(one.networkAccessManager()), QNetworkAccessManager)
    self.assertIs(type(other.networkAccessManager()), QNetworkAccessManager)

  def test_url_interceptors(self) -> None:
    """What 'urlInterceptors' answers."""
    one, other = self.one, self.other
    #  QList<QQmlAbstractUrlInterceptor *> QQmlEngine::urlInterceptors()
    #      const
    self.assertEqual(len(one.urlInterceptors()), 0)
    self.assertEqual(len(other.urlInterceptors()), 0)

  def test_intercept_url(self) -> None:
    """What 'interceptUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QQmlEngine::interceptUrl(const QUrl &url,
    #      QQmlAbstractUrlInterceptor::DataType type) const
    self.assertAnswer(
        one.interceptUrl(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
            QQmlAbstractUrlInterceptor.DataType.JavaScriptFile),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        other.interceptUrl(
            QUrl('file:///home/me/notes.txt'),
            QQmlAbstractUrlInterceptor.DataType.UrlString),
        QUrl('file:///home/me/notes.txt'))

  def test_image_provider(self) -> None:
    """What 'imageProvider' answers."""
    one, other = self.one, self.other
    #  QQmlImageProviderBase *QQmlEngine::imageProvider(const QString &id)
    #      const
    self.assertIsNone(one.imageProvider('Hello World'))
    self.assertIsNone(other.imageProvider('abcdefgh'))

  def test_incubation_controller(self) -> None:
    """What 'incubationController' answers."""
    one, other = self.one, self.other
    #  QQmlIncubationController *QQmlEngine::incubationController() const
    self.assertIsNone(one.incubationController())
    self.assertIsNone(other.incubationController())

  def test_output_warnings_to_standard_error(self) -> None:
    """What 'outputWarningsToStandardError' answers."""
    one, other = self.one, self.other
    #  bool QQmlEngine::outputWarningsToStandardError() const
    self.assertAnswer(one.outputWarningsToStandardError(), True)
    self.assertAnswer(other.outputWarningsToStandardError(), True)

  def test_set_import_path_list(self) -> None:
    """What 'setImportPathList' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::setImportPathList(const QStringList &paths)
    one.setImportPathList(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setImportPathList(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_plugin_path_list(self) -> None:
    """What 'setPluginPathList' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::setPluginPathList(const QStringList &paths)
    one.setPluginPathList(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.pluginPathList(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setPluginPathList(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.pluginPathList(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_offline_storage_path(self) -> None:
    """What 'setOfflineStoragePath' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::setOfflineStoragePath(const QString &dir)
    one.setOfflineStoragePath('Hello World')
    self.assertAnswer(one.offlineStoragePath(), 'Hello World')
    other.setOfflineStoragePath('abcdefgh')
    self.assertAnswer(other.offlineStoragePath(), 'abcdefgh')

  def test_set_base_url(self) -> None:
    """What 'setBaseUrl' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::setBaseUrl(const QUrl &a0)
    one.setBaseUrl(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.baseUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setBaseUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.baseUrl(), QUrl('file:///home/me/notes.txt'))

  def test_set_output_warnings_to_standard_error(self) -> None:
    """What 'setOutputWarningsToStandardError' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::setOutputWarningsToStandardError(bool a0)
    one.setOutputWarningsToStandardError(True)
    other.setOutputWarningsToStandardError(False)
    self.assertAnswer(other.outputWarningsToStandardError(), False)

  def test_set_external_singleton_instance(self) -> None:
    """What 'setExternalSingletonInstance' answers."""
    one, other = self.one, self.other
    #  bool QQmlEngine::setExternalSingletonInstance(QAnyStringView
    #      moduleName, QAnyStringView typeName, QObject *instance)
    instance = QObject()
    self.assertAnswer(
        one.setExternalSingletonInstance(
            'Hello World', 'abcdefgh', instance),
        False)
    instance2 = QObject()
    self.assertAnswer(
        other.setExternalSingletonInstance(
            'abcdefgh', 'x=1; y=2', instance2),
        False)
    instance3 = QObject()
    self.assertAnswer(
        one.setExternalSingletonInstance(
            'x=1; y=2', 'Hello World', instance3),
        False)
    instance4 = QObject()
    self.assertAnswer(
        other.setExternalSingletonInstance(
            'Hello World', 'abcdefgh', instance4),
        False)

  def test_made(self) -> None:
    """What a new QQmlEngine answers."""
    #  QQmlEngine::QQmlEngine(QObject *p)
    p = QObject()
    made = QQmlEngine(p)
    p2 = QObject()
    made = QQmlEngine(p2)
    made = QQmlEngine()

  def test_clear_component_cache(self) -> None:
    """What 'clearComponentCache' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::clearComponentCache()
    one.clearComponentCache()
    other.clearComponentCache()

  def test_trim_component_cache(self) -> None:
    """What 'trimComponentCache' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::trimComponentCache()
    one.trimComponentCache()
    other.trimComponentCache()

  def test_clear_singletons(self) -> None:
    """What 'clearSingletons' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::clearSingletons()
    one.clearSingletons()
    other.clearSingletons()

  def test_add_import_path(self) -> None:
    """What 'addImportPath' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::addImportPath(const QString &dir)
    one.addImportPath('Hello World')
    other.addImportPath('abcdefgh')

  def test_add_plugin_path(self) -> None:
    """What 'addPluginPath' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::addPluginPath(const QString &dir)
    one.addPluginPath('Hello World')
    self.assertAnswer(
        one.pluginPathList(),
        QStringList(['', '/home/builder/Qt/6.12.0/gcc_64/plugins', '.']))
    other.addPluginPath('abcdefgh')
    self.assertAnswer(
        other.pluginPathList(),
        QStringList(['', '/home/builder/Qt/6.12.0/gcc_64/plugins', '.']))

  def test_add_named_bundle(self) -> None:
    """What 'addNamedBundle' answers."""
    one, other = self.one, self.other
    #  bool QQmlEngine::addNamedBundle(const QString &a0, const QString &a1)
    self.assertAnswer(one.addNamedBundle('Hello World', 'abcdefgh'), False)
    self.assertAnswer(other.addNamedBundle('abcdefgh', 'x=1; y=2'), False)
    self.assertAnswer(one.addNamedBundle('x=1; y=2', 'Hello World'), False)
    self.assertAnswer(other.addNamedBundle('Hello World', 'abcdefgh'), False)

  def test_mark_current_function_as_translation_binding(self) -> None:
    """What 'markCurrentFunctionAsTranslationBinding' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::markCurrentFunctionAsTranslationBinding()
    one.markCurrentFunctionAsTranslationBinding()
    other.markCurrentFunctionAsTranslationBinding()

  def test_capture_property(self) -> None:
    """What 'captureProperty' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::captureProperty(QObject *object, const QMetaProperty
    #      &property) const
    object = QObject()
    one.captureProperty(object, QMetaProperty())
    object2 = QObject()
    other.captureProperty(object2, QMetaProperty())

  def test_retranslate(self) -> None:
    """What 'retranslate' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::retranslate()
    one.retranslate()
    other.retranslate()

  def test_offline_storage_path_changed(self) -> None:
    """What 'offlineStoragePathChanged' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::offlineStoragePathChanged()
    self.assertEmits(one.offlineStoragePathChanged, (), ())
    self.assertEmits(other.offlineStoragePathChanged, (), ())

  def test_event(self) -> None:
    """What 'event' answers."""
    one, other = self.one, self.other
    #  bool QQmlEngine::event(QEvent *a0)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)
    a0 = QEvent(QEvent.Type.EnabledChange)
    self.assertAnswer(one.event(a0), False)
    a0 = QEvent(QEvent.Type.Leave)
    self.assertAnswer(other.event(a0), False)

  def test_quit(self) -> None:
    """What 'quit' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::quit()
    self.assertEmits(one.quit, (), ())
    self.assertEmits(other.quit, (), ())

  def test_exit(self) -> None:
    """What 'exit' answers."""
    one, other = self.one, self.other
    #  void QQmlEngine::exit(int retCode)
    self.assertEmits(one.exit, (2,), (2,))
    self.assertEmits(other.exit, (3,), (3,))

class TestQQmlEngineOfQt(TestQQmlEngine):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
