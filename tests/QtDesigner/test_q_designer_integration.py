"""
TestQDesignerIntegration asks each function of QDesignerIntegration what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtDesigner import QDesignerFormEditorInterface
from cutienator.QtDesigner import QDesignerIntegration
from cutienator.QtDesigner import QDesignerIntegrationInterface
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQDesignerIntegration(CharonTest):
  """The functions of QDesignerIntegration."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDesignerIntegration(QDesignerFormEditorInterface())
    self.other = QDesignerIntegration(QDesignerFormEditorInterface())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDesignerIntegration::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QDesignerIntegration.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QDesignerIntegration.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QDesignerIntegration.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDesignerIntegration.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDesignerIntegration::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_header_suffix(self) -> None:
    """What 'headerSuffix' answers."""
    one, other = self.one, self.other
    #  QString QDesignerIntegration::headerSuffix() const
    self.assertAnswer(one.headerSuffix(), '.h')
    self.assertAnswer(other.headerSuffix(), '.h')

  def test_is_header_lowercase(self) -> None:
    """What 'isHeaderLowercase' answers."""
    one, other = self.one, self.other
    #  bool QDesignerIntegration::isHeaderLowercase() const
    self.assertAnswer(one.isHeaderLowercase(), True)
    self.assertAnswer(other.isHeaderLowercase(), True)

  def test_features(self) -> None:
    """What 'features' answers."""
    one, other = self.one, self.other
    #  Feature QDesignerIntegration::features() const
    self.assertAnswer(
        one.features(), QDesignerIntegrationInterface.Feature.DefaultFeature)
    self.assertAnswer(
        other.features(),
        QDesignerIntegrationInterface.Feature.DefaultFeature)

  def test_resource_file_watcher_behaviour(self) -> None:
    """What 'resourceFileWatcherBehaviour' answers."""
    one, other = self.one, self.other
    #  ResourceFileWatcherBehaviour
    #      QDesignerIntegration::resourceFileWatcherBehaviour() const
    self.assertAnswer(
        one.resourceFileWatcherBehaviour(),
        QDesignerIntegrationInterface.ResourceFileWatcherBehaviour
        .PromptToReloadResourceFile)
    self.assertAnswer(
        other.resourceFileWatcherBehaviour(),
        QDesignerIntegrationInterface.ResourceFileWatcherBehaviour
        .PromptToReloadResourceFile)

  def test_container_window(self) -> None:
    """What 'containerWindow' answers."""
    one, other = self.one, self.other
    #  QWidget *QDesignerIntegration::containerWindow(QWidget *widget) const
    widget = QWidget()
    self.assertIs(type(one.containerWindow(widget)), QWidget)
    widget2 = QWidget()
    self.assertIs(type(other.containerWindow(widget2)), QWidget)

  def test_set_header_suffix(self) -> None:
    """What 'setHeaderSuffix' answers."""
    one, other = self.one, self.other
    #  void QDesignerIntegration::setHeaderSuffix(const QString
    #      &headerSuffix)
    one.setHeaderSuffix('Hello World')
    self.assertAnswer(one.headerSuffix(), 'Hello World')
    other.setHeaderSuffix('abcdefgh')
    self.assertAnswer(other.headerSuffix(), 'abcdefgh')

  def test_set_header_lowercase(self) -> None:
    """What 'setHeaderLowercase' answers."""
    one, other = self.one, self.other
    #  void QDesignerIntegration::setHeaderLowercase(bool headerLowerCase)
    one.setHeaderLowercase(True)
    other.setHeaderLowercase(False)
    self.assertAnswer(other.isHeaderLowercase(), False)

  def test_set_features(self) -> None:
    """What 'setFeatures' answers."""
    one, other = self.one, self.other
    #  void QDesignerIntegration::setFeatures(Feature f)
    one.setFeatures(
        QDesignerIntegrationInterface.Feature.ResourceEditorFeature)
    self.assertAnswer(
        one.features(),
        QDesignerIntegrationInterface.Feature.ResourceEditorFeature)
    other.setFeatures(QDesignerIntegrationInterface.Feature.DefaultFeature)

  def test_set_resource_file_watcher_behaviour(self) -> None:
    """What 'setResourceFileWatcherBehaviour' answers."""
    other = self.other
    #  void QDesignerIntegration::setResourceFileWatcherBehaviour(
    #      ResourceFileWatcherBehaviour behaviour)
    other.setResourceFileWatcherBehaviour(
        QDesignerIntegrationInterface.ResourceFileWatcherBehaviour
        .PromptToReloadResourceFile)

  def test_made(self) -> None:
    """What a new QDesignerIntegration answers."""
    #  QDesignerIntegration::QDesignerIntegration(
    #      QDesignerFormEditorInterface *core, QObject *parent)
    core3 = QDesignerFormEditorInterface()
    parent = QObject()
    made = QDesignerIntegration(core3, parent)
    core4 = QDesignerFormEditorInterface()
    parent2 = QObject()
    made = QDesignerIntegration(core4, parent2)
    core5 = QDesignerFormEditorInterface()
    made = QDesignerIntegration(core5)

  def test_create_resource_browser(self) -> None:
    """What 'createResourceBrowser' answers."""
    one, other = self.one, self.other
    #  QDesignerResourceBrowserInterface
    #      *QDesignerIntegration::createResourceBrowser(QWidget *parent)
    parent = QWidget()
    self.assertIsNone(one.createResourceBrowser(parent))
    parent2 = QWidget()
    self.assertIsNone(other.createResourceBrowser(parent2))
    self.assertIsNone(one.createResourceBrowser())

  def test_update_custom_widget_plugins(self) -> None:
    """What 'updateCustomWidgetPlugins' answers."""
    one, other = self.one, self.other
    #  void QDesignerIntegration::updateCustomWidgetPlugins()
    one.updateCustomWidgetPlugins()
    other.updateCustomWidgetPlugins()

class TestQDesignerIntegrationOfQt(TestQDesignerIntegration):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
