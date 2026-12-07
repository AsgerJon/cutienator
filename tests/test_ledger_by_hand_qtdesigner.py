"""
TestLedgerByHandQtDesigner tests the items of the ledger of QtDesigner
written by hand on 2026-12-07: 'QAbstractFormBuilder.propertyMap' and
'toolbarAreaFromDOMAttributes' on Qt's map 'QHash<QString, DomProperty
*>', 'QDesignerPromotionInterface.promotedClasses' on Qt's list of
promoted classes, and four functions of QDesignerComponents
('initializePlugins', 'defaultPluginPaths', 'createActionEditor',
'createResourceEditor') on rituals holding a copy of Qt's code. They run
against the real target files. Where a check stands on a ritual the
target files here do not have yet (one written by hand on 2026-12-07), it
is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute import TypeException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication when
  none is made yet, since the editors of QDesignerComponents are
  widgets."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


def _createProperty(name: str, number: Any = None, enum: Any = None) -> Any:
  """Gives a DomProperty of an attribute name, holding a number or the
  name of a member of an enum."""
  from cutienator.QtDesigner import DomProperty
  made = DomProperty()
  made.setAttributeName(name)
  if number is not None:
    made.setElementNumber(number)
  if enum is not None:
    made.setElementEnum(enum)
  return made


class _OrSkip:
  """The '_orSkip' of the tests of this file."""

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])


class TestLedgerByHandQtDesigner(_OrSkip, BaseTest):
  """The map of properties and the list of promoted classes."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QAbstractFormBuilder   # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_property_map(self) -> None:
    """The properties by their attribute names, the last of a name
    winning, in a new map Python owns."""
    from cutienator.QtCore import QHash, QList
    from cutienator.QtDesigner import DomProperty, QAbstractFormBuilder
    first = _createProperty('text', number=1)
    other = _createProperty('toolBarArea', number=2)
    last = _createProperty('text', number=3)
    found = self._orSkip(
        lambda: QAbstractFormBuilder.propertyMap([first, other, last]))
    self.assertIsInstance(found, QHash[str, DomProperty])
    self.assertEqual(self._orSkip(lambda: len(found)), 2)
    self.assertEqual(sorted(found), ['text', 'toolBarArea'])
    self.assertIs(found['text'], last)
    self.assertIs(found['toolBarArea'], other)
    self.assertEqual(found['text'].elementNumber(), 3)
    self.assertNotIn('absent', found)
    asList = QList[DomProperty]((first, other))
    found = QAbstractFormBuilder.propertyMap(asList)
    self.assertIs(found['text'], first)
    self.assertEqual(len(QAbstractFormBuilder.propertyMap([])), 0)

  def test_property_map_refuses(self) -> None:
    """What is no list of DomProperty is refused before C++."""
    from cutienator.QtDesigner import QAbstractFormBuilder
    for wrong in [5, 'text', None, [5], [None], True,
                  [_createProperty('a'), 'b']]:
      with self.assertRaises(TypeError):
        QAbstractFormBuilder.propertyMap(wrong)

  def test_toolbar_area(self) -> None:
    """The area of the property 'toolBarArea', by number or by the name
    of a member, and the top area where there is none."""
    from cutienator.QtCore import Qt
    from cutienator.QtDesigner import QAbstractFormBuilder
    read = QAbstractFormBuilder.toolbarAreaFromDOMAttributes
    right = _createProperty('toolBarArea', number=2)
    bottom = _createProperty('toolBarArea', enum='BottomToolBarArea')
    found = self._orSkip(lambda: read({'toolBarArea': right}))
    self.assertIs(found, Qt.ToolBarArea.RightToolBarArea)
    self.assertIs(read({'toolBarArea': bottom}),
                  Qt.ToolBarArea.BottomToolBarArea)
    self.assertIs(read(QAbstractFormBuilder.propertyMap([right])),
                  Qt.ToolBarArea.RightToolBarArea)
    self.assertIs(read({}), Qt.ToolBarArea.TopToolBarArea)
    self.assertIs(read({'toolBarBreak': right}),
                  Qt.ToolBarArea.TopToolBarArea)
    #  A property of another kind is the top area, as in Qt.
    text = _createProperty('toolBarArea')
    text.setElementString(None)
    self.assertIs(read({'toolBarArea': text}),
                  Qt.ToolBarArea.TopToolBarArea)

  def test_toolbar_area_refuses(self) -> None:
    """What is no map of properties is refused before C++."""
    from cutienator.QtDesigner import QAbstractFormBuilder
    read = QAbstractFormBuilder.toolbarAreaFromDOMAttributes
    self._orSkip(lambda: read({}))
    for wrong in [5, 'toolBarArea', None, [1, 2], {'toolBarArea': 5},
                  {1: _createProperty('toolBarArea', number=2)}]:
      with self.assertRaises(TypeException):
        read(wrong)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QDesignerPromotionInterface  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_promoted_class_list(self) -> None:
    """The list of Qt of promoted classes, made of a list or tuple of
    Python, each element a copy Python owns."""
    from cutienator.QtCore import QList
    from cutienator.QtDesigner import QDesignerPromotionInterface
    PromotedClass = QDesignerPromotionInterface.PromotedClass
    kind = QList[PromotedClass]
    made = kind([PromotedClass(), PromotedClass(), PromotedClass()])
    self.assertEqual(self._orSkip(lambda: len(made)), 3)
    for element in made:
      self.assertIsInstance(element, PromotedClass)
      self.assertIsNone(element.baseItem)
      self.assertIsNone(element.promotedItem)
    self.assertEqual(len(kind((PromotedClass(),))), 1)
    self.assertEqual(len(kind()), 0)
    with self.assertRaises(TypeError):
      kind([PromotedClass(), 5])

  def test_promoted_classes_written_by_python(self) -> None:
    """Qt calls the 'promotedClasses' a class of Python wrote, and gets
    its list."""
    from cutienator.QtCore import QList
    from cutienator.QtDesigner import QDesignerPromotionInterface
    from cutienator.occult import Rituals
    PromotedClass = QDesignerPromotionInterface.PromotedClass
    self.assertNotIn('__virtual_left_out__',
                     vars(QDesignerPromotionInterface))
    self.assertIn('promotedClasses', vars(QDesignerPromotionInterface)[
        '__virtual_functions__'])
    given = []  # type: List[Any]

    class Promotion(QDesignerPromotionInterface):
      """Gives what 'given' holds."""

      def promotedClasses(self) -> Any:
        """The promoted classes."""
        return given[0]

      def referencedPromotedClassNames(self) -> Any:
        """None referenced."""
        return set()

      def addPromotedClass(self, a: Any, b: Any, c: Any, d: Any) -> bool:
        """Adds nothing."""
        return False

      def removePromotedClass(self, a: Any, b: Any) -> bool:
        """Removes nothing."""
        return False

      def changePromotedClassName(self, a: Any, b: Any, c: Any) -> bool:
        """Changes nothing."""
        return False

      def setPromotedClassIncludeFile(self, a: Any, b: Any, c: Any) -> bool:
        """Sets nothing."""
        return False

      def promotionBaseClasses(self) -> Any:
        """No base classes."""
        return []

    promotion = Promotion()
    ritual = 'ritual_ZNK27QDesignerPromotionInterface15promotedClassesEv'

    def askQt() -> Any:
      """What Qt's 'promotedClasses()' gives, through the C++ object."""
      address = Rituals.callFrom(
          'QtDesigner', ritual, promotion.uglySide.getAddress())
      return QList[PromotedClass]._cuteOwning(address)

    given.append(QList[PromotedClass]([PromotedClass(), PromotedClass()]))
    found = self._orSkip(askQt)
    self.assertIsInstance(found, QList[PromotedClass])
    self.assertEqual(len(found), 2)
    given[0] = (PromotedClass(),)
    self.assertEqual(len(askQt()), 1)
    given[0] = []
    self.assertEqual(len(askQt()), 0)
    given[0] = [5]
    with self.assertRaises(TypeError):
      askQt()


