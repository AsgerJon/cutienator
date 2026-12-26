"""
TestQDesignerFormEditorInterface asks each function of
QDesignerFormEditorInterface what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtDesigner import QDesignerFormEditorInterface
from cutienator.QtDesigner import QDesignerIntegration
from cutienator.QtDesigner import QDesignerWidgetDataBaseInterface
from cutienator.QtDesigner import QExtensionManager
from cutienator.QtGui import QIcon
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQDesignerFormEditorInterface(CharonTest):
  """The functions of QDesignerFormEditorInterface."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDesignerFormEditorInterface()
    self.other = QDesignerFormEditorInterface()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDesignerFormEditorInterface::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QDesignerFormEditorInterface.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QDesignerFormEditorInterface.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QDesignerFormEditorInterface.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDesignerFormEditorInterface.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_create_icon(self) -> None:
    """What 'createIcon' answers."""
    #  QIcon QDesignerFormEditorInterface::createIcon(const QString &name)
    given = QDesignerFormEditorInterface.createIcon('Hello World')
    self.assertIs(type(given), QIcon)
    given = QDesignerFormEditorInterface.createIcon('abcdefgh')
    self.assertIs(type(given), QIcon)

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QDesignerFormEditorInterface::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_extension_manager(self) -> None:
    """What 'extensionManager' answers."""
    one, other = self.one, self.other
    #  QExtensionManager *QDesignerFormEditorInterface::extensionManager()
    #      const
    self.assertIsNone(one.extensionManager())
    self.assertIsNone(other.extensionManager())

  def test_top_level(self) -> None:
    """What 'topLevel' answers."""
    one, other = self.one, self.other
    #  QWidget *QDesignerFormEditorInterface::topLevel() const
    self.assertIsNone(one.topLevel())
    self.assertIsNone(other.topLevel())

  def test_widget_box(self) -> None:
    """What 'widgetBox' answers."""
    one, other = self.one, self.other
    #  QDesignerWidgetBoxInterface *QDesignerFormEditorInterface::widgetBox()
    #      const
    self.assertIsNone(one.widgetBox())
    self.assertIsNone(other.widgetBox())

  def test_property_editor(self) -> None:
    """What 'propertyEditor' answers."""
    one, other = self.one, self.other
    #  QDesignerPropertyEditorInterface
    #      *QDesignerFormEditorInterface::propertyEditor() const
    self.assertIsNone(one.propertyEditor())
    self.assertIsNone(other.propertyEditor())

  def test_object_inspector(self) -> None:
    """What 'objectInspector' answers."""
    one, other = self.one, self.other
    #  QDesignerObjectInspectorInterface
    #      *QDesignerFormEditorInterface::objectInspector() const
    self.assertIsNone(one.objectInspector())
    self.assertIsNone(other.objectInspector())

  def test_form_window_manager(self) -> None:
    """What 'formWindowManager' answers."""
    one, other = self.one, self.other
    #  QDesignerFormWindowManagerInterface
    #      *QDesignerFormEditorInterface::formWindowManager() const
    self.assertIsNone(one.formWindowManager())
    self.assertIsNone(other.formWindowManager())

  def test_widget_data_base(self) -> None:
    """What 'widgetDataBase' answers."""
    one, other = self.one, self.other
    #  QDesignerWidgetDataBaseInterface
    #      *QDesignerFormEditorInterface::widgetDataBase() const
    self.assertIsNone(one.widgetDataBase())
    self.assertIsNone(other.widgetDataBase())

  def test_meta_data_base(self) -> None:
    """What 'metaDataBase' answers."""
    one, other = self.one, self.other
    #  QDesignerMetaDataBaseInterface
    #      *QDesignerFormEditorInterface::metaDataBase() const
    self.assertIsNone(one.metaDataBase())
    self.assertIsNone(other.metaDataBase())

  def test_promotion(self) -> None:
    """What 'promotion' answers."""
    one, other = self.one, self.other
    #  QDesignerPromotionInterface *QDesignerFormEditorInterface::promotion()
    #      const
    self.assertIsNone(one.promotion())
    self.assertIsNone(other.promotion())

  def test_widget_factory(self) -> None:
    """What 'widgetFactory' answers."""
    one, other = self.one, self.other
    #  QDesignerWidgetFactoryInterface
    #      *QDesignerFormEditorInterface::widgetFactory() const
    self.assertIsNone(one.widgetFactory())
    self.assertIsNone(other.widgetFactory())

  def test_action_editor(self) -> None:
    """What 'actionEditor' answers."""
    one, other = self.one, self.other
    #  QDesignerActionEditorInterface
    #      *QDesignerFormEditorInterface::actionEditor() const
    self.assertIsNone(one.actionEditor())
    self.assertIsNone(other.actionEditor())

  def test_integration(self) -> None:
    """What 'integration' answers."""
    one, other = self.one, self.other
    #  QDesignerIntegrationInterface
    #      *QDesignerFormEditorInterface::integration() const
    self.assertIsNone(one.integration())
    self.assertIsNone(other.integration())

  def test_settings_manager(self) -> None:
    """What 'settingsManager' answers."""
    one, other = self.one, self.other
    #  QDesignerSettingsInterface
    #      *QDesignerFormEditorInterface::settingsManager() const
    self.assertIsNone(one.settingsManager())
    self.assertIsNone(other.settingsManager())

  def test_resource_location(self) -> None:
    """What 'resourceLocation' answers."""
    one, other = self.one, self.other
    #  QString QDesignerFormEditorInterface::resourceLocation() const
    self.assertAnswer(
        one.resourceLocation(), ':/qt-project.org/formeditor/images/win')
    self.assertAnswer(
        other.resourceLocation(), ':/qt-project.org/formeditor/images/win')

  def test_gradient_manager(self) -> None:
    """What 'gradientManager' answers."""
    one, other = self.one, self.other
    #  QtGradientManager *QDesignerFormEditorInterface::gradientManager()
    #      const
    self.assertIsNone(one.gradientManager())
    self.assertIsNone(other.gradientManager())

  def test_options_pages(self) -> None:
    """What 'optionsPages' answers."""
    one, other = self.one, self.other
    #  QList<QDesignerOptionsPageInterface *>
    #      QDesignerFormEditorInterface::optionsPages() const
    self.assertEqual(len(one.optionsPages()), 0)
    self.assertEqual(len(other.optionsPages()), 0)

  def test_set_top_level(self) -> None:
    """What 'setTopLevel' answers."""
    one, other = self.one, self.other
    #  void QDesignerFormEditorInterface::setTopLevel(QWidget *topLevel)
    topLevel = QWidget()
    one.setTopLevel(topLevel)
    topLevel2 = QWidget()
    other.setTopLevel(topLevel2)

  def test_set_integration(self) -> None:
    """What 'setIntegration' answers."""
    one, other = self.one, self.other
    #  void QDesignerFormEditorInterface::setIntegration(
    #      QDesignerIntegrationInterface *integration)
    integration = QDesignerIntegration(QDesignerFormEditorInterface())
    one.setIntegration(integration)
    integration2 = QDesignerIntegration(QDesignerFormEditorInterface())
    other.setIntegration(integration2)

  def test_set_widget_data_base(self) -> None:
    """What 'setWidgetDataBase' answers."""
    one, other = self.one, self.other
    #  void QDesignerFormEditorInterface::setWidgetDataBase(
    #      QDesignerWidgetDataBaseInterface *widgetDataBase)
    widgetDataBase = QDesignerWidgetDataBaseInterface()
    one.setWidgetDataBase(widgetDataBase)
    widgetDataBase2 = QDesignerWidgetDataBaseInterface()
    other.setWidgetDataBase(widgetDataBase2)

  def test_set_extension_manager(self) -> None:
    """What 'setExtensionManager' answers."""
    one, other = self.one, self.other
    #  void QDesignerFormEditorInterface::setExtensionManager(
    #      QExtensionManager *extensionManager)
    extensionManager = QExtensionManager()
    one.setExtensionManager(extensionManager)
    extensionManager2 = QExtensionManager()
    other.setExtensionManager(extensionManager2)

  def test_made(self) -> None:
    """What a new QDesignerFormEditorInterface answers."""
    #  QDesignerFormEditorInterface::QDesignerFormEditorInterface(QObject
    #      *parent)
    parent = QObject()
    made = QDesignerFormEditorInterface(parent)
    parent2 = QObject()
    made = QDesignerFormEditorInterface(parent2)
    made = QDesignerFormEditorInterface()

class TestQDesignerFormEditorInterfaceOfQt(TestQDesignerFormEditorInterface):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
