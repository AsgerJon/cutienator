"""
TestToldByADesigner listens to Qt Designer itself, hands it parts of a
program, and asks the integration a plugin meets there, one that Qt made. By
hand: Qt alone makes these objects. The designer is that of TestRealDesigner:
a second one in a program ends it, in C++ too.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
from typing import Any, Callable, List

from cutienator.QtCore import QEvent, QObject, QPoint, QPointF
from cutienator.QtCore import QString, Qt, QTimer, QVariant
from cutienator.QtDesigner import DomUI, DomWidget, qt_extension
from cutienator.QtDesigner import QAbstractExtensionFactory
from cutienator.QtDesigner import QDesignerDnDItemInterface
from cutienator.QtDesigner import QDesignerFormWindowInterface
from cutienator.QtDesigner import QDesignerFormWindowManagerInterface
from cutienator.QtDesigner import QDesignerFormWindowToolInterface
from cutienator.QtDesigner import QDesignerIntegration
from cutienator.QtDesigner import QDesignerIntegrationInterface
from cutienator.QtDesigner import QDesignerLayoutDecorationExtension
from cutienator.QtDesigner import QDesignerNewFormWidgetInterface
from cutienator.QtDesigner import QDesignerPromotionInterface
from cutienator.QtDesigner import QDesignerPropertySheetExtension
from cutienator.QtDesigner import QDesignerWidgetBoxInterface
from cutienator.QtDesigner import QDesignerWidgetDataBaseItemInterface
from cutienator.QtGui import QAction, QDrag, QIcon, QMouseEvent
from cutienator.QtWidgets import QApplication, QDialog, QHBoxLayout
from cutienator.QtWidgets import QLineEdit, QTreeWidget, QWidget

from tests.called_by_name import written
from tests.in_folder import InFolder
from tests.kept_test import KeptTest
from tests.QtDesigner import test_real_designer as real

GRID = """<ui version="4.0"><class>Form</class>
<widget class="QWidget" name="Form"><layout class="QGridLayout" name="grid">
<item row="0" column="0"><widget class="QPushButton" name="one"/></item>
<item row="1" column="1"><widget class="QPushButton" name="two"/></item>
</layout></widget></ui>"""
WATCH = QDesignerIntegrationInterface.ResourceFileWatcherBehaviour


class TestToldByADesigner(InFolder, KeptTest):
  """The signals, the parts and the integration of Qt Designer."""

  @classmethod
  def setUpClass(cls) -> None:
    """Takes the designer there is, or has it made."""
    super().setUpClass()
    cls.held = held = real.TestRealDesigner
    if getattr(held, 'core', None) is None:
      held.setUpClass()
    cls.app, cls.core, cls.manager = held.app, held.core, held.manager
    cls.properties = held.properties
    #  The program's own steps aside for one that C++ makes, as the one in
    #  Qt Designer is. It is as long there as the designer.
    create = getattr(held.parts, (
        '_ZN20QDesignerIntegrationC1EP28QDesignerFormEditorInterface'
        'P7QObject'))
    create.restype, create.argtypes = None, [ctypes.c_void_p] * 3
    cls.room = ctypes.create_string_buffer(256)
    where = ctypes.addressof(cls.room)
    create(where, int(cls.core.uglySide.getAddress()), None)
    cls.made = QDesignerIntegration._cuteAt(where)

  @classmethod
  def tearDownClass(cls) -> None:
    """The one of the program is back."""
    cls.core.setIntegration(cls.held.integration)
    super().tearDownClass()

  def setUp(self) -> None:
    """A form that is open."""
    super().setUp()
    self.form = self.manager.createFormWindow()
    self.assertTrue(self.form.setContents(real.FORM))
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
    return real.TestRealDesigner.named(self, name)

  def sheet(self, one: Any, kind: type) -> Any:
    """Gives an extension of an object."""
    return qt_extension(kind, self.core.extensionManager(), one)

  def answer(self, act: Callable[[QDialog], Any]) -> None:
    """Has a timer hand the dialog that is open then to a function."""
    QTimer.singleShot(0, lambda: act(QApplication.activeModalWidget()))

  def test_integration_of_qt(self) -> None:
    """What a plugin asks and tells the one of Qt Designer."""
    one = self.made
    self.assertFalse(one.uglySide.isOurs())
    self.assertIs(self.core.integration(), one)
    push, label = self.named('push'), self.named('label')
    flags = QDesignerIntegrationInterface.FeatureFlag
    for base in (QDesignerIntegration, QDesignerIntegrationInterface):
      with self.subTest(base=base.__name__):
        heard = []  # type: List[Any]

        def note(form: Any, name: str, value: QVariant) -> None:
          """Notes what was changed."""
          heard.append((form, name, value.value()))

        one.propertyChanged.connect(note)
        for name, values in (
            ('HeaderSuffix', ('.hpp', '.h')),
            ('ResourceFileWatcherBehaviour', (
                WATCH.NoResourceFileWatcher,
                WATCH.ReloadResourceFileSilently)),
            ('Features', (flags.SlotNavigationFeature,
                          flags.DefaultFeature))):
          for value in values:
            getattr(base, 'set%s' % name)(one, value)
            self.assertEqual(getattr(
                base, name[0].lower() + name[1:])(one), value)
        for value in (False, True):
          base.setHeaderLowercase(one, value)
          self.assertEqual(base.isHeaderLowercase(one), value)
        self.assertIs(base.containerWindow(one, self.form),
                      self.form.window())
        self.assertIsNone(base.createResourceBrowser(one, None))
        self.form.clearSelection(False)
        self.form.selectWidget(push)
        for update in (
            lambda: base.updateSelection(one),
            lambda: base.updateActiveFormWindow(one, self.form)):
          self.properties.setObject(None)
          self.assertEqual(base.contextHelpId(one), '')
          update()
          self.assertIs(self.properties.object(), push)
          self.assertEqual(base.contextHelpId(one)[:11], 'QPushButton')
        base.updateProperty(one, 'text', QVariant('straw'))
        self.assertEqual(push.text(), 'straw')
        base.updateProperty(one, 'text', QVariant('needle'), False)
        self.assertEqual(push.text(), 'needle')
        self.assertEqual(heard, [
            (self.form, 'text', 'straw'), (self.form, 'text', 'needle')])
        base.resetProperty(one, 'text')
        self.assertNotEqual(push.text(), 'needle')
        base.addDynamicProperty(one, 'own', QVariant(3))
        sheet = self.sheet(push, QDesignerPropertySheetExtension)
        at = sheet.indexOf('own')
        self.assertEqual(sheet.property(at).value(), 3)
        self.assertTrue(sheet.isVisible(at))
        base.removeDynamicProperty(one, 'own')
        self.assertFalse(sheet.isVisible(at))
        count = self.core.widgetDataBase().count()
        base.updateCustomWidgetPlugins(one)
        self.assertEqual(self.core.widgetDataBase().count(), count)
        #  A form it is told of tells it what is chosen.
        base.setupFormWindow(one, self.form)
        self.form.clearSelection(False)
        self.form.selectWidget(label)
        self.form.emitSelectionChanged()
        self.until(lambda: self.properties.object() is label)
        #  Qt tells it of each form the manager makes; so one of a program,
        #  which nobody told it of before.
        other = written(QDesignerFormWindowInterface)()
        self.others = [*getattr(self, 'others', []), other]
        self.properties.setObject(None)
        other.selectionChanged.emit()
        self.assertIsNone(self.properties.object())
        base.setupFormWindow(one, other)
        other.selectionChanged.emit()
        self.assertIs(self.properties.object(), label)
        one.propertyChanged.disconnect(note)

  def test_told_of_names(self) -> None:
    """The integration tells that an object has another name."""
    one, heard, push = self.made, [], self.named('push')
    one.objectNameChanged.connect(lambda *args: heard.append(args))
    one.emitObjectNameChanged(self.form, push, 'new', 'old')
    self.assertEqual(heard, [(self.form, push, 'new', 'old')])
    self.properties.propertyChanged.connect(
        lambda name, value: heard.append((name, value.value())))
    self.form.clearSelection(False)
    self.form.selectWidget(push)
    self.made.updateSelection()
    self.properties.propertyChanged.emit('text', QVariant('needle'))
    self.assertEqual(heard[1:], [('text', 'needle')])

  def test_signals_of_a_form(self) -> None:
    """Each as its thing happens."""
    one, push, heard = self.form, self.named('push'), []

    def listen(name: str) -> None:
      """Notes a signal, and what comes with it."""
      getattr(one, name).connect(lambda *args: heard.append((name, *args)))

    for name in ('fileNameChanged', 'featureChanged', 'geometryChanged',
                 'resourceFilesChanged', 'widgetManaged', 'widgetUnmanaged',
                 'aboutToUnmanageWidget', 'activated', 'changed',
                 'selectionChanged'):
      listen(name)
    one.setFileName('hay.ui')
    self.assertEqual(heard, [('fileNameChanged', 'hay.ui')])
    del heard[:]
    feature = QDesignerFormWindowInterface.FeatureFlag.EditFeature
    one.setFeatures(feature)
    self.assertEqual(heard, [('featureChanged', feature)])
    one.setFeatures(QDesignerFormWindowInterface.FeatureFlag.DefaultFeature)
    del heard[:]
    self.write('some.qrc', b'<RCC><qresource prefix="/"/></RCC>')
    one.addResourceFile(os.path.abspath('some.qrc'))
    self.assertIn(('resourceFilesChanged',), heard)
    self.app.processEvents()
    del heard[:]
    #  Qt Designer has each form in a window, and asks that one as it is
    #  activated: a form shown by itself ends the program, in C++ too.
    window = QWidget()
    one.setParent(window)
    window.show()
    one.show()
    one.resize(one.width() + 7, one.height() + 5)
    self.until(lambda: ('geometryChanged',) in heard)
    one.setParent(None)
    window.close()
    one.cursor().setWidgetProperty(push, 'text', QVariant('needle'))
    self.assertIn(('changed',), heard)
    new = self.core.widgetFactory().createWidget('QLabel', one)
    self.core.metaDataBase().add(new)
    del heard[:]
    one.manageWidget(new)
    self.assertIn(('widgetManaged', new), heard)
    del heard[:]
    one.unmanageWidget(new)
    names = [each[0] for each in heard if each[0] != 'changed']
    self.assertEqual(names, ['aboutToUnmanageWidget', 'widgetUnmanaged'])
    self.assertIn(('widgetUnmanaged', new), heard)
    one.clearSelection()
    one.selectWidget(push)
    one.emitSelectionChanged()
    self.until(lambda: ('selectionChanged',) in heard)
    del heard[:]
    place, left = QPointF(5.0, 5.0), Qt.MouseButton.LeftButton
    self.app.sendEvent(push, QMouseEvent(
        QEvent.Type.MouseButtonDblClick, place, push.mapToGlobal(place),
        left, left, Qt.KeyboardModifier.NoModifier))
    self.assertIn(('activated', push), heard)
    #  Qt Designer opens a line for the text a moment later: a form that
    #  goes before that ends the program, in C++ too.
    self.until(lambda: one.findChildren(QLineEdit))

  def test_the_widget_of_a_form(self) -> None:
    """An empty form is given the widget all others lie in."""
    one, heard = self.manager.createFormWindow(), []
    self.assertIsNone(one.mainContainer())
    one.mainContainerChanged.connect(heard.append)
    other = self.core.widgetFactory().createWidget('QFrame', one)
    self.core.metaDataBase().add(other)
    one.setMainContainer(other)
    self.assertEqual(heard, [other])
    self.assertIs(one.mainContainer(), other)
    self.assertTrue(one.isManaged(other))
    self.manager.removeFormWindow(one)
    one.deleteLater()

  def test_what_is_deleted(self) -> None:
    """A widget that is taken out of a form, and what is no widget."""
    gone, push, part = [], self.named('push'), QObject()
    self.form.widgetRemoved.connect(lambda one: gone.append(('it', one)))
    self.form.objectRemoved.connect(lambda one: gone.append(('its', one)))
    self.form.clearSelection(False)
    self.form.selectWidget(push)
    self.form.emitSelectionChanged()
    delete = self.manager.actionDelete()
    self.until(delete.isEnabled)
    delete.trigger()
    self.assertEqual(gone, [('it', push)])
    self.assertFalse(self.form.isManaged(push))
    self.form.commandHistory().undo()
    self.assertTrue(self.form.isManaged(push))
    self.form.objectRemoved.emit(part)
    self.assertEqual(gone[1:], [('its', part)])

  def test_tool_of_a_program(self) -> None:
    """A tool of a program is one of the form, and hears that it is
    chosen."""
    one, heard, base = self.form, [], QDesignerFormWindowToolInterface
    tool = written(base, editor=QWidget(), action=QAction('hay'),
                   handleEvent=False)()
    one.toolChanged.connect(heard.append)
    count = one.toolCount()
    one.registerTool(tool)
    self.assertEqual(one.toolCount(), count + 1)
    self.assertIs(one.tool(count), tool)
    del tool.heard[:]
    one.setCurrentTool(count)
    self.assertEqual(heard, [count])
    self.assertIn(('activated', ()), tool.heard)
    self.assertEqual(one.currentTool(), count)
    one.setCurrentTool(0)
    self.assertEqual(heard, [count, 0])
    self.assertIn(('deactivated', ()), tool.heard)
    self.app.processEvents()

  def test_functions_of_a_layout(self) -> None:
    """The names of what gives the margin and the spacing."""
    self.form.setLayoutFunction('hay', 'straw')
    margin, spacing = QString(), QString()
    self.form.layoutFunction(margin, spacing)
    self.assertEqual((str(margin), str(spacing)), ('hay', 'straw'))

  def test_signals_of_the_manager(self) -> None:
    """It tells of forms that come, go, are chosen and set."""
    one, heard = self.manager, []
    actions = QDesignerFormWindowManagerInterface.Action
    for name in ('formWindowAdded', 'formWindowRemoved',
                 'activeFormWindowChanged', 'formWindowSettingsChanged'):
      getattr(one, name).connect(
          lambda form, name=name: heard.append((name, form)))
    other = one.createFormWindow()
    self.assertIn(('formWindowAdded', other), heard)
    one.setActiveFormWindow(other)
    self.assertIn(('activeFormWindowChanged', other), heard)
    one.setActiveFormWindow(self.form)
    del heard[:]
    one.removeFormWindow(other)
    self.assertIn(('formWindowRemoved', other), heard)
    other.deleteLater()
    del heard[:]

    def write(dialog: QDialog) -> None:
      """Writes who made the form."""
      line = dialog.findChild(QLineEdit, 'authorLineEdit')
      line.setText('needle')
      dialog.accept()

    self.form.setDirty(False)
    self.answer(write)
    one.action(actions.FormWindowSettingsDialogAction).trigger()
    self.assertEqual(self.form.author(), 'needle')
    self.assertEqual(heard, [('formWindowSettingsChanged', self.form)])

  def test_shown_as_it_will_be(self) -> None:
    """A form is shown alone, and the plugins are listed."""

    def tops() -> int:
      """How many windows are there to be seen."""
      return len([one for one in QApplication.topLevelWidgets()
                  if one.isVisible()])

    before, names = tops(), []
    self.manager.showPreview()
    self.assertEqual(tops(), before + 1)
    self.manager.closeAllPreviews()
    self.until(lambda: tops() == before)

    def note(dialog: QDialog) -> None:
      """Notes which it is, and ends it."""
      names.append(dialog.metaObject().className())
      dialog.reject()

    self.answer(note)
    self.manager.showPluginDialog()
    self.assertEqual(names, ['qdesigner_internal::PluginDialog'])

  def item(self, name: str) -> QDesignerDnDItemInterface:
    """Gives something of a program that is pulled about: a button."""
    form, top, part = DomUI(), DomWidget(), DomWidget()
    part.setAttributeClass('QPushButton')
    part.setAttributeName(name)
    top.setElementWidget([part])
    form.setElementWidget(top)
    widget, base = QWidget(), QDesignerDnDItemInterface
    widget.setObjectName(name)
    out = written(
        base, widget=widget, decoration=widget, source=None,
        hotSpot=QPoint(1, 1), type=base.DropType.CopyDrop, domUi=form)()
    self.parts = [form, top, part, widget, out]
    return out

  def test_dropped_into_the_box(self) -> None:
    """What is let go over the box of widgets is one of the box."""
    box, name = self.held.box, 'needle in the hay'
    kinds = QDesignerWidgetBoxInterface.Category.Type

    def scratch() -> List[str]:
      """Gives the names of what was put there."""
      return [box.widget(at, each).name()
              for at in range(box.categoryCount())
              if box.category(at).type() == kinds.Scratchpad
              for each in range(box.widgetCount(at))]

    before, file = scratch(), box.fileName()
    box.setFileName(os.path.abspath('box.xml'))
    self.addCleanup(box.setFileName, file)
    self.assertNotIn(name, before)
    box.dropWidgets([self.item(name)], QPoint(1, 1))
    self.assertEqual(scratch(), before + [name])
    self.app.processEvents()

  def test_pulled(self) -> None:
    """What the manager is given is pulled, until that is ended."""
    one, seen = self.item('needle'), []

    def end() -> None:
      """Lets go of it over nothing."""
      seen.append('ended')
      QDrag.cancel()

    QTimer.singleShot(50, end)
    self.manager.dragItems([one])
    #  Without a screen nothing is pulled, and it is back at once.
    self.until(lambda: seen)
    self.assertIn(('decoration', ()), one.heard)

  def test_books(self) -> None:
    """A class of a program in the book of classes, an object in that of
    the objects."""
    book, base = self.core.widgetDataBase(), (
        QDesignerWidgetDataBaseItemInterface)
    count = book.count()
    no = {name: False for name in (
        'isCompat', 'isContainer', 'isCustom', 'isPromoted')}
    no.update({name: '' for name in (
        'includeFile', 'group', 'pluginPath', 'toolTip', 'whatsThis')})
    one, two = (written(base, name=name, extends='QWidget', icon=QIcon(),
                        defaultPropertyValues=lambda: [], **no)()
                for name in ('Hay', 'Straw'))
    type(self).items = [one, two]
    book.append(one)
    self.assertEqual(book.count(), count + 1)
    self.assertIs(book.item(count), one)
    self.assertEqual(book.indexOfClassName('Hay'), count)
    book.insert(count, two)
    self.assertEqual([book.indexOfClassName(name) for name in (
        'Straw', 'Hay')], [count, count + 1])
    self.assertEqual(book.indexOf(one), count + 1)
    objects, heard = self.core.metaDataBase(), []
    objects.changed.connect(lambda: heard.append(1))
    part = QObject()
    objects.add(part)
    self.assertEqual(len(heard), 1)
    self.assertIsNotNone(objects.item(part))
    objects.remove(part)
    self.assertEqual(len(heard), 2)

  def test_made_by_the_factory(self) -> None:
    """A layout for a widget of the form, known to the book of objects."""
    factory, book = self.core.widgetFactory(), self.core.metaDataBase()
    widget = factory.createWidget('QWidget', self.form.mainContainer())
    book.add(widget)
    self.form.manageWidget(widget)
    #  'LayoutInfo::HBox' of qdesigner's own layoutinfo_p.h.
    layout = factory.createLayout(widget, None, 3)
    self.assertIsInstance(layout, QHBoxLayout)
    self.assertIs(widget.layout(), layout)
    self.assertIsNotNone(book.item(layout))

  def test_cells(self) -> None:
    """Rows and columns that are put in, and taken out as nothing is in
    them."""
    self.assertTrue(self.form.setContents(GRID))
    one = self.sheet(
        self.form.mainContainer(), QDesignerLayoutDecorationExtension)

    def cells() -> List[Any]:
      """Where the two are: column and row."""
      return [one.itemInfo(one.indexOf(self.named(name))).topLeft()
              for name in ('one', 'two')]

    self.assertEqual(cells(), [QPoint(0, 0), QPoint(1, 1)])
    one.insertRow(1)
    self.assertEqual(cells(), [QPoint(0, 0), QPoint(1, 2)])
    one.insertColumn(0)
    self.assertEqual(cells(), [QPoint(1, 0), QPoint(2, 2)])
    one.simplify()
    self.assertEqual(cells(), [QPoint(0, 0), QPoint(1, 1)])

  def test_new_forms(self) -> None:
    """The page of new forms tells what is chosen."""
    one = QDesignerNewFormWidgetInterface.createNewFormWidget(self.core)
    chosen, taken = [], []
    one.currentTemplateChanged.connect(chosen.append)
    one.templateActivated.connect(lambda: taken.append(1))
    tree = one.findChildren(QTreeWidget)[0]
    group = [tree.topLevelItem(at) for at in range(tree.topLevelItemCount())
             if tree.topLevelItem(at).childCount()][0]
    for at in (1, 0):
      tree.setCurrentItem(group.child(at))
      self.assertEqual(chosen[-1], True)
      self.assertTrue(one.hasCurrentTemplate())
    count = len(chosen)
    #  The line over the forms is none.
    tree.setCurrentItem(group)
    self.assertEqual(len(chosen), count)
    tree.itemActivated.emit(group.child(0), 0)
    self.assertEqual(taken, [1])
    self.assertIn('<ui', one.currentTemplate())

  def test_extensions(self) -> None:
    """The one Qt has that manages them takes a factory of a program."""
    manager, part, given = self.core.extensionManager(), QObject(), QObject()
    self.assertFalse(manager.uglySide.isOurs())
    factory = written(QAbstractExtensionFactory, extension=given)()
    self.assertIsNone(manager.extension(part, 'hay'))
    manager.registerExtensions(factory, 'hay')
    self.assertIs(manager.extension(part, 'hay'), given)
    self.assertEqual(factory.heard, [('extension', (part, 'hay'))])
    manager.unregisterExtensions(factory, 'hay')
    self.assertIsNone(manager.extension(part, 'hay'))

  def test_copies(self) -> None:
    """Of what is in the lists of the box and of the promoted."""
    kind = QDesignerWidgetBoxInterface.Category
    one = kind('Hay', kind.Type.Scratchpad)
    two = kind(one)
    self.assertEqual((two.name(), two.type()), ('Hay', kind.Type.Scratchpad))
    two.setName('Straw')
    self.assertEqual(one.name(), 'Hay')
    promoted = QDesignerPromotionInterface.PromotedClass
    first, book = promoted(), self.core.widgetDataBase()
    first.baseItem = book.item(0)
    second = promoted(first)
    self.assertIs(second.baseItem, book.item(0))
