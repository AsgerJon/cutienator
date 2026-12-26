"""
TestQAbstractFormBuilder asks each function of QAbstractFormBuilder what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QDir, QMetaEnum, QMetaType, QObject
from cutienator.QtCore import QVariant, Qt
from cutienator.QtDesigner import QAbstractFormBuilder
from cutienator.QtGui import QAction, QActionGroup, QBrush, QColor, QPalette
from cutienator.QtWidgets import QApplication, QButtonGroup, QWidget

from tests.charon_test import CharonTest


class TestQAbstractFormBuilder(CharonTest):
  """The functions of QAbstractFormBuilder."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAbstractFormBuilder()
    self.other = QAbstractFormBuilder()

  def test_tool_bar_area_meta_enum(self) -> None:
    """What 'toolBarAreaMetaEnum' answers."""
    #  QMetaEnum QAbstractFormBuilder::toolBarAreaMetaEnum()
    given = QAbstractFormBuilder.toolBarAreaMetaEnum()
    self.assertIs(type(given), QMetaEnum)
    self.assertAnswer(given.name(), 'ToolBarArea')
    self.assertAnswer(given.enumName(), 'ToolBarArea')
    self.assertAnswer(
        given.metaType(), QMetaType.fromName(b'Qt::ToolBarArea'))
    self.assertAnswer(given.keyCount(), 7)
    self.assertAnswer(given.scope(), 'Qt')
    self.assertAnswer(given.isValid(), True)

  def test_working_directory(self) -> None:
    """What 'workingDirectory' answers."""
    one, other = self.one, self.other
    #  QDir QAbstractFormBuilder::workingDirectory() const
    given = one.workingDirectory()
    self.assertIs(type(given), QDir)
    given = other.workingDirectory()
    self.assertIs(type(given), QDir)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QAbstractFormBuilder::errorString() const
    self.assertAnswer(one.errorString(), '')
    self.assertAnswer(other.errorString(), '')

  def test_check_property(self) -> None:
    """What 'checkProperty' answers."""
    one, other = self.one, self.other
    #  bool QAbstractFormBuilder::checkProperty(QObject *obj, const QString
    #      &prop) const
    obj = QObject()
    self.assertAnswer(one.checkProperty(obj, 'Hello World'), True)
    obj2 = QObject()
    self.assertAnswer(other.checkProperty(obj2, 'abcdefgh'), True)
    obj3 = QObject()
    self.assertAnswer(one.checkProperty(obj3, 'x=1; y=2'), True)
    obj4 = QObject()
    self.assertAnswer(other.checkProperty(obj4, 'Hello World'), True)

  def test_set_working_directory(self) -> None:
    """What 'setWorkingDirectory' answers."""
    one, other = self.one, self.other
    #  void QAbstractFormBuilder::setWorkingDirectory(const QDir &directory)
    one.setWorkingDirectory(QDir('a/b'))
    other.setWorkingDirectory(QDir('c'))

  def test_made(self) -> None:
    """What a new QAbstractFormBuilder answers."""
    #  QAbstractFormBuilder::QAbstractFormBuilder()
    made = QAbstractFormBuilder()

  def test_load(self) -> None:
    """What 'load' answers."""
    one, other = self.one, self.other
    #  QWidget *QAbstractFormBuilder::load(QIODevice *dev, QWidget
    #      *parentWidget)
    dev = QBuffer()
    parentWidget = QWidget()
    self.assertIsNone(one.load(dev, parentWidget))
    self.assertAnswer(
        one.errorString(),
        'An error has occurred while reading the UI file at line 1, column '
        '0: Premature end of document.')
    dev2 = QBuffer()
    parentWidget2 = QWidget()
    self.assertIsNone(other.load(dev2, parentWidget2))
    self.assertAnswer(
        other.errorString(),
        'An error has occurred while reading the UI file at line 1, column '
        '0: Premature end of document.')
    dev3 = QBuffer()
    self.assertIsNone(one.load(dev3))

  def test_save(self) -> None:
    """What 'save' answers."""
    one, other = self.one, self.other
    #  void QAbstractFormBuilder::save(QIODevice *dev, QWidget *widget)
    dev = QBuffer()
    widget = QWidget()
    one.save(dev, widget)
    dev2 = QBuffer()
    widget2 = QWidget()
    other.save(dev2, widget2)

  def test_add_menu_action(self) -> None:
    """What 'addMenuAction' answers."""
    one, other = self.one, self.other
    #  void QAbstractFormBuilder::addMenuAction(QAction *action)
    action = QAction('Hello World')
    one.addMenuAction(action)
    action2 = QAction('abcdefgh')
    other.addMenuAction(action2)

  def test_apply_property_internally(self) -> None:
    """What 'applyPropertyInternally' answers."""
    one, other = self.one, self.other
    #  bool QAbstractFormBuilder::applyPropertyInternally(QObject *o, const
    #      QString &propertyName, const QVariant &value)
    o = QObject()
    self.assertAnswer(
        one.applyPropertyInternally(o, 'Hello World', QVariant(5)), False)
    o2 = QObject()
    self.assertAnswer(
        other.applyPropertyInternally(o2, 'abcdefgh', QVariant('12')), False)
    o3 = QObject()
    self.assertAnswer(
        one.applyPropertyInternally(o3, 'x=1; y=2', QVariant(2.5)), False)
    o4 = QObject()
    self.assertAnswer(
        other.applyPropertyInternally(o4, 'Hello World', QVariant(5)), False)

  def test_create_widget(self) -> None:
    """What 'createWidget' answers."""
    one, other = self.one, self.other
    #  QWidget *QAbstractFormBuilder::createWidget(const QString &widgetName,
    #      QWidget *parentWidget, const QString &name)
    parentWidget = QWidget()
    self.assertIsNone(
        one.createWidget('Hello World', parentWidget, 'abcdefgh'))
    parentWidget2 = QWidget()
    self.assertIsNone(
        other.createWidget('abcdefgh', parentWidget2, 'x=1; y=2'))

  def test_create_layout(self) -> None:
    """What 'createLayout' answers."""
    one, other = self.one, self.other
    #  QLayout *QAbstractFormBuilder::createLayout(const QString &layoutName,
    #      QObject *parent, const QString &name)
    parent = QObject()
    self.assertIsNone(one.createLayout('Hello World', parent, 'abcdefgh'))
    parent2 = QObject()
    self.assertIsNone(other.createLayout('abcdefgh', parent2, 'x=1; y=2'))

  def test_create_action(self) -> None:
    """What 'createAction' answers."""
    one, other = self.one, self.other
    #  QAction *QAbstractFormBuilder::createAction(QObject *parent, const
    #      QString &name)
    parent = QObject()
    self.assertIs(type(one.createAction(parent, 'Hello World')), QAction)
    parent2 = QObject()
    self.assertIs(type(other.createAction(parent2, 'abcdefgh')), QAction)

  def test_create_action_group(self) -> None:
    """What 'createActionGroup' answers."""
    one, other = self.one, self.other
    #  QActionGroup *QAbstractFormBuilder::createActionGroup(QObject *parent,
    #      const QString &name)
    parent = QObject()
    self.assertIs(
        type(one.createActionGroup(parent, 'Hello World')), QActionGroup)
    parent2 = QObject()
    self.assertIs(
        type(other.createActionGroup(parent2, 'abcdefgh')), QActionGroup)

  def test_reset(self) -> None:
    """What 'reset' answers."""
    one, other = self.one, self.other
    #  void QAbstractFormBuilder::reset()
    one.reset()
    other.reset()

  def test_create_action_ref_dom(self) -> None:
    """What 'createActionRefDom' answers."""
    one, other = self.one, self.other
    #  DomActionRef *QAbstractFormBuilder::createActionRefDom(QAction
    #      *action)
    action = QAction('Hello World')
    self.assertIsNotNone(one.createActionRefDom(action))
    action2 = QAction('abcdefgh')
    self.assertIsNotNone(other.createActionRefDom(action2))

  def test_create_dom(self) -> None:
    """What 'createDom' answers."""
    one, other = self.one, self.other
    #  DomAction *QAbstractFormBuilder::createDom(QAction *action)
    action = QAction('Hello World')
    self.assertIsNone(one.createDom(action))
    action2 = QAction('abcdefgh')
    self.assertIsNone(other.createDom(action2))
    #  DomActionGroup *QAbstractFormBuilder::createDom(QActionGroup
    #      *actionGroup)
    actionGroup = QActionGroup(QObject())
    self.assertIsNotNone(one.createDom(actionGroup))
    actionGroup2 = QActionGroup(QObject())
    self.assertIsNotNone(other.createDom(actionGroup2))
    #  DomButtonGroup *QAbstractFormBuilder::createDom(QButtonGroup
    #      *buttonGroup)
    buttonGroup = QButtonGroup()
    self.assertIsNone(one.createDom(buttonGroup))
    buttonGroup2 = QButtonGroup()
    self.assertIsNone(other.createDom(buttonGroup2))

  def test_save_connections(self) -> None:
    """What 'saveConnections' answers."""
    one, other = self.one, self.other
    #  DomConnections *QAbstractFormBuilder::saveConnections()
    self.assertIsNotNone(one.saveConnections())
    self.assertIsNotNone(other.saveConnections())

  def test_save_custom_widgets(self) -> None:
    """What 'saveCustomWidgets' answers."""
    one, other = self.one, self.other
    #  DomCustomWidgets *QAbstractFormBuilder::saveCustomWidgets()
    self.assertIsNone(one.saveCustomWidgets())
    self.assertIsNone(other.saveCustomWidgets())

  def test_save_tab_stops(self) -> None:
    """What 'saveTabStops' answers."""
    one, other = self.one, self.other
    #  DomTabStops *QAbstractFormBuilder::saveTabStops()
    self.assertIsNone(one.saveTabStops())
    self.assertIsNone(other.saveTabStops())

  def test_save_resources(self) -> None:
    """What 'saveResources' answers."""
    one, other = self.one, self.other
    #  DomResources *QAbstractFormBuilder::saveResources()
    self.assertIsNone(one.saveResources())
    self.assertIsNone(other.saveResources())

  def test_save_button_groups(self) -> None:
    """What 'saveButtonGroups' answers."""
    one, other = self.one, self.other
    #  DomButtonGroups *QAbstractFormBuilder::saveButtonGroups(const QWidget
    #      *mainContainer)
    mainContainer = QWidget()
    self.assertIsNone(one.saveButtonGroups(mainContainer))
    mainContainer2 = QWidget()
    self.assertIsNone(other.saveButtonGroups(mainContainer2))

  def test_compute_properties(self) -> None:
    """What 'computeProperties' answers."""
    one, other = self.one, self.other
    #  QList<DomProperty *> QAbstractFormBuilder::computeProperties(QObject
    #      *obj)
    obj = QObject()
    self.assertEqual(len(one.computeProperties(obj)), 1)
    obj2 = QObject()
    self.assertEqual(len(other.computeProperties(obj2)), 1)

  def test_create_property(self) -> None:
    """What 'createProperty' answers."""
    one, other = self.one, self.other
    #  DomProperty *QAbstractFormBuilder::createProperty(QObject *object,
    #      const QString &propertyName, const QVariant &value)
    object = QObject()
    self.assertIsNotNone(
        one.createProperty(object, 'Hello World', QVariant(5)))
    object2 = QObject()
    self.assertIsNotNone(
        other.createProperty(object2, 'abcdefgh', QVariant('12')))

  def test_save_resource(self) -> None:
    """What 'saveResource' answers."""
    one, other = self.one, self.other
    #  DomProperty *QAbstractFormBuilder::saveResource(const QVariant &v)
    #      const
    self.assertIsNone(one.saveResource(QVariant(5)))
    self.assertIsNone(other.saveResource(QVariant('12')))

  def test_save_color_group(self) -> None:
    """What 'saveColorGroup' answers."""
    one, other = self.one, self.other
    #  DomColorGroup *QAbstractFormBuilder::saveColorGroup(const QPalette
    #      &palette)
    self.assertIsNotNone(one.saveColorGroup(QPalette(QColor(12, 34, 56))))
    self.assertIsNotNone(
        other.saveColorGroup(QPalette(QColor(200, 100, 50))))

  def test_save_brush(self) -> None:
    """What 'saveBrush' answers."""
    one, other = self.one, self.other
    #  DomBrush *QAbstractFormBuilder::saveBrush(const QBrush &brush)
    self.assertIsNotNone(one.saveBrush(QBrush(QColor(12, 34, 56))))
    self.assertIsNotNone(
        other.saveBrush(
            QBrush(QColor(200, 100, 50), Qt.BrushStyle.Dense4Pattern)))

  def test_resource_builder(self) -> None:
    """What 'resourceBuilder' answers."""
    one, other = self.one, self.other
    #  QResourceBuilder *QAbstractFormBuilder::resourceBuilder() const
    self.assertIsNotNone(one.resourceBuilder())
    self.assertIsNotNone(other.resourceBuilder())

  def test_text_builder(self) -> None:
    """What 'textBuilder' answers."""
    one, other = self.one, self.other
    #  QTextBuilder *QAbstractFormBuilder::textBuilder() const
    self.assertIsNotNone(one.textBuilder())
    self.assertIsNotNone(other.textBuilder())

class TestQAbstractFormBuilderOfQt(TestQAbstractFormBuilder):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
