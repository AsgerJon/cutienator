"""
TestLedgerFormBuilderDom tests the functions of QAbstractFormBuilder and
QFormBuilder that give or take a Dom class of Qt Designer, written by hand
on 2026-12-21: a class of a program writes them anew and Qt calls them as
'load' and 'save' read and write a form. Each Dom object Qt hands such a
function is lent for that call alone, and raises RuntimeError after it;
each one a function gives back is Qt's from then on. Qt's three
'createDom' of an item of a layout, a layout and a spacer each reach the
function written for its class. What Qt would mishandle is refused before
Qt: None where Qt reads without looking, an object Qt lent, the same one
twice. The protected helpers read and write the elements of a form.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import types
import unittest
from typing import Any, Dict, List

from worktoy.work_test import BaseTest

_FORM = """<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>Form</class>
 <widget class="QWidget" name="Form">
  <property name="windowTitle">
   <string>Cute form</string>
  </property>
  <layout class="QVBoxLayout" name="verticalLayout">
   <item>
    <widget class="QPushButton" name="pushButton">
     <property name="text">
      <string>Press</string>
     </property>
    </widget>
   </item>
  </layout>
 </widget>
 <resources/>
 <connections/>
</ui>
"""

NoneType = type(None)


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication when
  none is made yet."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


def _load(builder: Any) -> Any:
  """The window 'builder' makes of the form above."""
  from cutienator.QtCore import QBuffer, QIODevice
  device = QBuffer()
  device.setData(_FORM.encode('utf-8'))
  device.open(QIODevice.OpenModeFlag.ReadOnly)
  return builder.load(device)


def _save(builder: Any, window: Any) -> str:
  """What 'builder' writes of 'window', as text."""
  from cutienator.QtCore import QBuffer, QIODevice
  device = QBuffer()
  device.open(QIODevice.OpenModeFlag.WriteOnly)
  builder.save(device, window)
  device.close()
  return bytes(device.data()).decode('utf-8')


def _builders() -> Any:
  """The classes of the tests built on QFormBuilder, made once Qt is
  there, as their signatures name cute classes."""
  from worktoy.dispatch import overload
  from cutienator.QtCore import QObject
  from cutienator.QtDesigner import DomLayout, DomProperty, DomWidget
  from cutienator.QtDesigner import QFormBuilder
  from cutienator.QtWidgets import QLayout, QLayoutItem, QSpacerItem
  from cutienator.QtWidgets import QWidget

  class Loading(QFormBuilder):
    """Notes each DomWidget and list of DomProperty Qt lends it, and
    gives its own margin and spacing of each layout."""

    @overload(DomWidget, QWidget)
    @overload(DomWidget, NoneType)
    def create(self, ui_widget: Any, parentWidget: Any) -> Any:
      self.kept.append(ui_widget)
      self.seen.append(ui_widget.attributeName())
      self.keptInside.extend(ui_widget.elementProperty())
      return super().create(ui_widget, parentWidget)

    @overload(QObject, list)
    def applyProperties(self, o: Any, properties: List[Any]) -> None:
      self.lists.append(properties)
      self.named.extend(one.attributeName() for one in properties)
      super().applyProperties(o, properties)

    @overload(DomLayout, QObject)
    @overload(DomLayout, NoneType)
    def layoutInfo(self, layout: Any, parent: Any) -> Any:
      return 11, 5

  class Saving(QFormBuilder):
    """Renames each widget it writes, keeps the DomWidget it gives Qt,
    and leaves out the geometry of each widget."""

    @overload(QWidget, DomWidget, bool)
    @overload(QWidget, NoneType, bool)
    def createDom(self, widget: Any, ui_parentWidget: Any,
                  recursive: bool) -> Any:
      made = super().createDom(widget, ui_parentWidget, recursive)
      made.setAttributeName(made.attributeName() + 'Saved')
      self.kept.append(made)
      return made

    @overload(QObject)
    def computeProperties(self, obj: Any) -> Any:
      found = super().computeProperties(obj)
      return [one for one in found if one.attributeName() != 'geometry']

  class Items(QFormBuilder):
    """Writes 'createDom' for a layout, a spacer and an item of a
    layout, in that order, as Python's dispatch tries them so, noting the
    class of each item it is handed."""

    @overload(QLayout, DomLayout, DomWidget)
    @overload(QLayout, NoneType, DomWidget)
    @overload(QLayout, DomLayout, NoneType)
    @overload(QLayout, NoneType, NoneType)
    def createDom(self, layout: Any, ui_layout: Any,
                  ui_parentWidget: Any) -> Any:
      return super().createDom(layout, ui_layout, ui_parentWidget)

    @overload(QSpacerItem, DomLayout, DomWidget)
    @overload(QSpacerItem, NoneType, DomWidget)
    @overload(QSpacerItem, DomLayout, NoneType)
    @overload(QSpacerItem, NoneType, NoneType)
    def createDom(self, spacer: Any, ui_layout: Any,
                  ui_parentWidget: Any) -> Any:
      return super().createDom(spacer, ui_layout, ui_parentWidget)

    @overload(QLayoutItem, DomLayout, DomWidget)
    @overload(QLayoutItem, NoneType, DomWidget)
    @overload(QLayoutItem, DomLayout, NoneType)
    @overload(QLayoutItem, NoneType, NoneType)
    def createDom(self, item: Any, ui_layout: Any,
                  ui_parentWidget: Any) -> Any:
      self.handed.append(type(item).__name__)
      return super().createDom(item, ui_layout, ui_parentWidget)

  class Wrong(QFormBuilder):
    """Gives Qt from 'createDom' and 'computeProperties' what 'how'
    says."""

    @overload(QWidget, DomWidget, bool)
    @overload(QWidget, NoneType, bool)
    def createDom(self, widget: Any, ui_parentWidget: Any,
                  recursive: bool) -> Any:
      made = super().createDom(widget, ui_parentWidget, recursive)
      if self.how == 'none':
        return None
      if self.how == 'lent' and ui_parentWidget is not None:
        return ui_parentWidget
      if self.how == 'class':
        return DomLayout()
      return made

    @overload(QObject)
    def computeProperties(self, obj: Any) -> Any:
      found = super().computeProperties(obj)
      if self.how == 'twice' and found:
        return [found[0], found[0]]
      if self.how == 'none in list':
        return [*found, None]
      return found

  return Loading, Saving, Items, Wrong, DomProperty


def _writeEvery(base: type, written: Dict[str, Any]) -> type:
  """Gives a class of Python built on 'base' that writes every abstract
  method 'base' leaves open, each giving None, and the functions of
  'written' as they are."""
  missing = type.__getattribute__(base, '__missing_implementations__')
  names = {one.partition('(')[0] for one in missing}

  def body(space: Any) -> None:
    """Writes the functions into the body of the class."""
    for one in sorted(names - set(written)):

      def nothing(self: Any, *args: Any) -> None:
        """Gives None."""

      nothing.__name__ = one
      space[one] = nothing
    for one, function in written.items():
      space[one] = function

  return types.new_class('Built', (base,), exec_body=body)


def _made(cls: Any, **values: Any) -> Any:
  """An object of 'cls' with the attributes given."""
  made = cls()
  for name, value in values.items():
    setattr(made, name, value)
  return made


def _freeWindow() -> Any:
  """A window of a program holding a button in no layout: Qt asks
  'createDom' for it with the DomWidget of the window."""
  from cutienator.QtWidgets import QPushButton, QWidget
  window = QWidget()
  window.setObjectName('FreeWindow')
  button = QPushButton('Free', window)
  button.setObjectName('freeButton')
  return window, button


def _window() -> Any:
  """A window of a program: a QVBoxLayout holding a QHBoxLayout of the
  program, which holds a button, and a stretch Qt makes."""
  from cutienator.QtWidgets import QHBoxLayout, QPushButton, QVBoxLayout
  from cutienator.QtWidgets import QWidget
  window = QWidget()
  window.setObjectName('Window')
  outer = QVBoxLayout(window)
  inner = QHBoxLayout()
  inner.setObjectName('innerLayout')
  button = QPushButton('Inner')
  button.setObjectName('innerButton')
  inner.addWidget(button)
  outer.addLayout(inner)
  outer.addStretch()
  return window, inner, button


class TestLedgerFormBuilderDom(BaseTest):
  """The functions of the form builders giving or taking a Dom class."""

  @classmethod
  def setUpClass(cls) -> None:
    """The target file of QtDesigner, and the application."""
    from cutienator.occult import Rituals
    try:
      Rituals.getOpened('QtDesigner')
    except OSError as refusal:
      raise unittest.SkipTest(
          'the target file of QtDesigner does not open here: %s'
          % str(refusal)[:160])
    cls.app = _app()

  def test_load_lends_each_dom_object(self) -> None:
    """A 'create' of a program is handed the DomWidget of each widget
    of the form, and its 'applyProperties' the DomProperty of each as a
    list; Qt's own runs on, and what was kept of them raises
    RuntimeError after its call."""
    Loading = _builders()[0]
    builder = _made(
        Loading, kept=[], seen=[], keptInside=[], lists=[], named=[])
    window = _load(builder)
    self.assertEqual(builder.seen, ['Form', 'pushButton'])
    self.assertEqual(window.objectName(), 'Form')
    self.assertEqual(window.windowTitle(), 'Cute form')
    from cutienator.QtWidgets import QPushButton
    button = window.findChild(QPushButton, 'pushButton')
    self.assertEqual(button.text(), 'Press')
    self.assertIn('windowTitle', builder.named)
    self.assertIn('text', builder.named)
    for one in (*builder.kept, *builder.keptInside):
      with self.assertRaises(RuntimeError) as caught:
        one.attributeName()
      self.assertIn('for that call alone', str(caught.exception))
    for one in (item for listed in builder.lists for item in listed):
      with self.assertRaises(RuntimeError):
        one.attributeName()

  def test_numbers_given_back(self) -> None:
    """The margin and spacing a 'layoutInfo' of a program gives back are
    those of the layout Qt makes."""
    Loading = _builders()[0]
    builder = _made(
        Loading, kept=[], seen=[], keptInside=[], lists=[], named=[])
    window = _load(builder)
    layout = window.layout()
    self.assertEqual(layout.spacing(), 5)
    self.assertEqual(layout.contentsMargins().left(), 11)
    self.assertEqual(layout.contentsMargins().bottom(), 11)

  def test_save_takes_what_a_program_gives(self) -> None:
    """What a 'createDom' and a 'computeProperties' of a program give
    goes into the form Qt writes, and what was given raises
    RuntimeError after, as Qt holds it."""
    from cutienator.QtDesigner import QFormBuilder
    Saving = _builders()[1]
    window = _load(QFormBuilder())
    plain = _save(QFormBuilder(), window)
    self.assertIn('<property name="geometry">', plain)
    builder = _made(Saving, kept=[])
    written = _save(builder, window)
    self.assertIn('name="FormSaved"', written)
    self.assertIn('name="pushButtonSaved"', written)
    self.assertIn('<string>Cute form</string>', written)
    self.assertNotIn('<property name="geometry">', written)
    self.assertEqual(len(builder.kept), 2)
    for one in builder.kept:
      with self.assertRaises(RuntimeError) as caught:
        one.attributeName()
      self.assertIn('Qt holds this DomWidget now', str(caught.exception))

  def test_each_item_reaches_its_own_function(self) -> None:
    """Qt asks 'createDom' apart for each item of a layout, the layout of
    the program in it and the stretch, with no DomWidget of a parent
    below a window with none: the one written for a QLayoutItem
    is handed each item as no more than a QLayoutItem, and a builder
    writing 'createDom' for a QWidget alone writes them as Qt's own."""
    from cutienator.QtDesigner import QFormBuilder
    _, Saving, Items, _, _ = _builders()
    window, inner, button = _window()
    plain = _save(QFormBuilder(), window)
    builder = _made(Items, handed=[])
    written = _save(builder, window)
    self.assertEqual(builder.handed, ['QLayoutItem'] * 3)
    widgetsOnly = _save(_made(Saving, kept=[]), window)
    for text in (plain, written, widgetsOnly):
      self.assertIn('<layout class="QHBoxLayout" name="innerLayout">', text)
      self.assertIn('<spacer', text)
      self.assertIn('Inner', text)
    self.assertIn('name="innerButtonSaved"', widgetsOnly)
    self.assertEqual(inner.objectName(), 'innerLayout')
    self.assertEqual(button.text(), 'Inner')

  def test_refused_before_qt(self) -> None:
    """What Qt would mishandle is refused before it: None for the window
    'save' writes, a DomWidget Qt lent, one of another class, the same
    DomProperty twice or None among them, and the window left out where
    QFormBuilder connects a form."""
    from cutienator.QtDesigner import DomConnections, QFormBuilder
    Wrong = _builders()[3]
    window = _load(QFormBuilder())
    cases = (
        ('none', TypeError, 'gave None'),
        ('lent', ValueError, "the program's own"),
        ('class', TypeError, 'has to give a DomWidget'),
        ('twice', ValueError, 'twice'),
        ('none in list', TypeError, 'list of DomProperty'),
    )
    free, button = _freeWindow()
    for how, kind, said in cases:
      with self.assertRaises(kind) as caught:
        _save(_made(Wrong, how=how), free if how == 'lent' else window)
      self.assertIn(said, str(caught.exception))
    self.assertIn('name="freeButton"', _save(QFormBuilder(), free))
    self.assertIn('name="Form"', _save(_made(Wrong, how='right'), window))
    with self.assertRaises(TypeError):
      QFormBuilder().createConnections(DomConnections(), None)

  def test_helpers_read_and_write_a_form(self) -> None:
    """The protected helpers of QAbstractFormBuilder on a form a program
    read: its properties by name, their values, a brush there and back,
    and a picture in the place of a text, whose old child is emptied."""
    from cutienator.QtCore import QXmlStreamReader
    from cutienator.QtDesigner import DomProperty, DomString, DomUI
    from cutienator.QtDesigner import QAbstractFormBuilder, QFormBuilder
    from cutienator.QtGui import QBrush, QColor
    from cutienator.QtWidgets import QWidget
    reader = QXmlStreamReader(_FORM)
    reader.readNextStartElement()
    ui = DomUI()
    ui.read(reader)
    title = ui.elementWidget().elementProperty()[0]
    builder = QFormBuilder()
    byName = QAbstractFormBuilder.propertyMap([title])
    self.assertEqual(list(byName), ['windowTitle'])
    self.assertIs(byName['windowTitle'], title)
    self.assertEqual(
        QAbstractFormBuilder.toString(title.elementString()), 'Cute form')
    self.assertEqual(QAbstractFormBuilder.toString(None), '')
    widget = QWidget()
    value = builder.toVariant(widget.metaObject(), title)
    self.assertEqual(value.toString(), 'Cute form')
    builder.applyProperties(widget, [title])
    self.assertEqual(widget.windowTitle(), 'Cute form')
    self.assertEqual(title.attributeName(), 'windowTitle')
    brush = builder.setupBrush(builder.saveBrush(QBrush(QColor(10, 20, 30))))
    self.assertEqual(
        (brush.color().red(), brush.color().green(), brush.color().blue()),
        (10, 20, 30))
    held = DomProperty()
    text = DomString()
    text.setText('gone')
    held.setElementString(text)
    old = held.elementString()
    builder.setPixmapProperty(held, ('/nowhere/cute.png', ''))
    with self.assertRaises(RuntimeError):
      old.text()
    picture = QAbstractFormBuilder.domPixmap(held)
    self.assertEqual(picture.text(), '/nowhere/cute.png')
    self.assertIs(held.elementPixmap(), picture)
    self.assertIsNone(QAbstractFormBuilder.domPixmap(DomProperty()))

  def test_interfaces_of_designer(self) -> None:
    """Qt calling, as Qt Designer does, the 'loadWidgetExtraInfo' a class
    of a program wrote hands it a DomWidget lent for that call, which ends
    with it, while the program's own tree goes on; the 'saveToDom' is
    handed the program's own DomUI as itself, which stood before the
    call; the 'domUi' a program wrote gives Qt its own DomUI, which stays
    the program's, and None is refused."""
    from cutienator.occult import Rituals
    from cutienator.QtCore import QXmlStreamReader
    from cutienator.QtDesigner import DomUI, QDesignerDnDItemInterface
    from cutienator.QtDesigner import QDesignerExtraInfoExtension
    from cutienator.QtDesigner import QDesignerFormWindowToolInterface
    from cutienator.QtWidgets import QWidget
    reader = QXmlStreamReader(_FORM)
    reader.readNextStartElement()
    ui = DomUI()
    ui.read(reader)
    form = ui.elementWidget()
    kept = []  # type: List[Any]

    def loadWidgetExtraInfo(self: Any, ui_widget: Any) -> bool:
      kept.append(ui_widget)
      return ui_widget.attributeName() == 'Form'

    extra = _writeEvery(
        QDesignerExtraInfoExtension,
        {'loadWidgetExtraInfo': loadWidgetExtraInfo})()
    self.assertTrue(Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN27QDesignerExtraInfoExtension19loadWidgetExtraInfoEP9Do'
        'mWidget',
        extra.uglySide.getAddress(), form.uglySide.getAddress()))

    def saveToDom(self: Any, a0: Any, a1: Any) -> None:
      kept.append(a0)
      a0.setElementClass('SavedByTheTool')

    tool = _writeEvery(
        QDesignerFormWindowToolInterface, {'saveToDom': saveToDom})()
    window = QWidget()
    Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN32QDesignerFormWindowToolInterface9saveToDomEP5DomUIP7QW'
        'idget',
        tool.uglySide.getAddress(), ui.uglySide.getAddress(),
        window.uglySide.getAddress())
    self.assertEqual(ui.elementClass(), 'SavedByTheTool')
    self.assertEqual(len(kept), 2)
    self.assertIsNot(kept[0], form)
    with self.assertRaises(RuntimeError) as caught:
      kept[0].attributeName()
    self.assertIn('for that call alone', str(caught.exception))
    self.assertEqual(form.attributeName(), 'Form')
    self.assertIs(kept[1], ui)
    held = DomUI()
    held.setAttributeVersion('4.0')

    def domUi(self: Any) -> Any:
      return self.given

    item = _writeEvery(QDesignerDnDItemInterface, {'domUi': domUi})()
    item.given = held
    ritual = 'ritual_ZNK25QDesignerDnDItemInterface5domUiEv'
    self.assertEqual(
        Rituals.callFrom('QtDesigner', ritual, item.uglySide.getAddress()),
        held.uglySide.getAddress())
    self.assertEqual(held.attributeVersion(), '4.0')
    self.assertTrue(held.uglySide.isOwned())
    item.given = None
    with self.assertRaises(TypeError) as caught:
      Rituals.callFrom('QtDesigner', ritual, item.uglySide.getAddress())
    self.assertIn("'domUi' has to give a DomUI", str(caught.exception))
