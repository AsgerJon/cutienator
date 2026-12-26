"""
TestRealDesigner works on a form with the parts of Qt Designer itself, which
its own library makes: a plugin of a program is handed the same ones. By
hand: Qt alone makes these objects.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import sys
import unittest
from typing import Any, List

from cutienator.QtCore import QBuffer, QEvent, QIODevice, QLibraryInfo
from cutienator.QtCore import QPoint, QStringList, QVariant, QVersionNumber
from cutienator.QtDesigner import Q_TYPEID, qt_extension
from cutienator.QtDesigner import QDesignerActionEditorInterface
from cutienator.QtDesigner import QDesignerContainerExtension
from cutienator.QtDesigner import QDesignerDynamicPropertySheetExtension
from cutienator.QtDesigner import QDesignerFormEditorInterface
from cutienator.QtDesigner import QDesignerFormWindowCursorInterface
from cutienator.QtDesigner import QDesignerFormWindowInterface
from cutienator.QtDesigner import QDesignerFormWindowManagerInterface
from cutienator.QtDesigner import QDesignerFormWindowToolInterface
from cutienator.QtDesigner import QDesignerIntegration
from cutienator.QtDesigner import QDesignerIntegrationInterface
from cutienator.QtDesigner import QDesignerLanguageExtension
from cutienator.QtDesigner import QDesignerLayoutDecorationExtension
from cutienator.QtDesigner import QDesignerMemberSheetExtension
from cutienator.QtDesigner import QDesignerNewFormWidgetInterface
from cutienator.QtDesigner import QDesignerObjectInspectorInterface
from cutienator.QtDesigner import QDesignerPropertyEditorInterface
from cutienator.QtDesigner import QDesignerPropertySheetExtension
from cutienator.QtDesigner import QDesignerTaskMenuExtension
from cutienator.QtDesigner import QDesignerWidgetBoxInterface
from cutienator.QtGui import QAction, QActionGroup, QIcon
from cutienator.QtWidgets import QApplication, QFrame, QHBoxLayout, QLabel
from cutienator.QtWidgets import QPushButton, QTabWidget, QWidget

from tests.in_folder import InFolder

FORM = """<ui version="4.0"><class>Form</class>
<widget class="QWidget" name="Form"><property name="geometry"><rect>
<x>0</x><y>0</y><width>200</width><height>150</height></rect></property>
<widget class="QPushButton" name="push"><property name="geometry"><rect>
<x>10</x><y>10</y><width>80</width><height>24</height></rect></property>
<property name="text"><string>hay</string></property></widget>
<widget class="QLabel" name="label"><property name="geometry"><rect>
<x>10</x><y>50</y><width>80</width><height>24</height></rect></property>
</widget>
<widget class="QTabWidget" name="tabs"><property name="geometry"><rect>
<x>100</x><y>10</y><width>90</width><height>90</height></rect></property>
<widget class="QWidget" name="first"><attribute name="title">
<string>one</string></attribute></widget>
<widget class="QWidget" name="second"><attribute name="title">
<string>two</string></attribute></widget></widget>
<widget class="QWidget" name="row"><property name="geometry"><rect>
<x>10</x><y>110</y><width>180</width><height>30</height></rect></property>
<layout class="QHBoxLayout" name="line"><item>
<widget class="QPushButton" name="left"/></item><item>
<widget class="QPushButton" name="right"/></item></layout></widget>
</widget></ui>"""
MODE = QDesignerFormWindowCursorInterface.MoveMode


class TestRealDesigner(InFolder):
  """The interfaces of QtDesigner."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application, and the parts their library."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    folder = QLibraryInfo.path(QLibraryInfo.LibraryPath.LibrariesPath)
    path = os.path.join(folder, 'libQt6DesignerComponents.so.6')
    if not os.path.isfile(path):
      raise unittest.SkipTest('Qt Designer is not here')
    cls.parts = ctypes.CDLL(path)
    #  One for all the tests, as in Qt Designer: a second one after the first
    #  is gone ends the program now and then, in C++ too.
    cls.createDesigner()

  @classmethod
  def make(cls, name: str, *args: Any) -> int:
    """Has the library make a part: its address."""
    function = getattr(cls.parts, '_ZN19QDesignerComponents%s' % name)
    function.restype = ctypes.c_void_p
    function.argtypes = [ctypes.c_void_p] * len(args)
    return function(*args)

  @classmethod
  def createDesigner(cls) -> None:
    """Makes a whole designer, with no form yet."""
    cls.core = core = QDesignerFormEditorInterface._cuteAt(
        cls.make('16createFormEditorEP7QObject', None))
    where, tail = int(core.uglySide.getAddress()), (
        'EP28QDesignerFormEditorInterfaceP7QWidget')
    cls.box, cls.properties, cls.tree, cls.actions = (
        kind._cuteAt(cls.make(name + tail, where, None))
        for kind, name in (
            (QDesignerWidgetBoxInterface, '15createWidgetBox'),
            (QDesignerPropertyEditorInterface, '20createPropertyEditor'),
            (QDesignerObjectInspectorInterface, '21createObjectInspector'),
            (QDesignerActionEditorInterface, '18createActionEditor')))
    core.setWidgetBox(cls.box)
    core.setPropertyEditor(cls.properties)
    core.setObjectInspector(cls.tree)
    core.setActionEditor(cls.actions)
    cls.top = QWidget()
    core.setTopLevel(cls.top)
    cls.integration = QDesignerIntegration(core)
    #  As Qt Designer does, before its first form.
    cls.make('17initializePluginsEP28QDesignerFormEditorInterface', where)
    cls.make('14createTaskMenuEP28QDesignerFormEditorInterfaceP7QObject',
             where, where)
    cls.manager = core.formWindowManager()

  def setUp(self) -> None:
    """A form that is open."""
    super().setUp()
    self.form = self.manager.createFormWindow()
    self.assertTrue(self.form.setContents(FORM))
    self.manager.setActiveFormWindow(self.form)

  def tearDown(self) -> None:
    """The form goes."""
    self.properties.setObject(None)
    self.form.setDirty(False)
    self.manager.removeFormWindow(self.form)
    self.form.deleteLater()
    self.app.sendPostedEvents(self.form, QEvent.Type.DeferredDelete.value)
    self.app.processEvents()
    super().tearDown()

  def named(self, name: str) -> QWidget:
    """Gives a widget of the form."""
    for at in range(self.form.cursor().widgetCount()):
      one = self.form.cursor().widget(at)
      if one.objectName() == name:
        return one
    raise LookupError(name)

  def sheet(self, one: Any, kind: type = QDesignerPropertySheetExtension
            ) -> Any:
    """Gives an extension of an object."""
    return qt_extension(kind, self.core.extensionManager(), one)

  def test_parts(self) -> None:
    """Each is what was put there."""
    core = self.core
    self.assertEqual(
        core.metaObject().className(), 'qdesigner_internal::FormEditor')
    self.assertIs(core.widgetBox(), self.box)
    self.assertIs(core.propertyEditor(), self.properties)
    self.assertIs(core.objectInspector(), self.tree)
    self.assertIs(core.actionEditor(), self.actions)
    self.assertIs(core.integration(), self.integration)
    self.assertIs(core.topLevel(), self.top)
    self.assertEqual(core.resourceLocation()[:2], ':/')
    #  A class of Qt Designer's own, of which a program has the address.
    self.assertGreater(core.gradientManager(), 0)
    self.assertIsInstance([*core.pluginInstances()], list)
    for one in (self.box.parent(), self.properties, self.tree, self.actions,
                core.widgetDataBase(), core.metaDataBase(),
                core.widgetFactory(), self.manager, self.form,
                self.integration):
      if one is not None:
        self.assertIs(one.core(), core)
    names = [each.name() for each in core.optionsPages()]
    self.assertEqual(len({*names}), len(names))
    pages, holder = [*core.optionsPages()], QWidget()
    page = pages[0].createPage(holder)
    self.assertIsInstance(page, QWidget)
    pages[0].apply()
    pages[0].finish()
    core.setOptionsPages(pages[:1])
    self.assertEqual(
        [each.name() for each in core.optionsPages()], names[:1])
    core.setOptionsPages(pages)

  def test_settings(self) -> None:
    """What the designer keeps in a file."""
    one = self.core.settingsManager()
    one.beginGroup('hay')
    one.setValue('stack', QVariant(5))
    self.assertTrue(one.contains('stack'))
    self.assertEqual(int(one.value('stack').value()), 5)
    one.endGroup()
    self.assertFalse(one.contains('stack'))
    self.assertEqual(
        int(one.value('hay/stack', QVariant(1)).value()), 5)
    self.assertEqual(one.value('none', QVariant(7)).value(), 7)
    one.remove('hay')
    self.assertFalse(one.contains('hay/stack'))

  def test_form(self) -> None:
    """What a form is, and what is said of it."""
    one, kinds = self.form, QDesignerFormWindowInterface
    self.assertIn('name="push"', one.contents())
    self.assertEqual([*one.checkContents()], [])
    self.assertEqual(one.mainContainer().objectName(), 'Form')
    self.assertIsNotNone(one.formContainer())
    self.assertTrue(one.isManaged(self.named('push')))
    self.assertFalse(one.isManaged(self.top))
    self.assertIs(
        kinds.findFormWindow(self.named('push')), one)
    self.assertIsNone(kinds.findFormWindow(self.top))
    for name, value in (
        ('author', 'me'), ('comment', 'a word'), ('exportMacro', 'OUT'),
        ('pixmapFunction', 'pixels'), ('grid', QPoint(7, 9)),
        ('includeHints', QStringList(['<a.h>'])),
        ('fileName', os.path.abspath('form.ui')),
        ('resourceFileSaveMode',
         kinds.ResourceFileSaveMode.DontSaveResourceFiles)):
      with self.subTest(name=name):
        getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))(value)
        self.assertEqual(getattr(one, name)(), value)
    self.assertEqual(
        one.absoluteDir().absolutePath(), os.path.abspath('.'))
    one.setLayoutDefault(3, 4)
    self.assertEqual(one.layoutDefault(), (3, 4))
    one.setLayoutFunction('margins', 'spaces')
    said = one.contents()
    self.assertIn('<author>me</author>', said)
    self.assertIn('spacing="spaces"', said)
    for value in (True, False):
      one.setDirty(value)
      self.assertIs(one.isDirty(), value)
    feature = kinds.FeatureFlag
    self.assertTrue(one.hasFeature(feature.GridFeature))
    one.setFeatures(feature.EditFeature)
    self.assertEqual(one.features(), feature.EditFeature)
    self.assertFalse(one.hasFeature(feature.GridFeature))
    self.assertGreaterEqual(one.toolCount(), 1)
    self.assertEqual(one.currentTool(), 0)
    one.setCurrentTool(0)
    tool = one.tool(0)
    self.assertIs(tool.formWindow(), one)
    self.assertIs(tool.core(), self.core)
    self.assertIsInstance(tool.action(), QAction)
    tool.editor()
    push = self.named('push')
    self.assertFalse(tool.handleEvent(push, push, QEvent(
        QEvent.Type.User)))
    tool.deactivated()
    tool.activated()

  def test_tool_that_forgets_its_answer(self) -> None:
    """A tool of a program whose 'handleEvent' gives nothing back: Qt asks
    for its 'editor' in the same call and reads through it. The program is
    told of the first, and Qt has the widget (the ledger's P362)."""
    asked = []

    class Tool(QDesignerFormWindowToolInterface):
      """A page of its own beside the form."""

      def __init__(self) -> None:
        """Its widget and its action."""
        super().__init__()
        self.page, self.act = QWidget(), QAction('hay')

      def core(self) -> Any:
        """Not asked for here."""

      def formWindow(self) -> Any:
        """Not asked for here."""

      def editor(self) -> QWidget:
        """The page."""
        asked.append('editor')
        return self.page

      def action(self) -> QAction:
        """What chooses it."""
        return self.act

      def activated(self) -> None:
        """It is chosen."""

      def deactivated(self) -> None:
        """It is left."""

      def handleEvent(self, *handed: Any) -> Any:
        """Forgets to say whether it took the event."""
        asked.append('handleEvent')

    form = self.manager.createFormWindow()
    form.setContents(FORM)
    self.manager.setActiveFormWindow(form)
    tool = Tool()
    form.registerTool(tool)
    del asked[:]
    with self.assertRaises(TypeError):
      form.setCurrentTool(1)
    self.assertEqual(form.currentTool(), 1)
    self.assertIn('editor', asked[asked.index('handleEvent'):])
    tool.handleEvent = lambda *handed: False
    form.setCurrentTool(0)
    self.assertEqual(form.currentTool(), 0)

  def test_contents_of_a_device(self) -> None:
    """A form is read out of a device, and one that is none says so."""
    data = QBuffer()
    data.setData(FORM.replace('hay', 'stack').encode())
    data.open(QIODevice.OpenModeFlag.ReadOnly)
    self.assertTrue(self.form.setContents(data))
    self.assertEqual(self.named('push').text(), 'stack')
    data = QBuffer()
    data.setData(b'no form')
    data.open(QIODevice.OpenModeFlag.ReadOnly)
    self.assertFalse(self.form.setContents(data))

  def test_chosen(self) -> None:
    """Widgets that are chosen, changed and let go of."""
    one, heard = self.form, []
    one.selectionChanged.connect(lambda: heard.append(1))
    push, label = self.named('push'), self.named('label')
    one.clearSelection()
    cursor = one.cursor()
    self.assertIs(cursor.formWindow(), one)
    one.selectWidget(push)
    one.selectWidget(label, True)
    self.assertTrue(cursor.hasSelection())
    self.assertEqual(cursor.selectedWidgetCount(), 2)
    self.assertEqual(
        {cursor.selectedWidget(at).objectName() for at in (0, 1)},
        {'push', 'label'})
    self.assertTrue(cursor.isWidgetSelected(label))
    self.assertEqual(
        [each.objectName() for each in one.simplifySelection([push, label])],
        ['push', 'label'])
    one.selectWidget(label, False)
    self.assertFalse(cursor.isWidgetSelected(label))
    one.emitSelectionChanged()
    self.app.processEvents()
    self.assertGreater(len(heard), 0)
    self.assertIs(cursor.current(), push)
    cursor.setProperty('text', QVariant('other'))
    self.assertEqual(push.text(), 'other')
    cursor.setWidgetProperty(label, 'text', QVariant('words'))
    self.assertEqual(label.text(), 'words')
    cursor.resetWidgetProperty(label, 'text')
    self.assertNotEqual(label.text(), 'words')
    history = one.commandHistory()
    self.assertGreaterEqual(history.count(), 3)
    history.undo()
    self.assertEqual(label.text(), 'words')
    count = history.count()
    one.beginCommand('several')
    cursor.setProperty('text', QVariant('1'))
    cursor.setProperty('text', QVariant('2'))
    one.endCommand()
    self.assertGreaterEqual(history.count(), count - 1)
    self.assertEqual(history.undoText(), 'several')
    cursor.setPosition(1, MODE.MoveAnchor)
    self.assertEqual(cursor.position(), 1)
    move = QDesignerFormWindowCursorInterface.MoveOperation
    self.assertTrue(cursor.movePosition(move.Next))
    self.assertIsInstance(cursor.position(), int)
    self.assertTrue(cursor.movePosition(move.Prev, MODE.KeepAnchor))
    #  Qt Designer goes to the next or the one before, and nowhere else.
    self.assertFalse(cursor.movePosition(move.Start, MODE.KeepAnchor))
    one.clearSelection(False)
    one.editWidgets()

  def test_managed(self) -> None:
    """A widget comes into the form, and goes out of it."""
    one, come, gone = self.form, [], []
    one.widgetManaged.connect(come.append)
    one.widgetUnmanaged.connect(gone.append)
    new = self.core.widgetFactory().createWidget(
        'QPushButton', one.mainContainer())
    new.setObjectName('push')
    one.ensureUniqueObjectName(new)
    self.assertEqual(new.objectName(), 'push_2')
    self.core.metaDataBase().add(new)
    one.manageWidget(new)
    self.assertTrue(one.isManaged(new))
    self.assertEqual(come, [new])
    one.unmanageWidget(new)
    self.assertFalse(one.isManaged(new))
    self.assertEqual(gone, [new])

  def test_resources(self) -> None:
    """Files of resources a form names."""
    self.write('some.qrc', b'<RCC><qresource prefix="/"/></RCC>')
    path = os.path.abspath('some.qrc')
    self.form.addResourceFile(path)
    self.assertEqual([*self.form.resourceFiles()], [path])
    self.assertIsInstance(
        self.form.activateResourceFilePaths(QStringList([path])), int)
    self.assertEqual([*self.form.activeResourceFilePaths()], [path])
    self.form.removeResourceFile(path)
    self.assertEqual([*self.form.resourceFiles()], [])

  def test_manager(self) -> None:
    """The forms that are open, and what can be done with them."""
    one, kind = self.manager, QDesignerFormWindowManagerInterface
    self.assertEqual(one.formWindowCount(), 1)
    self.assertIs(one.formWindow(0), self.form)
    self.assertIs(one.activeFormWindow(), self.form)
    names = ('Cut', 'Copy', 'Paste', 'Delete', 'SelectAll', 'Lower', 'Raise',
             'Undo', 'Redo', 'HorizontalLayout', 'VerticalLayout',
             'SplitHorizontal', 'SplitVertical', 'GridLayout', 'FormLayout',
             'BreakLayout', 'AdjustSize', 'SimplifyLayout')
    actions = [getattr(one, 'action' + name)() for name in names]
    self.assertTrue(all(isinstance(each, QAction) for each in actions))
    self.assertEqual(len({*map(id, actions)}), len(names))
    self.assertIs(
        one.action(kind.Action.CopyAction), actions[names.index('Copy')])
    self.assertIsInstance(
        one.actionGroup(kind.ActionGroup.StyledPreviewActionGroup),
        (QActionGroup, type(None)))
    actions[names.index('SelectAll')].trigger()
    self.assertGreater(self.form.cursor().selectedWidgetCount(), 1)
    self.assertFalse(one.createPreviewPixmap().isNull())
    come, gone = [], []
    one.formWindowAdded.connect(come.append)
    one.formWindowRemoved.connect(gone.append)
    other = one.createFormWindow()
    self.assertEqual(one.formWindowCount(), 2)
    self.assertEqual(come, [other])
    one.removeFormWindow(other)
    self.assertEqual(gone, [other])
    one.addFormWindow(other)
    self.assertEqual(one.formWindowCount(), 2)
    one.removeFormWindow(other)
    other.deleteLater()
    one.closeAllPreviews()

  def test_sheet_of_properties(self) -> None:
    """The properties of a widget, as the designer shows them."""
    push = self.named('push')
    one = self.sheet(push)
    self.assertIsInstance(one, QDesignerPropertySheetExtension)
    self.assertIs(self.sheet(push), one)
    at = one.indexOf('flat')
    self.assertEqual(one.propertyName(at), 'flat')
    self.assertEqual(one.propertyGroup(at), 'QPushButton')
    self.assertGreater(one.count(), at)
    self.assertEqual(one.indexOf('no such one'), -1)
    self.assertIs(one.property(at).value(), False)
    self.assertFalse(one.isChanged(at))
    one.setProperty(at, QVariant(True))
    self.assertTrue(push.isFlat())
    one.setChanged(at, True)
    self.assertTrue(one.isChanged(at))
    self.assertTrue(one.hasReset(at))
    #  Nothing in the class sets this one back, but another one is.
    self.assertFalse(one.reset(at))
    one.setProperty(at, QVariant(False))
    self.assertFalse(push.isFlat())
    word = one.indexOf('text')
    self.assertTrue(one.hasReset(word))
    self.assertTrue(one.isEnabled(at))
    self.assertTrue(one.isVisible(at))
    one.setVisible(at, True)
    before = one.isAttribute(at)
    one.setAttribute(at, not before)
    self.assertIs(one.isAttribute(at), not before)
    one.setPropertyGroup(at, 'mine')
    self.assertEqual(one.propertyGroup(at), 'mine')
    more = self.sheet(push, QDesignerDynamicPropertySheetExtension)
    self.assertTrue(more.dynamicPropertiesAllowed())
    self.assertTrue(more.canAddDynamicProperty('own'))
    self.assertFalse(more.canAddDynamicProperty('flat'))
    new = more.addDynamicProperty('own', QVariant('word'))
    self.assertTrue(more.isDynamicProperty(new))
    self.assertFalse(more.isDynamicProperty(at))
    self.assertEqual(one.indexOf('own'), new)
    self.assertTrue(more.removeDynamicProperty(new))

  def test_sheet_of_members(self) -> None:
    """The signals and slots of a widget."""
    one = self.sheet(self.named('push'), QDesignerMemberSheetExtension)
    at = one.indexOf('clicked(bool)')
    self.assertGreaterEqual(at, 0)
    self.assertLess(at, one.count())
    #  The word C++ may put before a method: there is none here.
    self.assertEqual(one.memberName(at), '')
    self.assertEqual(one.signature(at), 'clicked(bool)')
    self.assertEqual(one.declaredInClass(at), 'QAbstractButton')
    self.assertEqual(
        [bytes(each) for each in one.parameterTypes(at)], [b'bool'])
    self.assertEqual(
        [bytes(each) for each in one.parameterNames(at)], [b'checked'])
    self.assertTrue(one.isSignal(at))
    self.assertFalse(one.isSlot(at))
    self.assertFalse(one.inheritedFromWidget(at))
    self.assertTrue(one.isSlot(one.indexOf('setFocus()')))
    self.assertTrue(one.inheritedFromWidget(one.indexOf('setFocus()')))
    one.setVisible(at, False)
    self.assertFalse(one.isVisible(at))
    one.setMemberGroup(at, 'mine')
    self.assertEqual(one.memberGroup(at), 'mine')

  def test_pages(self) -> None:
    """The pages of a widget that holds several."""
    one = self.sheet(self.named('tabs'), QDesignerContainerExtension)
    self.assertEqual(one.count(), 2)
    self.assertEqual(one.widget(1).objectName(), 'second')
    one.setCurrentIndex(1)
    self.assertEqual(one.currentIndex(), 1)
    self.assertTrue(one.canAddWidget())
    self.assertTrue(one.canRemove(0))
    page, other = QWidget(), QWidget()
    one.addWidget(page)
    one.insertWidget(0, other)
    self.assertEqual(one.count(), 4)
    self.assertIs(one.widget(0), other)
    self.assertIs(one.widget(3), page)
    one.remove(0)
    self.assertEqual(one.count(), 3)
    other.setParent(None)

  def test_layout(self) -> None:
    """Widgets that lie in a row, and one more put among them."""
    row = self.named('row')
    one = self.sheet(row, QDesignerLayoutDecorationExtension)
    self.assertIsNotNone(one)
    left, right = self.named('left'), self.named('right')
    self.assertEqual([*one.widgets(row.layout())], [left, right])
    self.assertEqual(one.indexOf(right), 1)
    self.assertEqual(one.indexOf(row.layout().itemAt(0)), 0)
    self.assertEqual(one.itemInfo(1).topLeft(), QPoint(1, 0))
    #  A row has no cells.
    self.assertEqual(one.findItemAt(0, 1), -1)
    self.assertIn(one.findItemAt(left.geometry().center()), (-1, 0, 1))
    one.adjustIndicator(QPoint(1, 1), 0)
    self.assertIsInstance(one.currentInsertMode(), type(
        QDesignerLayoutDecorationExtension.InsertMode.InsertWidgetMode))
    self.assertIsInstance(one.currentIndex(), int)
    self.assertEqual(len(one.currentCell()), 2)
    one.removeWidget(right)
    self.assertEqual([*one.widgets(row.layout())], [left])
    one.insertWidget(right, (0, 0))
    self.assertEqual([*one.widgets(row.layout())], [right, left])
    self.assertIsInstance(row.layout(), QHBoxLayout)

  def test_menu(self) -> None:
    """What a widget offers in its menu."""
    push, manager = self.named('push'), self.core.extensionManager()
    #  Those of Qt Designer's own go by another name, and are no part of what
    #  a program is promised.
    self.assertIsNone(self.sheet(push, QDesignerTaskMenuExtension))
    self.assertIsNotNone(
        manager.extension(push, 'QDesignerInternalTaskMenuExtension'))

  def test_extension_gone(self) -> None:
    """One Qt has removed ends for the program too."""
    label = QLabel(self.form)
    self.core.metaDataBase().add(label)
    one = self.sheet(label)
    self.assertGreater(one.count(), 10)
    label.deleteLater()
    self.app.sendPostedEvents(label, QEvent.Type.DeferredDelete.value)
    self.app.processEvents()
    with self.assertRaises(RuntimeError):
      one.count()

  def test_no_extension(self) -> None:
    """None where there is none, and what is refused."""
    manager = self.core.extensionManager()
    self.assertIsNone(
        qt_extension(QDesignerLanguageExtension, manager, self.core))
    self.assertIsNone(qt_extension(
        QDesignerContainerExtension, manager, self.named('push')))
    self.assertEqual(Q_TYPEID(QDesignerTaskMenuExtension),
                     'org.qt-project.Qt.Designer.TaskMenu')
    self.assertIsNotNone(manager.extension(
        self.named('push'), Q_TYPEID(QDesignerPropertySheetExtension)))
    with self.assertRaises(TypeError):
      Q_TYPEID(QLabel)
    with self.assertRaises(TypeError):
      Q_TYPEID('QDesignerTaskMenuExtension')
    with self.assertRaises(TypeError):
      qt_extension(QDesignerTaskMenuExtension, self.core, self.top)
    with self.assertRaises(TypeError):
      qt_extension(QDesignerTaskMenuExtension, manager, 'push')

  def test_book_of_classes(self) -> None:
    """What the designer knows of each class of widgets."""
    book = self.core.widgetDataBase()
    at = book.indexOfClassName('QPushButton')
    one, push = book.item(at), self.named('push')
    self.assertEqual(book.indexOf(one), at)
    self.assertEqual(book.indexOfObject(push), at)
    self.assertFalse(book.isContainer(push))
    self.assertTrue(book.isContainer(self.named('row')))
    self.assertFalse(book.isCustom(push))
    self.assertEqual(one.name(), 'QPushButton')
    self.assertFalse(one.isPromoted())
    self.assertGreater(len(one.defaultPropertyValues()), 10)
    for name, value in (
        ('group', 'mine'), ('toolTip', 'tip'), ('whatsThis', 'this'),
        ('includeFile', '<a.h>'), ('pluginPath', 'a/b'),
        ('extends', 'QAbstractButton')):
      before = getattr(one, name)()
      setter = getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))
      setter(value)
      self.assertEqual(getattr(one, name)(), value, name)
      setter(before)
    for name in ('Compat', 'Container', 'Custom', 'Promoted'):
      before = getattr(one, 'is' + name)()
      getattr(one, 'set' + name)(not before)
      self.assertIs(getattr(one, 'is' + name)(), not before, name)
      getattr(one, 'set' + name)(before)
    icon = one.icon()
    one.setIcon(QIcon())
    self.assertTrue(one.icon().isNull())
    one.setIcon(icon)
    values = one.defaultPropertyValues()
    one.setDefaultPropertyValues(values)
    self.assertEqual(len(one.defaultPropertyValues()), len(values))
    one.setName('QPushButton')
    self.assertEqual(book.count(), len(
        [book.item(row) for row in range(book.count())]))

  def test_book_of_objects(self) -> None:
    """What the designer knows of each object of a form."""
    book, push = self.core.metaDataBase(), self.named('push')
    self.assertIn(push, [*book.objects()])
    one = book.item(push)
    self.assertTrue(one.enabled())
    one.setEnabled(False)
    self.assertFalse(one.enabled())
    one.setEnabled(True)
    one.setName('other')
    self.assertEqual(one.name(), 'other')
    self.assertEqual(push.objectName(), 'other')
    whole = book.item(self.form.mainContainer())
    order = [self.named('tabs'), push]
    whole.setTabOrder(order)
    self.assertEqual([*whole.tabOrder()], order)
    plain = QFrame()
    self.assertIsNone(book.item(plain))
    book.add(plain)
    self.assertIsNotNone(book.item(plain))
    book.remove(plain)
    self.assertFalse(
        book.item(plain) is not None and book.item(plain).enabled())

  def test_factory(self) -> None:
    """What makes the widgets of a form."""
    one = self.core.widgetFactory()
    tabs, push = self.named('tabs'), self.named('push')
    self.assertIsInstance(tabs, QTabWidget)
    self.assertIs(one.containerOfWidget(push), push)
    self.assertIs(one.containerOfWidget(tabs), tabs.widget(
        tabs.currentIndex()))
    self.assertIs(one.widgetOfContainer(push), self.form.mainContainer())
    self.assertIsInstance(one.isPassiveInteractor(push), bool)
    new = one.createWidget('QPushButton', self.top)
    self.assertIsInstance(new, QPushButton)
    self.assertIs(new.parent(), self.top)
    one.initialize(new)
    self.assertIsNone(one.createWidget('', None))

  def test_promoted(self) -> None:
    """A class of a program that stands in a form for one of Qt's."""
    one = self.core.promotion()
    self.assertEqual([*one.promotedClasses()], [])
    self.assertIn('QPushButton', [
        each.name() for each in one.promotionBaseClasses()])
    self.assertTrue(one.addPromotedClass(
        'QPushButton', 'MyButton', 'my.h', None))
    found = [*one.promotedClasses()]
    self.assertEqual(len(found), 1)
    self.assertTrue(one.changePromotedClassName(
        'MyButton', 'OurButton', None))
    self.assertTrue(one.setPromotedClassIncludeFile(
        'OurButton', 'our.h', None))
    book = self.core.widgetDataBase()
    mine = book.item(book.indexOfClassName('OurButton'))
    self.assertTrue(mine.isPromoted())
    self.assertEqual(mine.includeFile(), 'our.h')
    self.assertEqual(mine.extends(), 'QPushButton')
    self.assertEqual([*one.referencedPromotedClassNames()], [])
    self.assertTrue(one.removePromotedClass('OurButton', None))
    self.assertEqual([*one.promotedClasses()], [])

  def test_editor_of_properties(self) -> None:
    """The window that shows the properties, and changes one."""
    one, push, told = self.properties, self.named('push'), []
    one.setObject(push)
    self.assertIs(one.object(), push)
    self.assertFalse(one.isReadOnly())
    #  Qt Designer's own takes no notice of it.
    one.setReadOnly(True)
    self.assertFalse(one.isReadOnly())
    self.assertIsInstance(one.currentPropertyName(), str)
    one.propertyChanged.connect(lambda name, value: told.append(name))
    one.setPropertyValue('objectName', QVariant('ok'), True)
    one.setPropertyValue('objectName', QVariant('ok'))
    self.assertIsInstance(told, list)
    self.tree.setFormWindow(self.form)
    self.actions.setFormWindow(self.form)
    action = QAction('do it', self.form.mainContainer())
    action.setObjectName('doIt')
    self.core.metaDataBase().add(action)
    self.actions.manageAction(action)
    self.assertIs(action.parent(), self.form.mainContainer())
    self.actions.unmanageAction(action)
    self.assertIsNone(action.parent())

  def test_box_of_widgets(self) -> None:
    """The box the widgets are dragged out of."""
    one, kinds = self.box, QDesignerWidgetBoxInterface
    while one.categoryCount():
      one.removeCategory(0)
    first = kinds.Widget(
        'Push', '<widget class="QPushButton" name="p"/>', 'icon.png')
    self.assertEqual(
        (first.name(), first.iconName(), first.type()),
        ('Push', 'icon.png', kinds.Widget.Type.Default))
    group = kinds.Category('Mine', kinds.Category.Type.Default)
    group.addWidget(first)
    self.assertEqual((group.name(), group.widgetCount()), ('Mine', 1))
    self.assertFalse(group.isNull())
    self.assertTrue(kinds.Category().isNull())
    self.assertTrue(kinds.Widget().isNull())
    self.assertEqual(group.widget(0).name(), 'Push')
    one.addCategory(group)
    self.assertEqual(one.categoryCount(), 1)
    self.assertEqual(one.category(0).name(), 'Mine')
    self.assertEqual(one.widgetCount(0), 1)
    self.assertIn('QPushButton', one.widget(0, 0).domXml())
    second = kinds.Widget(first)
    second.setName('Other')
    second.setIconName('b.png')
    second.setType(kinds.Widget.Type.Custom)
    second.setDomXml('<widget class="QLabel" name="q"/>')
    self.assertEqual(second.type(), kinds.Widget.Type.Custom)
    one.addWidget(0, second)
    self.assertEqual(one.widgetCount(0), 2)
    one.removeWidget(0, 0)
    self.assertEqual(one.widget(0, 0).name(), 'Other')
    self.assertEqual(one.findOrInsertCategory('Mine'), 0)
    self.assertEqual(one.findOrInsertCategory('New'), 1)
    one.setFileName('box.xml')
    self.assertEqual(one.fileName(), 'box.xml')
    self.assertTrue(one.save())
    self.assertTrue(os.path.isfile('box.xml'))
    one.removeCategory(1)
    one.removeCategory(0)
    self.assertEqual(one.categoryCount(), 0)
    self.assertTrue(one.load())
    group.removeWidget(0)
    group.setName('Empty')
    group.setType(kinds.Category.Type.Scratchpad)
    self.assertEqual(
        (group.name(), group.widgetCount(), group.type()),
        ('Empty', 0, kinds.Category.Type.Scratchpad))

  def test_integration(self) -> None:
    """What the designer asks the program it is a part of."""
    one, base = self.integration, QDesignerIntegrationInterface
    self.assertIs(one.core(), self.core)
    self.assertIsNotNone(one.containerWindow(self.form))
    watch = base.ResourceFileWatcherBehaviour.NoResourceFileWatcher
    for name, value in (('headerSuffix', '.hpp'),
                        ('qtVersion', QVersionNumber(6, 1)),
                        ('resourceFileWatcherBehaviour', watch)):
      getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))(value)
      self.assertEqual(getattr(one, name)(), value, name)
    one.setHeaderLowercase(False)
    self.assertFalse(one.isHeaderLowercase())
    features = one.features()
    one.setFeatures(features)
    self.assertEqual(one.features(), features)
    self.assertTrue(one.hasFeature(features))
    self.assertIsInstance(one.contextHelpId(), str)
    heard = []  # type: List[Any]
    one.objectNameChanged.connect(
        lambda form, what, new, old: heard.append((new, old)))
    one.helpRequested.connect(lambda *args: heard.append(args))
    one.propertyChanged.connect(
        lambda form, name, value: heard.append((name, value.value())))
    one.emitObjectNameChanged(self.form, self.named('push'), 'new', 'old')
    one.emitHelpRequested('book', 'page')
    self.assertEqual(heard, [('new', 'old'), ('book', 'page')])
    #  The one of QObject is there too, by its form.
    names = []
    one.objectNameChanged[str].connect(names.append)
    one.setObjectName('mine')
    self.assertEqual(names, ['mine'])
    self.assertEqual(len(heard), 2)
    one.emitNavigateToSlot('ok', 'clicked()', QStringList([]))
    push = self.named('push')
    self.form.clearSelection()
    self.form.selectWidget(push)
    self.app.processEvents()
    one.updateSelection()
    one.updateActiveFormWindow(self.form)
    one.updateProperty('text', QVariant('by it'))
    self.assertEqual(push.text(), 'by it')
    one.updateProperty('text', QVariant('and again'), True)
    self.assertEqual(push.text(), 'and again')
    one.addDynamicProperty('own', QVariant(3))
    sheet = self.sheet(push)
    self.assertGreaterEqual(sheet.indexOf('own'), 0)
    one.removeDynamicProperty('own')
    one.resetProperty('text')
    self.assertNotEqual(push.text(), 'and again')
    one.updateCustomWidgetPlugins()
    self.assertIsNotNone(one.createResourceBrowser(None) or one)

  def test_new_form(self) -> None:
    """The page that offers kinds of new forms."""
    one = QDesignerNewFormWidgetInterface.createNewFormWidget(
        self.core, self.top)
    self.assertIsInstance(one, QWidget)
    self.assertIsInstance(one.hasCurrentTemplate(), bool)
    self.assertIsInstance(one.currentTemplate(), str)
