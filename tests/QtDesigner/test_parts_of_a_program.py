"""
TestPartsOfAProgram writes the parts of Qt Designer that a plugin or a
program with an editor of its own writes: each is made, asked through C++ and
answers what the program wrote. By hand: these classes leave all to be
written, so Charon can make none, and of most of them Qt hands out no object.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import Any, List, Tuple

from worktoy.work_test import BaseTest

from cutienator.QtCore import QObject, QPoint, QString, QVariant
from cutienator.QtDesigner import DomUI, DomWidget
from cutienator.QtDesigner import QAbstractExtensionFactory
from cutienator.QtDesigner import QAbstractExtensionManager
from cutienator.QtDesigner import QDesignerActionEditorInterface
from cutienator.QtDesigner import QDesignerContainerExtension
from cutienator.QtDesigner import QDesignerDnDItemInterface
from cutienator.QtDesigner import QDesignerDynamicPropertySheetExtension
from cutienator.QtDesigner import QDesignerExtraInfoExtension
from cutienator.QtDesigner import QDesignerFormEditorInterface
from cutienator.QtDesigner import QDesignerFormEditorPluginInterface
from cutienator.QtDesigner import QDesignerFormWindowCursorInterface
from cutienator.QtDesigner import QDesignerFormWindowInterface
from cutienator.QtDesigner import QDesignerFormWindowManagerInterface
from cutienator.QtDesigner import QDesignerFormWindowToolInterface
from cutienator.QtDesigner import QDesignerIntegration
from cutienator.QtDesigner import QDesignerIntegrationInterface
from cutienator.QtDesigner import QDesignerLanguageExtension
from cutienator.QtDesigner import QDesignerMemberSheetExtension
from cutienator.QtDesigner import QDesignerMetaDataBaseInterface
from cutienator.QtDesigner import QDesignerMetaDataBaseItemInterface
from cutienator.QtDesigner import QDesignerNewFormWidgetInterface
from cutienator.QtDesigner import QDesignerObjectInspectorInterface
from cutienator.QtDesigner import QDesignerOptionsPageInterface
from cutienator.QtDesigner import QDesignerPromotionInterface
from cutienator.QtDesigner import QDesignerPropertyEditorInterface
from cutienator.QtDesigner import QDesignerPropertySheetExtension
from cutienator.QtDesigner import QDesignerResourceBrowserInterface
from cutienator.QtDesigner import QDesignerSettingsInterface
from cutienator.QtDesigner import QDesignerTaskMenuExtension
from cutienator.QtDesigner import QDesignerWidgetBoxInterface
from cutienator.QtDesigner import QDesignerWidgetFactoryInterface
from cutienator.QtDesigner import QExtensionManager
from cutienator.QtGui import QAction, QIcon, QPixmap
from cutienator.QtWidgets import QApplication, QDialog, QHBoxLayout, QLabel
from cutienator.QtWidgets import QWidget
from cutienator.occult import Rituals

from tests.called_by_name import asQts, written

DROP = QDesignerDnDItemInterface.DropType


class TestPartsOfAProgram(BaseTest):
  """The interfaces and extensions of QtDesigner and QtUiPlugin."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def assertAsked(self, base: type, one: Any,
                  asked: List[Tuple[str, Tuple[Any, ...], Any]]) -> None:
    """Asks an object of a program each function of its class of Qt, through
    C++, and asserts that the program was given the arguments and that its
    answer came back."""
    for name, args, answer in asked:
      with self.subTest(base=base.__name__, name=name):
        del one.heard[:]
        with asQts(one):
          given = getattr(base, name)(one, *args)
        self.assertEqual(one.heard, [(name, args)])
        if isinstance(answer, (list, tuple)):
          given = type(answer)(given)
        self.assertEqual(given, answer)

  def test_language(self) -> None:
    """A language Qt Designer writes its forms for."""
    base, parent, box = QDesignerLanguageExtension, QWidget(), QDialog()
    browser = written(QDesignerResourceBrowserInterface)()
    core = QDesignerFormEditorInterface()
    one = written(
        base, name='Hay', isLanguageResource=lambda path: path == 'a.hay',
        classNameOf=lambda which: which.objectName(),
        signalMatchesSlot=lambda signal, slot: signal[:2] == slot[:2],
        widgetBoxContents='<widgetbox/>', uiExtension='hay',
        createFormWindowSettingsDialog=box, createResourceBrowser=browser,
        createPromotionDialog=box)()
    parent.setObjectName('needle')
    self.assertAsked(base, one, [
        ('name', (), 'Hay'), ('uiExtension', (), 'hay'),
        ('isLanguageResource', ('a.hay',), True),
        ('isLanguageResource', ('a.png',), False),
        ('classNameOf', (parent,), 'needle'),
        ('signalMatchesSlot', ('a()', 'a()'), True),
        ('signalMatchesSlot', ('a()', 'b()'), False),
        ('widgetBoxContents', (), '<widgetbox/>'),
        ('createFormWindowSettingsDialog', (None, parent), box),
        ('createResourceBrowser', (parent,), browser),
        ('createPromotionDialog', (core, parent), box)])
    said = QString('straw')
    with asQts(one):
      self.assertIs(base.createPromotionDialog(
          one, core, 'QLabel', said, parent), box)
    name, args = one.heard[-1]
    self.assertEqual((args[0], args[1], args[3]), (core, 'QLabel', parent))
    self.assertEqual(str(args[2]), 'straw')

  def test_dragged_item(self) -> None:
    """What is pulled into a form."""
    base, parts = QDesignerDnDItemInterface, [QWidget() for _ in range(3)]
    one = written(base, widget=parts[0], decoration=parts[1],
                  source=parts[2], hotSpot=QPoint(3, 4),
                  type=DROP.CopyDrop)()
    self.assertAsked(base, one, [
        ('widget', (), parts[0]), ('decoration', (), parts[1]),
        ('source', (), parts[2]), ('hotSpot', (), QPoint(3, 4)),
        ('type', (), DROP.CopyDrop)])

  def test_more_of_a_widget(self) -> None:
    """What a widget writes into the file of its form."""
    base, widget = QDesignerExtraInfoExtension, QWidget()
    core, form, part = QDesignerFormEditorInterface(), DomUI(), DomWidget()
    one = written(
        base, core=core, widget=widget, saveUiExtraInfo=True,
        loadUiExtraInfo=False, saveWidgetExtraInfo=True,
        loadWidgetExtraInfo=False)()
    self.assertAsked(base, one, [
        ('core', (), core), ('widget', (), widget),
        ('saveUiExtraInfo', (form,), True),
        ('loadUiExtraInfo', (form,), False),
        ('saveWidgetExtraInfo', (part,), True),
        ('loadWidgetExtraInfo', (part,), False)])
    self.assertEqual(one.workingDirectory(), '')
    for folder in ('hay', 'straw'):
      one.setWorkingDirectory(folder)
      self.assertEqual(one.workingDirectory(), folder)

  def test_plugin(self) -> None:
    """What Qt Designer starts, once, with itself."""
    base, action = QDesignerFormEditorPluginInterface, QAction('hay')
    core = QDesignerFormEditorInterface()
    one = written(base, isInitialized=True, action=action, core=core)()
    self.assertAsked(base, one, [
        ('initialize', (core,), None), ('isInitialized', (), True),
        ('action', (), action), ('core', (), core)])

  def test_custom_widgets(self) -> None:
    """A widget of a plugin, and a collection of them."""
    if 'QtUiPlugin' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtUiPlugin is not installed')
    from cutienator import QtUiPlugin
    base = QtUiPlugin.QDesignerCustomWidgetInterface
    parent = QWidget()
    core, picture = QDesignerFormEditorInterface(), QPixmap(8, 8)
    picture.fill()
    widget = QLabel('hay', parent)
    one = written(
        base, name='Hay', group='Straws', toolTip='a hint',
        whatsThis='a word', includeFile='hay.h', isContainer=True,
        icon=lambda: QIcon(picture), createWidget=widget)()
    self.assertAsked(base, one, [
        ('name', (), 'Hay'), ('group', (), 'Straws'),
        ('toolTip', (), 'a hint'), ('whatsThis', (), 'a word'),
        ('includeFile', (), 'hay.h'), ('isContainer', (), True),
        ('createWidget', (parent,), widget)])
    with asQts(one):
      self.assertEqual([size.width() for size in
                        base.icon(one).availableSizes()], [8])
    #  What it leaves to Qt has an answer already.
    names = ('isInitialized', 'initialize', 'codeTemplate', 'domXml')
    hands = {name: lambda *args, ask=name: getattr(base, ask)(two, *args)
             for name in names}
    two = written(base, name='Hay', **hands)()
    for isAsked in (False, True):
      each = one if isAsked else two
      with asQts(one):
        given = [getattr(base, name)(one, *args) if isAsked
                 else getattr(two, name)(*args) for name, args in (
            ('isInitialized', ()), ('initialize', (core,)),
            ('codeTemplate', ()), ('domXml', ()))]
      self.assertEqual(given[:3], [False, None, ''])
      self.assertIn('class="Hay"', given[3])
      self.assertIn('name="hay"', given[3])
      self.assertIn(('name', ()), each.heard)
    self.assertLessEqual({*names}, {name for name, _ in two.heard})
    many = QtUiPlugin.QDesignerCustomWidgetCollectionInterface
    all = written(many, customWidgets=lambda: [one, two])()
    self.assertAsked(many, all, [('customWidgets', (), [one, two])])

  def test_menus_and_extensions(self) -> None:
    """What a widget offers in its menu, and who gives extensions."""
    base, actions = QDesignerTaskMenuExtension, [QAction('a'), QAction('b')]
    one = written(base, taskActions=lambda: actions)()
    self.assertAsked(base, one, [('taskActions', (), actions)])
    self.assertIsNone(one.preferredEditAction())
    two = written(base, taskActions=lambda: actions,
                  preferredEditAction=actions[1])()
    self.assertAsked(base, two, [('preferredEditAction', (), actions[1])])
    maker, target, given = QAbstractExtensionFactory, QObject(), QObject()
    factory = written(maker, extension=lambda which, name: (
        given if name == 'hay' else None))()
    self.assertAsked(maker, factory, [
        ('extension', (target, 'hay'), given),
        ('extension', (target, 'straw'), None)])
    #  One that manages them, of Qt and of the program.
    manager = QExtensionManager()
    manager.registerExtensions(factory, 'hay')
    self.assertIs(manager.extension(target, 'hay'), given)
    self.assertIsNone(manager.extension(target, 'straw'))
    manager.unregisterExtensions(factory, 'hay')
    self.assertIsNone(manager.extension(target, 'hay'))
    many = QAbstractExtensionManager
    own = written(many, extension=given)()
    self.assertAsked(many, own, [
        ('registerExtensions', (factory, 'hay'), None),
        ('unregisterExtensions', (factory, 'hay'), None),
        ('extension', (target, 'hay'), given)])

  def test_told_to_the_editor(self) -> None:
    """An editor of a program has the parts it was given, and each knows
    where it belongs."""
    core = QDesignerFormEditorInterface()
    for base, tell, ask in (
        (QDesignerFormWindowManagerInterface, 'setFormManager',
         'formWindowManager'),
        (QDesignerMetaDataBaseInterface, 'setMetaDataBase', 'metaDataBase'),
        (QDesignerWidgetFactoryInterface, 'setWidgetFactory',
         'widgetFactory'),
        (QDesignerPromotionInterface, 'setPromotion', 'promotion'),
        (QDesignerSettingsInterface, 'setSettingsManager',
         'settingsManager')):
      with self.subTest(base=base.__name__):
        one = written(base)()
        self.assertIsNone(getattr(core, ask)())
        getattr(core, tell)(one)
        self.assertIs(getattr(core, ask)(), one)
        self.keep = [*getattr(self, 'keep', []), one]
    base = QDesignerIntegrationInterface
    one = written(base, headerSuffix='.hay')(core)
    self.assertIs(core.integration(), one)
    self.assertIs(one.core(), core)
    self.assertAsked(base, one, [('headerSuffix', (), '.hay')])

  def test_widgets_of_an_editor(self) -> None:
    """The parts that are widgets lie in the one they are given."""
    parent, flags = QWidget(), QWidget().windowFlags()
    core = QDesignerFormEditorInterface()
    for base, name, args, answer in (
        (QDesignerActionEditorInterface, 'core', (), core),
        (QDesignerObjectInspectorInterface, 'core', (), core),
        (QDesignerPropertyEditorInterface, 'currentPropertyName', (), 'hay'),
        (QDesignerWidgetBoxInterface, 'categoryCount', (), 7),
        (QDesignerResourceBrowserInterface, 'currentPath', (), 'a/b'),
        (QDesignerNewFormWidgetInterface, 'hasCurrentTemplate', (), True)):
      with self.subTest(base=base.__name__):
        kind = written(base, **{name: answer})
        one = kind(parent)
        self.assertIs(one.parentWidget(), parent)
        self.assertTrue(one.inherits(base.__name__))
        self.assertAsked(base, one, [(name, args, answer)])
        if base not in (QDesignerResourceBrowserInterface,
                        QDesignerNewFormWidgetInterface):
          two = kind(None, flags)
          self.assertTrue(two.isWindow())
    del flags

  def test_a_browser_of_resources(self) -> None:
    """It is told where to go, and tells where it is."""
    base, heard = QDesignerResourceBrowserInterface, []
    one = written(base, setCurrentPath=lambda path: (
        one.currentPathChanged.emit(path)))()
    one.currentPathChanged.connect(lambda path: heard.append(('at', path)))
    one.pathActivated.connect(lambda path: heard.append(('open', path)))
    self.assertAsked(base, one, [('setCurrentPath', ('a/b.png',), None)])
    one.pathActivated.emit('c.png')
    self.assertEqual(heard, [('at', 'a/b.png'), ('open', 'c.png')])

  def test_the_rest(self) -> None:
    """One question to each of the others, and its answer."""
    widget, layout, value = QWidget(), QHBoxLayout(), QVariant(5)
    part, action = QObject(), QAction('hay')
    for base, asked in (
        (QDesignerContainerExtension, [
            ('count', (), 3), ('widget', (1,), widget),
            ('addWidget', (widget,), None)]),
        (QDesignerDynamicPropertySheetExtension, [
            ('canAddDynamicProperty', ('hay',), True),
            ('addDynamicProperty', ('hay', value), 4)]),
        (QDesignerFormWindowCursorInterface, [
            ('widgetCount', (), 9), ('selectedWidget', (2,), widget)]),
        (QDesignerMemberSheetExtension, [
            ('memberName', (1,), 'clicked'), ('isSignal', (1,), True),
            ('indexOf', ('clicked()',), 1)]),
        (QDesignerMetaDataBaseItemInterface, [
            ('name', (), 'hay'), ('tabOrder', (), [widget]),
            ('setEnabled', (True,), None)]),
        (QDesignerOptionsPageInterface, [
            ('name', (), 'Page'), ('createPage', (widget,), widget),
            ('apply', (), None)]),
        (QDesignerPropertySheetExtension, [
            ('propertyName', (2,), 'text'), ('setChanged', (2, True), None),
            ('indexOf', ('text',), 2)]),
        (QDesignerSettingsInterface, [
            ('contains', ('hay',), True), ('beginGroup', ('hay',), None)]),
        (QDesignerWidgetFactoryInterface, [
            ('createLayout', (widget, None, 1), layout),
            ('createWidget', ('QLabel', widget), widget)]),
        (QDesignerMetaDataBaseInterface, [
            ('add', (part,), None), ('objects', (), [part])]),
        (QDesignerFormWindowManagerInterface, [
            ('formWindowCount', (), 2)]),
        (QDesignerFormWindowToolInterface, [('action', (), action)])):
      answers = {name: answer for name, _, answer in asked
                 if answer is not None}
      one = written(base, **answers)()
      self.assertAsked(base, one, asked)

  def test_signals(self) -> None:
    """Each signal of a part of a program, with what comes along."""
    form = written(QDesignerFormWindowInterface)()
    core = QDesignerFormEditorInterface()
    widget, part, value = QWidget(), QObject(), QVariant(5)
    feature = QDesignerFormWindowInterface.FeatureFlag.GridFeature
    for base, one, told in (
        (QDesignerFormWindowInterface, form, (
            ('mainContainerChanged', (widget,)), ('toolChanged', (3,)),
            ('fileNameChanged', ('hay.ui',)), ('featureChanged', (feature,)),
            ('selectionChanged', ()), ('geometryChanged', ()),
            ('resourceFilesChanged', ()), ('widgetManaged', (widget,)),
            ('widgetUnmanaged', (widget,)), ('activated', (widget,)),
            ('aboutToUnmanageWidget', (widget,)), ('changed', ()),
            ('widgetRemoved', (widget,)), ('objectRemoved', (part,)))),
        (QDesignerFormWindowManagerInterface, None, tuple(
            (name, (form,)) for name in (
                'formWindowAdded', 'formWindowRemoved',
                'activeFormWindowChanged', 'formWindowSettingsChanged'))),
        (QDesignerIntegrationInterface, written(
            QDesignerIntegrationInterface)(core), (
                ('propertyChanged', (form, 'text', value)),
                ('objectNameChanged', (form, part, 'new', 'old')))),
        (QDesignerNewFormWidgetInterface, None, (
            ('templateActivated', ()), ('currentTemplateChanged', (True,)))),
        (QDesignerMetaDataBaseInterface, None, (('changed', ()),))):
      one, heard = one or written(base)(), []
      for name, args in told:
        with self.subTest(base=base.__name__, name=name):
          del heard[:]
          getattr(one, name).connect(lambda *given: heard.append(given))
          getattr(one, name).emit(*args)
          self.assertEqual(heard, [args])

  def test_integration_that_is_told(self) -> None:
    """A form that is set up tells the integration what is chosen."""
    base, form = QDesignerIntegration, written(
        QDesignerFormWindowInterface)()
    kind = written(
        base, updateSelection=None,
        setupFormWindow=lambda which: base.setupFormWindow(one, which))
    one = kind(QDesignerFormEditorInterface())
    form.selectionChanged.emit()
    self.assertEqual(one.heard, [])
    one.setupFormWindow(form)
    form.selectionChanged.emit()
    self.assertEqual(one.heard[0], ('setupFormWindow', (form,)))
    #  Qt 6.12 connects it twice, in abstractintegration.cpp.
    self.assertEqual({*one.heard[1:]}, {('updateSelection', ())})

  def test_dom_of_a_tool(self) -> None:
    """What a tool of a form reads and writes in the file: Qt leaves both to
    the tool, and changes nothing."""
    base, form, widget = QDesignerFormWindowToolInterface, DomUI(), QWidget()
    plain = written(base)()
    one = written(
        base, loadFromDom=lambda *args: base.loadFromDom(one, *args),
        saveToDom=lambda *args: base.saveToDom(one, *args))()
    for name in ('loadFromDom', 'saveToDom'):
      with self.subTest(name=name):
        getattr(one, name)(form, widget)
        self.assertEqual(one.heard[-1], (name, (form, widget)))
        with asQts(plain):
          getattr(base, name)(plain, form, widget)
        self.assertIsNone(form.elementWidget())
