"""
TestLedgerDomClasses tests the Dom classes of Qt Designer, written on
2026-12-21 by a one-off script on his word "script": the elements of a
'.ui' file as Qt reads them, from its private header 'ui4_p.h', which
QFormBuilder hands to a program. A form is read into a DomUI and written
back; its children are handed out as objects living inside their parent,
and emptied where Qt deletes them (a setter replacing one, 'clear...',
'read' anew, a DomProperty given another kind of element), so that using
one raises RuntimeError where C++ would read freed memory and end the
program; 'take...' gives one back to the program; and what Qt would
mishandle is refused before Qt: None for a child, a child of another tree,
the same child twice, a tree put inside itself.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import unittest
from typing import Any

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


def _readForm() -> Any:
  """A DomUI read from the form above."""
  from cutienator.QtCore import QXmlStreamReader
  from cutienator.QtDesigner import DomUI
  reader = QXmlStreamReader(_FORM)
  if not reader.readNextStartElement() or reader.name() != 'ui':
    raise RuntimeError('the form has no <ui> at its start')
  ui = DomUI()
  ui.read(reader)
  return ui


def _written(dom: Any) -> str:
  """What a Dom object writes, as text."""
  from cutienator.QtCore import QBuffer, QIODevice, QXmlStreamWriter
  buffer = QBuffer()
  buffer.open(QIODevice.OpenModeFlag.WriteOnly)
  writer = QXmlStreamWriter(buffer)
  dom.write(writer)
  buffer.close()
  return bytes(buffer.data()).decode('utf-8')


class TestLedgerDomClasses(BaseTest):
  """The Dom classes of Qt Designer, on a form of a widget, a layout and
  a button."""

  @classmethod
  def setUpClass(cls) -> None:
    """The target file of QtDesigner."""
    from cutienator.occult import Rituals
    try:
      Rituals.getOpened('QtDesigner')
    except OSError as refusal:
      raise unittest.SkipTest(
          'the target file of QtDesigner does not open here: %s'
          % str(refusal)[:160])

  def test_read_and_write_a_form(self) -> None:
    """A form read into a DomUI is there element by element, and is
    written back with what was changed."""
    from cutienator.QtDesigner import DomProperty, DomString
    ui = _readForm()
    self.assertEqual(ui.attributeVersion(), '4.0')
    self.assertEqual(ui.elementClass(), 'Form')
    form = ui.elementWidget()
    self.assertEqual(
        (form.attributeClass(), form.attributeName()), ('QWidget', 'Form'))
    title = form.elementProperty()[0]
    self.assertEqual(title.attributeName(), 'windowTitle')
    self.assertIs(title.kind(), DomProperty.Kind.String)
    self.assertEqual(title.elementString().text(), 'Cute form')
    layout = form.elementLayout()[0]
    self.assertEqual(layout.attributeClass(), 'QVBoxLayout')
    button = layout.elementItem()[0].elementWidget()
    self.assertEqual(button.attributeName(), 'pushButton')
    self.assertIs(ui.elementWidget(), form)
    text = DomString()
    text.setText('A new title')
    title.setElementString(text)
    written = _written(ui)
    self.assertIn('<widget class="QWidget" name="Form">', written)
    self.assertIn('A new title', written)
    self.assertNotIn('Cute form', written)
    self.assertIn('name="pushButton"', written)

  def test_children_emptied_where_qt_deletes_them(self) -> None:
    """A child Qt deletes, and those inside it, raise RuntimeError
    naming why: replaced by a setter, cleared, read anew, or, for a
    DomProperty, another kind of element given to it."""
    from cutienator.QtCore import QXmlStreamReader
    from cutienator.QtDesigner import DomProperty, DomString, DomWidget
    ui = _readForm()
    form = ui.elementWidget()
    title = form.elementProperty()[0]
    button = form.elementLayout()[0].elementItem()[0].elementWidget()
    ui.setElementWidget(DomWidget())
    for gone in (form, title, button):
      with self.assertRaises(RuntimeError) as caught:
        gone.attributeName()
      self.assertIn("replaced by 'setElementWidget'", str(caught.exception))
    self.assertEqual(ui.elementWidget().attributeClass(), '')
    widget = ui.elementWidget()
    ui.clearElementWidget()
    with self.assertRaises(RuntimeError):
      widget.attributeClass()
    self.assertFalse(ui.hasElementWidget())
    again = _readForm()
    inner = again.elementWidget()
    reader = QXmlStreamReader(_FORM)
    reader.readNextStartElement()
    again.read(reader)
    with self.assertRaises(RuntimeError) as caught:
      inner.attributeClass()
    self.assertIn('read anew', str(caught.exception))
    prop = DomProperty()
    prop.setElementString(DomString())
    held = prop.elementString()
    prop.setElementNumber(5)
    self.assertIs(prop.kind(), DomProperty.Kind.Number)
    self.assertEqual(prop.elementNumber(), 5)
    with self.assertRaises(RuntimeError):
      held.text()

  def test_take_gives_back_to_the_program(self) -> None:
    """'take...' gives the child to the program, which may hand it to
    another tree; taking what is not there gives None and leaves Qt's note
    of the element as it was."""
    from cutienator.QtDesigner import DomUI
    ui = _readForm()
    before = ui.elementWidget()
    taken = ui.takeElementWidget()
    self.assertEqual(taken.attributeName(), 'Form')
    with self.assertRaises(RuntimeError):
      before.attributeName()
    self.assertFalse(ui.hasElementWidget())
    self.assertIsNone(ui.takeElementWidget())
    self.assertFalse(ui.hasElementWidget())
    self.assertNotIn('<widget', _written(ui))
    other = DomUI()
    other.setElementWidget(taken)
    self.assertIs(other.elementWidget(), taken)
    self.assertIn('name="Form"', _written(other))

  def test_refused_before_qt(self) -> None:
    """None for a child, a child of another tree, the same child twice in
    a list, and a tree handed into itself are refused before Qt, where
    Qt would end the program at 'write' or delete a child twice."""
    from cutienator.QtDesigner import DomProperty, DomUI, DomWidget
    ui = DomUI()
    with self.assertRaises(TypeError):
      ui.setElementWidget(None)
    widget = DomWidget()
    ui.setElementWidget(widget)
    with self.assertRaises(ValueError):
      DomUI().setElementWidget(widget)
    prop = DomProperty()
    with self.assertRaises(ValueError):
      widget.setElementProperty([prop, prop])
    with self.assertRaises(TypeError):
      widget.setElementProperty([prop, None])
    with self.assertRaises(TypeError):
      widget.setElementProperty([prop, DomUI()])
    outer, inner = DomWidget(), DomWidget()
    outer.setElementWidget([inner])
    held = outer.elementWidget()[0]
    with self.assertRaises(ValueError):
      held.setElementWidget([outer])
    self.assertIn('<widget', _written(ui))

  def test_a_child_holds_its_parent(self) -> None:
    """A child the program holds keeps its parent alive, which Python
    owns and would otherwise delete with the child."""
    from cutienator.QtDesigner import DomUI, DomWidget
    ui = DomUI()
    ui.setElementWidget(DomWidget())
    child = ui.elementWidget()
    child.setAttributeName('kept')
    del ui
    gc.collect()
    self.assertEqual(child.attributeName(), 'kept')
