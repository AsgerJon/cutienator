"""
TestQDesignerIntegrationInterface asks each function of
QDesignerIntegrationInterface what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringList, QVersionNumber
from cutienator.QtDesigner import QDesignerFormEditorInterface
from cutienator.QtDesigner import QDesignerIntegration
from cutienator.QtDesigner import QDesignerIntegrationInterface
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQDesignerIntegrationInterface(CharonTest):
  """The functions of QDesignerIntegrationInterface."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDesignerIntegration(QDesignerFormEditorInterface())
    self.other = QDesignerIntegration(QDesignerFormEditorInterface())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDesignerIntegrationInterface::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QDesignerIntegrationInterface.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QDesignerIntegrationInterface.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QDesignerIntegrationInterface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDesignerIntegrationInterface.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDesignerIntegrationInterface::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_core(self) -> None:
    """What 'core' answers."""
    one, other = self.one, self.other
    #  QDesignerFormEditorInterface *QDesignerIntegrationInterface::core()
    #      const
    self.assertIs(type(one.core()), QDesignerFormEditorInterface)
    self.assertIs(type(other.core()), QDesignerFormEditorInterface)

  def test_container_window(self) -> None:
    """What 'containerWindow' answers."""
    one, other = self.one, self.other
    #  QWidget *QDesignerIntegrationInterface::containerWindow(QWidget
    #      *widget) const
    widget = QWidget()
    self.assertIs(type(one.containerWindow(widget)), QWidget)
    widget2 = QWidget()
    self.assertIs(type(other.containerWindow(widget2)), QWidget)

  def test_header_suffix(self) -> None:
    """What 'headerSuffix' answers."""
    one, other = self.one, self.other
    #  QString QDesignerIntegrationInterface::headerSuffix() const
    self.assertAnswer(one.headerSuffix(), '.h')
    self.assertAnswer(other.headerSuffix(), '.h')

  def test_is_header_lowercase(self) -> None:
    """What 'isHeaderLowercase' answers."""
    one, other = self.one, self.other
    #  bool QDesignerIntegrationInterface::isHeaderLowercase() const
    self.assertAnswer(one.isHeaderLowercase(), True)
    self.assertAnswer(other.isHeaderLowercase(), True)

  def test_qt_version(self) -> None:
    """What 'qtVersion' answers."""
    one, other = self.one, self.other
    #  QVersionNumber QDesignerIntegrationInterface::qtVersion() const
    self.assertAnswer(one.qtVersion(), QVersionNumber([6, 12, 0]))
    self.assertAnswer(other.qtVersion(), QVersionNumber([6, 12, 0]))

  def test_features(self) -> None:
    """What 'features' answers."""
    one, other = self.one, self.other
    #  Feature QDesignerIntegrationInterface::features() const
    self.assertAnswer(
        one.features(), QDesignerIntegrationInterface.Feature.DefaultFeature)
    self.assertAnswer(
        other.features(),
        QDesignerIntegrationInterface.Feature.DefaultFeature)

  def test_has_feature(self) -> None:
    """What 'hasFeature' answers."""
    one, other = self.one, self.other
    #  bool QDesignerIntegrationInterface::hasFeature(Feature f) const
    self.assertAnswer(
        one.hasFeature(
            QDesignerIntegrationInterface.Feature.ResourceEditorFeature),
        True)
    self.assertAnswer(
        other.hasFeature(
            QDesignerIntegrationInterface.Feature.DefaultFeature),
        True)
    self.assertAnswer(
        one.hasFeature(
            QDesignerIntegrationInterface.Feature
            .DefaultWidgetActionFeature),
        True)
    self.assertAnswer(
        other.hasFeature(
            QDesignerIntegrationInterface.Feature.SlotNavigationFeature),
        False)

  def test_resource_file_watcher_behaviour(self) -> None:
    """What 'resourceFileWatcherBehaviour' answers."""
    one, other = self.one, self.other
    #  ResourceFileWatcherBehaviour
    #      QDesignerIntegrationInterface::resourceFileWatcherBehaviour()
    #      const
    self.assertAnswer(
        one.resourceFileWatcherBehaviour(),
        QDesignerIntegrationInterface.ResourceFileWatcherBehaviour
        .PromptToReloadResourceFile)
    self.assertAnswer(
        other.resourceFileWatcherBehaviour(),
        QDesignerIntegrationInterface.ResourceFileWatcherBehaviour
        .PromptToReloadResourceFile)

  def test_set_header_suffix(self) -> None:
    """What 'setHeaderSuffix' answers."""
    one, other = self.one, self.other
    #  void QDesignerIntegrationInterface::setHeaderSuffix(const QString
    #      &headerSuffix)
    one.setHeaderSuffix('Hello World')
    self.assertAnswer(one.headerSuffix(), 'Hello World')
    other.setHeaderSuffix('abcdefgh')
    self.assertAnswer(other.headerSuffix(), 'abcdefgh')

  def test_set_header_lowercase(self) -> None:
    """What 'setHeaderLowercase' answers."""
    one, other = self.one, self.other
    #  void QDesignerIntegrationInterface::setHeaderLowercase(bool
    #      headerLowerCase)
    one.setHeaderLowercase(True)
    other.setHeaderLowercase(False)
    self.assertAnswer(other.isHeaderLowercase(), False)

  def test_set_qt_version(self) -> None:
    """What 'setQtVersion' answers."""
    one, other = self.one, self.other
    #  void QDesignerIntegrationInterface::setQtVersion(const QVersionNumber
    #      &qtVersion)
    one.setQtVersion(QVersionNumber(6, 12, 1))
    self.assertAnswer(one.qtVersion(), QVersionNumber([6, 12, 1]))
    other.setQtVersion(QVersionNumber(6, 2))
    self.assertAnswer(other.qtVersion(), QVersionNumber([6, 2]))

  def test_set_resource_file_watcher_behaviour(self) -> None:
    """What 'setResourceFileWatcherBehaviour' answers."""
    other = self.other
    #  void QDesignerIntegrationInterface::setResourceFileWatcherBehaviour(
    #      ResourceFileWatcherBehaviour behaviour)
    other.setResourceFileWatcherBehaviour(
        QDesignerIntegrationInterface.ResourceFileWatcherBehaviour
        .PromptToReloadResourceFile)

  def test_set_features(self) -> None:
    """What 'setFeatures' answers."""
    one, other = self.one, self.other
    #  void QDesignerIntegrationInterface::setFeatures(Feature f)
    one.setFeatures(
        QDesignerIntegrationInterface.Feature.ResourceEditorFeature)
    self.assertAnswer(
        one.features(),
        QDesignerIntegrationInterface.Feature.ResourceEditorFeature)
    other.setFeatures(QDesignerIntegrationInterface.Feature.DefaultFeature)

  def test_create_resource_browser(self) -> None:
    """What 'createResourceBrowser' answers."""
    one, other = self.one, self.other
    #  QDesignerResourceBrowserInterface
    #      *QDesignerIntegrationInterface::createResourceBrowser(QWidget
    #      *parent)
    parent = QWidget()
    self.assertIsNone(one.createResourceBrowser(parent))
    parent2 = QWidget()
    self.assertIsNone(other.createResourceBrowser(parent2))

  def test_emit_navigate_to_slot(self) -> None:
    """What 'emitNavigateToSlot' answers."""
    one, other = self.one, self.other
    #  void QDesignerIntegrationInterface::emitNavigateToSlot(const QString
    #      &objectName, const QString &signalSignature, const QStringList
    #      &parameterNames)
    one.emitNavigateToSlot(
        'Hello World',
        'abcdefgh',
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.emitNavigateToSlot(
        'abcdefgh',
        'x=1; y=2',
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    #  void QDesignerIntegrationInterface::emitNavigateToSlot(const QString
    #      &slotSignature)
    one.emitNavigateToSlot('Hello World')
    other.emitNavigateToSlot('abcdefgh')

  def test_emit_help_requested(self) -> None:
    """What 'emitHelpRequested' answers."""
    one, other = self.one, self.other
    #  void QDesignerIntegrationInterface::emitHelpRequested(const QString
    #      &manual, const QString &document)
    one.emitHelpRequested('Hello World', 'abcdefgh')
    other.emitHelpRequested('abcdefgh', 'x=1; y=2')

  def test_help_requested(self) -> None:
    """What 'helpRequested' answers."""
    one, other = self.one, self.other
    #  void QDesignerIntegrationInterface::helpRequested(const QString
    #      &manual, const QString &document)
    self.assertEmits(
        one.helpRequested,
        ('Hello World', 'abcdefgh'),
        ('Hello World', 'abcdefgh'))
    self.assertEmits(
        other.helpRequested,
        ('abcdefgh', 'x=1; y=2'),
        ('abcdefgh', 'x=1; y=2'))

  def test_navigate_to_slot(self) -> None:
    """What 'navigateToSlot' answers."""
    one, other = self.one, self.other
    #  void QDesignerIntegrationInterface::navigateToSlot(const QString
    #      &objectName, const QString &signalSignature, const QStringList
    #      &parameterNames)
    self.assertEmits(
        one.navigateToSlot[str, str, QStringList],
        (
            'Hello World',
            'abcdefgh',
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])),
        (
            'Hello World',
            'abcdefgh',
            QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op'])))
    self.assertEmits(
        other.navigateToSlot[str, str, QStringList],
        (
            'abcdefgh',
            'x=1; y=2',
            QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e'])),
        (
            'abcdefgh',
            'x=1; y=2',
            QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e'])))
    #  void QDesignerIntegrationInterface::navigateToSlot(const QString
    #      &slotSignature)
    self.assertEmits(
        one.navigateToSlot[str], ('Hello World',), ('Hello World',))
    self.assertEmits(other.navigateToSlot[str], ('abcdefgh',), ('abcdefgh',))

  def test_update_custom_widget_plugins(self) -> None:
    """What 'updateCustomWidgetPlugins' answers."""
    one, other = self.one, self.other
    #  void QDesignerIntegrationInterface::updateCustomWidgetPlugins()
    one.updateCustomWidgetPlugins()
    other.updateCustomWidgetPlugins()

class TestQDesignerIntegrationInterfaceOfQt(
    TestQDesignerIntegrationInterface):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