class TestLedgerByHandQtDesignerComponents(_OrSkip, BaseTest):
  """The functions of QDesignerComponents written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, a QApplication, which the editors want; the
    objects Qt keeps an address of, kept as long as the run."""
    cls.app = _app()
    from cutienator.QtWidgets import QApplication
    if not isinstance(cls.app, QApplication):
      raise unittest.SkipTest(
          'these tests need a QApplication, and another '
          'application was made before them in this run')
    cls.kept = []

  def _createCore(self, settings: bool, extensions: bool) -> Any:
    """Gives a core, with a settings manager written in Python and an
    extension manager where asked, kept as long as the run: Qt's editors
    keep its address and read its settings as they go; and the list of
    what Qt asked the settings."""
    from cutienator.QtDesigner import QDesignerFormEditorInterface
    from cutienator.QtDesigner import QDesignerSettingsInterface
    from cutienator.QtDesigner import QExtensionManager
    from cutienator.QtCore import QVariant
    core = QDesignerFormEditorInterface()
    self.kept.append(core)
    asked = []  # type: List[str]

    class Settings(QDesignerSettingsInterface):
      """Settings that keep nothing and say what Qt asked."""

      def beginGroup(self, prefix: str) -> None:
        """Notes the group."""
        asked.append('beginGroup %s' % prefix)

      def endGroup(self) -> None:
        """Notes the end."""
        asked.append('endGroup')

      def contains(self, key: str) -> bool:
        """Holds nothing."""
        return False

      def setValue(self, key: str, value: Any) -> None:
        """Notes the key."""
        asked.append('setValue %s' % key)

      def value(self, key: str, defaultValue: Any) -> Any:
        """Gives the default."""
        asked.append('value %s' % key)
        return QVariant(defaultValue)

      def remove(self, key: str) -> None:
        """Removes nothing."""

    if settings:
      manager = Settings()
      self.kept.append(manager)
      core.setSettingsManager(manager)
    if extensions:
      extensionManager = QExtensionManager()
      self.kept.append(extensionManager)
      core.setExtensionManager(extensionManager)
    return core, asked

  def test_default_plugin_paths(self) -> None:
    """The plugin paths of Qt's plugin manager, as a QStringList."""
    from cutienator.QtCore import QStringList
    from cutienator.QtDesigner import QDesignerComponents
    from cutienator.QtDesigner import QDesignerPluginManager
    found = self._orSkip(QDesignerComponents.defaultPluginPaths)
    self.assertIsInstance(found, QStringList)
    self.assertEqual(list(found),
                     list(QDesignerPluginManager.defaultPluginPaths()))
    self.assertTrue(len(found) > 0)
    for path in found:
      self.assertIsInstance(path, str)
      self.assertIn('designer', path)

  def test_initialize_plugins(self) -> None:
    """Plugins loaded into a core with no widget database: nothing to
    load into, as in Qt; None and others refused before C++."""
    from cutienator.QtDesigner import QDesignerComponents
    core, _ = self._createCore(False, False)
    self.assertIsNone(self._orSkip(
        lambda: QDesignerComponents.initializePlugins(core)))
    for wrong in [None, 5, 'core', self.app]:
      with self.assertRaises(TypeException):
        QDesignerComponents.initializePlugins(wrong)

  def test_initialize_plugins_refuses_lacking(self) -> None:
    """A core whose widget database or widget factory of Qt's own
    classes lacks what Qt's code reads, refused before C++; with a
    plugin manager the factory takes the plugins."""
    from cutienator.QtDesigner import QDesignerComponents
    from cutienator.QtDesigner import QDesignerPluginManager
    from cutienator.QtDesigner import qdesigner_internal
    load = QDesignerComponents.initializePlugins
    core, _ = self._createCore(True, True)
    factory = qdesigner_internal.WidgetFactory(core, None)
    self.kept.append(factory)
    core.setWidgetFactory(factory)
    with self.assertRaises(RuntimeError):
      self._orSkip(lambda: load(core))
    base = qdesigner_internal.WidgetDataBase(core, None)
    self.kept.append(base)
    core.setWidgetDataBase(base)
    with self.assertRaises(RuntimeError):
      load(core)
    other, _ = self._createCore(True, True)
    plugins = QDesignerPluginManager(other)
    self.kept.append(plugins)
    plugins.setPluginPaths([])
    other.setPluginManager(plugins)
    alone = qdesigner_internal.WidgetDataBase(other, None)
    self.kept.append(alone)
    other.setWidgetDataBase(alone)
    #  Its core has no widget factory of Qt's own.
    with self.assertRaises(RuntimeError):
      load(other)
    ready, _ = self._createCore(True, True)
    readyPlugins = QDesignerPluginManager(ready)
    self.kept.append(readyPlugins)
    #  No plugin paths, so that no plugin of the machine is loaded into
    #  the run.
    readyPlugins.setPluginPaths([])
    ready.setPluginManager(readyPlugins)
    readyFactory = qdesigner_internal.WidgetFactory(ready, None)
    self.kept.append(readyFactory)
    ready.setWidgetFactory(readyFactory)
    self.assertIsNone(load(ready))
    #  A database of Qt's own as well, its default values grabbed from
    #  a widget of each item.
    readyBase = qdesigner_internal.WidgetDataBase(ready, None)
    self.kept.append(readyBase)
    ready.setWidgetDataBase(readyBase)
    count = readyBase.count()
    self.assertTrue(count > 0)
    self.assertIsNone(load(ready))
    self.assertEqual(readyBase.count(), count)

  def test_create_action_editor(self) -> None:
    """Qt's action editor, on a core and with or without a parent."""
    from cutienator.QtDesigner import QDesignerActionEditorInterface
    from cutienator.QtDesigner import QDesignerComponents
    from cutienator.QtDesigner import qdesigner_internal
    from cutienator.QtWidgets import QWidget
    core, asked = self._createCore(True, False)
    parent = QWidget()
    self.kept.append(parent)
    editor = self._orSkip(
        lambda: QDesignerComponents.createActionEditor(core, parent))
    self.kept.append(editor)
    self.assertIsInstance(editor, QDesignerActionEditorInterface)
    self.assertIsInstance(editor, qdesigner_internal.ActionEditor)
    self.assertEqual(editor.metaObject().className(),
                     'qdesigner_internal::ActionEditor')
    #  Qt's ActionEditor's own functions, not abstract methods.
    self.assertIsNone(editor.formWindow())
    editor.setFormWindow(None)
    self.assertEqual(editor.filter(), '')
    self.assertIs(editor.parentWidget(), parent)
    self.assertEqual(editor.core().uglySide.getAddress(),
                     core.uglySide.getAddress())
    self.assertIn('value ActionEditorViewMode', asked)
    alone = QDesignerComponents.createActionEditor(core, None)
    self.kept.append(alone)
    self.assertIsNone(alone.parentWidget())

  def test_create_action_editor_refuses(self) -> None:
    """A core that is none, or has no settings, and a parent that is
    no widget, refused before C++."""
    from cutienator.QtDesigner import QDesignerComponents
    create = QDesignerComponents.createActionEditor
    core, _ = self._createCore(True, False)
    for wrong in [None, 5, self.app]:
      with self.assertRaises(TypeException):
        create(wrong, None)
    for wrong in [5, 'parent', core]:
      with self.assertRaises(TypeException):
        create(core, wrong)
    with self.assertRaises(RuntimeError):
      create(self._createCore(False, True)[0], None)

  def test_create_resource_editor(self) -> None:
    """Qt's resource view, on a core with no language extension."""
    from cutienator.QtDesigner import QDesignerComponents, QtResourceView
    from cutienator.QtWidgets import QWidget
    core, asked = self._createCore(True, True)
    parent = QWidget()
    self.kept.append(parent)
    view = self._orSkip(
        lambda: QDesignerComponents.createResourceEditor(core, parent))
    self.kept.append(view)
    self.assertIsInstance(view, QtResourceView)
    self.assertIs(view.parentWidget(), parent)
    self.assertIn('beginGroup ResourceBrowser', asked)
    self.assertTrue(view.isResourceEditingEnabled())
    alone = QDesignerComponents.createResourceEditor(core, None)
    self.kept.append(alone)
    self.assertIsInstance(alone, QtResourceView)
    self.assertIsNone(alone.parentWidget())

  def test_create_resource_editor_refuses(self) -> None:
    """A core that is none, or lacks an extension manager or settings,
    and a parent that is no widget, refused before C++."""
    from cutienator.QtDesigner import QDesignerComponents
    create = QDesignerComponents.createResourceEditor
    core, _ = self._createCore(True, True)
    for wrong in [None, 5]:
      with self.assertRaises(TypeException):
        create(wrong, None)
    with self.assertRaises(TypeException):
      create(core, 5)
    with self.assertRaises(RuntimeError):
      create(self._createCore(True, False)[0], None)
    with self.assertRaises(RuntimeError):
      create(self._createCore(False, True)[0], None)
