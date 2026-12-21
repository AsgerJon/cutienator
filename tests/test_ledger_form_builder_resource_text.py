"""
TestLedgerFormBuilderResourceText tests QResourceBuilder and QTextBuilder
of Qt Designer and the four functions of QAbstractFormBuilder handing them
out and taking them, written by hand on 2026-12-21. A form builder reads
and writes the icons, pictures and texts of a form with them; a class of
a program built on one writes its functions anew, and Qt calls them as
'load' and 'save' run. What Qt deletes ends its use; what Qt would delete
twice, or read through nothing, is refused before Qt: among it a Dom
object whose kind names a child 'take...' took out.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import unittest
from typing import Any, List

from worktoy.work_test import BaseTest

_FORM = """<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>Form</class>
 <widget class="QWidget" name="Form">
  <property name="windowTitle">
   <string>Cute form</string>
  </property>
  <property name="windowIcon">
   <iconset>
    <normaloff>no_such_file.png</normaloff>
   </iconset>
  </property>
  <widget class="QComboBox" name="combo">
   <item>
    <property name="text">
     <string>One</string>
    </property>
   </item>
  </widget>
 </widget>
</ui>
"""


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


def _textProperty(text: str) -> Any:
  """A new DomProperty holding the text 'text'."""
  from cutienator.QtDesigner import DomProperty, DomString
  made, string = DomProperty(), DomString()
  string.setText(text)
  made.setElementString(string)
  return made


def _pixmapProperty(path: str) -> Any:
  """A new DomProperty holding the picture of the file 'path'."""
  from cutienator.QtDesigner import DomProperty, DomResourcePixmap
  made, pixmap = DomProperty(), DomResourcePixmap()
  pixmap.setText(path)
  made.setElementPixmap(pixmap)
  return made


def _builders() -> Any:
  """The classes of the tests built on QResourceBuilder and QTextBuilder,
  made once Qt is there, as their signatures name cute classes."""
  from worktoy.dispatch import overload
  from cutienator.QtCore import QDir, QVariant
  from cutienator.QtDesigner import DomProperty
  from cutienator.QtDesigner import QResourceBuilder, QTextBuilder

  class Resources(QResourceBuilder):
    """Notes each DomProperty Qt lends its 'loadResource', and writes
    each icon as a picture of a file of its own."""

    seen = []  # type: List[Any]

    @overload(QDir, DomProperty)
    def loadResource(self, workingDirectory: Any, property: Any) -> Any:
      Resources.seen.append(property)
      return super().loadResource(workingDirectory, property)

    @overload(QDir, QVariant)
    def saveResource(self, workingDirectory: Any, value: Any) -> Any:
      return _pixmapProperty('written_by_python.png')

  class Texts(QTextBuilder):
    """Changes each text Qt reads, and writes each anew."""

    seen = []  # type: List[Any]
    given = []  # type: List[Any]

    @overload(DomProperty)
    def loadText(self, property: Any) -> Any:
      Texts.seen.append(property)
      return 'Changed %s' % property.elementString().text()

    @overload(QVariant)
    def saveText(self, value: Any) -> Any:
      if Texts.given:
        return Texts.given.pop(0)
      return _textProperty('Saved %s' % value.value())

  return Resources, Texts


class TestLedgerFormBuilderResourceText(BaseTest):
  """QResourceBuilder, QTextBuilder and the form builders' four."""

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

  def test_static_functions(self) -> None:
    """The names of the icons of a theme, in the order of
    'QIcon.ThemeIcon', each found by its name, whole or not; and the
    states of an icon an '<iconset>' names a file for, where Qt counts
    no file named '.', as it does since QTBUG-115465."""
    from cutienator.QtDesigner import DomResourceIcon, DomResourcePixmap
    from cutienator.QtDesigner import QResourceBuilder
    names = [*QResourceBuilder.themeIconNames()]
    self.assertEqual(len(names), 150)
    self.assertEqual(names[0], 'AddressBookNew')
    place = names.index('EditCut')
    self.assertEqual(QResourceBuilder.themeIconIndex('EditCut'), place)
    self.assertEqual(
        QResourceBuilder.themeIconIndex('QIcon::ThemeIcon::EditCut'), place)
    self.assertEqual(QResourceBuilder.themeIconIndex('NoSuchIcon'), -1)
    self.assertEqual(
        QResourceBuilder.fullyQualifiedThemeIconName(place),
        'QIcon::ThemeIcon::EditCut')
    self.assertEqual(QResourceBuilder.fullyQualifiedThemeIconName(-1), '')
    self.assertEqual(QResourceBuilder.fullyQualifiedThemeIconName(150), '')
    icon = DomResourceIcon()
    for setter, path in (('setElementNormalOff', '.'),
                         ('setElementNormalOn', 'on.png'),
                         ('setElementDisabledOff', 'off.png')):
      pixmap = DomResourcePixmap()
      pixmap.setText(path)
      getattr(icon, setter)(pixmap)
    Flags = QResourceBuilder.IconStateFlags
    self.assertEqual(
        QResourceBuilder.iconStateFlags(icon),
        int(Flags.NormalOn) | int(Flags.DisabledOff))

  def test_the_builders_qt_makes(self) -> None:
    """A form builder hands out the two builders Qt made with it, the
    same cute object while it is held; Qt's own read a text, a picture,
    and write none."""
    from cutienator.QtCore import QDir, QVariant
    from cutienator.QtDesigner import QFormBuilder
    from cutienator.QtGui import QPixmap
    builder = QFormBuilder()
    resources, texts = builder.resourceBuilder(), builder.textBuilder()
    self.assertIs(builder.resourceBuilder(), resources)
    self.assertFalse(resources.uglySide.isOurs())
    self.assertFalse(resources.uglySide.isOwned())
    text, pixmap = _textProperty('hello'), _pixmapProperty('none.png')
    self.assertEqual(texts.loadText(text).value(), 'hello')
    self.assertFalse(resources.isResourceProperty(text))
    self.assertTrue(resources.isResourceProperty(pixmap))
    loaded = resources.loadResource(QDir(), pixmap).value()
    self.assertIsInstance(loaded, QPixmap)
    self.assertTrue(loaded.isNull())
    self.assertIsNone(texts.saveText(QVariant('hello')))
    self.assertIsNone(resources.saveResource(QDir(), QVariant(1)))

  def test_load_with_builders_of_a_program(self) -> None:
    """Handed builders of a program, which nothing else holds, a form
    builder holds them, and Qt calls their functions as 'load' reads the
    icon and the text of an item: what 'loadText' gives is the text.
    Each DomProperty Qt lent raises RuntimeError after its call, and so
    do the builders Qt deleted for them."""
    from cutienator.QtCore import QVariant
    from cutienator.QtDesigner import QFormBuilder
    from cutienator.QtWidgets import QComboBox
    Resources, Texts = _builders()
    Resources.seen.clear()
    Texts.seen.clear()
    builder = QFormBuilder()
    deleted = [builder.resourceBuilder(), builder.textBuilder()]
    builder.setResourceBuilder(Resources())
    builder.setTextBuilder(Texts())
    gc.collect()
    for one in deleted:
      with self.assertRaises(RuntimeError):
        one.toNativeValue(QVariant(1))
    self.assertIsInstance(builder.resourceBuilder(), Resources)
    self.assertFalse(builder.textBuilder().uglySide.isOwned())
    window = _load(builder)
    combo = window.findChild(QComboBox, 'combo')
    self.assertEqual(combo.itemText(0), 'Changed One')
    self.assertEqual(window.windowTitle(), 'Cute form')
    self.assertEqual(len(Resources.seen), 1)
    self.assertEqual(len(Texts.seen), 1)
    for lent in (*Resources.seen, *Texts.seen):
      with self.assertRaises(RuntimeError):
        lent.attributeName()

  def test_save_with_builders_of_a_program(self) -> None:
    """Qt's own builders write no item of the combo box and no icon, as
    they give None; those of a program do, and what they give is Qt's
    from then on. One Qt holds already is refused, as Qt would delete it
    twice, and the refusal comes out of 'save'."""
    from cutienator.QtDesigner import QFormBuilder
    Resources, Texts = _builders()
    window = _load(QFormBuilder())
    plain = _save(QFormBuilder(), window)
    self.assertNotIn('name="windowIcon"', plain)
    builder = QFormBuilder()
    builder.setResourceBuilder(Resources())
    builder.setTextBuilder(Texts())
    given = _textProperty('Given')
    Texts.given[:] = [given]
    written = _save(builder, window)
    self.assertEqual(written.count('<item>'), plain.count('<item>') + 1)
    self.assertIn('<string>Given</string>', written)
    self.assertIn('name="windowIcon"', written)
    self.assertIn('written_by_python.png', written)
    with self.assertRaises(RuntimeError):
      given.attributeName()
    held = _textProperty('Held')
    from cutienator.QtDesigner import DomWidget
    tree = DomWidget()
    tree.setElementProperty([held])
    Texts.given[:] = [held]
    with self.assertRaises(ValueError):
      _save(builder, window)
    self.assertEqual(held.elementString().text(), 'Held')

  def test_refused_before_qt(self) -> None:
    """None, and a builder another form builder holds, Qt's own or one
    of the program, are refused; the one a form builder holds is taken
    again as it is."""
    from cutienator.QtDesigner import QFormBuilder, QResourceBuilder
    from cutienator.QtDesigner import QTextBuilder
    first, second = QFormBuilder(), QFormBuilder()
    with self.assertRaises(TypeError):
      first.setResourceBuilder(None)
    with self.assertRaises(TypeError):
      first.setTextBuilder(None)
    with self.assertRaises(ValueError):
      second.setTextBuilder(first.textBuilder())
    mine = QResourceBuilder()
    first.setResourceBuilder(mine)
    first.setResourceBuilder(mine)
    self.assertIs(first.resourceBuilder(), mine)
    with self.assertRaises(ValueError):
      second.setResourceBuilder(mine)
    texts = QTextBuilder()
    first.setTextBuilder(texts)
    first.setTextBuilder(QTextBuilder())
    with self.assertRaises(RuntimeError):
      second.setTextBuilder(texts)

  def test_a_child_taken_out_is_refused(self) -> None:
    """A DomProperty, a DomBrush or a DomLayoutItem whose kind names a
    child 'take...' took out is refused before Qt reads it, alone or in
    a tree, and taken again once it has a child; out of a DomProperty
    Qt lent for a call, the child is not taken at all."""
    from cutienator.QtCore import QDir
    from cutienator.QtDesigner import DomBrush, DomColor, DomUI, DomWidget
    from cutienator.QtDesigner import QFormBuilder
    from cutienator.QtWidgets import QWidget
    builder = QFormBuilder()
    texts, resources = builder.textBuilder(), builder.resourceBuilder()
    text = _textProperty('hello')
    string = text.takeElementString()
    with self.assertRaises(ValueError):
      texts.loadText(text)
    with self.assertRaises(ValueError):
      resources.loadResource(QDir(), text)
    with self.assertRaises(ValueError):
      builder.toVariant(QWidget().metaObject(), text)
    text.setElementString(string)
    self.assertEqual(texts.loadText(text).value(), 'hello')
    brush = DomBrush()
    brush.setElementColor(DomColor())
    color = brush.takeElementColor()
    with self.assertRaises(ValueError):
      builder.setupBrush(brush)
    brush.setElementColor(color)
    builder.setupBrush(brush)
    ui, widget = DomUI(), DomWidget()
    widget.setAttributeClass('QWidget')
    widget.setAttributeName('Made')
    title = _textProperty('Made by hand')
    title.setAttributeName('windowTitle')
    widget.setElementProperty([title])
    ui.setElementWidget(widget)
    taken = title.takeElementString()
    with self.assertRaises(ValueError):
      builder.create(ui, None)
    title.setElementString(taken)
    made = builder.create(ui, None)
    self.assertEqual(made.windowTitle(), 'Made by hand')
    Resources, Texts = _builders()

    class Taking(Texts):
      """Takes the text out of what Qt lends it."""

      def loadText(self, property: Any) -> Any:
        property.takeElementString()
        return 'never'

    taking = QFormBuilder()
    taking.setTextBuilder(Taking())
    with self.assertRaises(ValueError):
      _load(taking)
