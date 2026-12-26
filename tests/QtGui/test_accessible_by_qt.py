"""
TestAccessibleByQt asks what Qt itself says of the things a program shows to
a helper for people who do not see: a page that can be moved, links in a
text, a list, a field to write in and a table. By hand: Qt alone makes these
objects.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import Any

from cutienator.occult import Rituals
from cutienator.QtCore import QPointF, QSizeF, QUrl
from cutienator.QtGui import QAccessible, QAccessibleHyperlinkInterface
from cutienator.QtGui import QAccessibleInterface
from cutienator.QtGui import QAccessibleTableModelChangeEvent
from cutienator.QtGui import QAccessibleViewportInterface, QGuiApplication

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

ROLE, TEXT, KIND = (QAccessible.Role, QAccessible.Text,
                    QAccessible.InterfaceType)

SCENE = b"""
import QtQuick
Item {
  width: 200; height: 160
  Flickable {
    objectName: "page"; width: 100; height: 50
    contentWidth: 400; contentHeight: 500; contentX: 40; contentY: 50
    Accessible.role: Accessible.Pane; Accessible.name: "page"
  }
  ListView {
    objectName: "list"; y: 60; width: 100; height: 40; model: 50
    delegate: Item { width: 90; height: 10 }
    Accessible.role: Accessible.List; Accessible.name: "list"
  }
  Text {
    objectName: "links"; y: 110; textFormat: Text.StyledText
    text: 'to <a href="hay:one">barn</a> or <a href="hay:two">field</a>'
    Accessible.role: Accessible.StaticText; Accessible.name: "links"
  }
  TextInput {
    objectName: "field"; y: 130; width: 90; text: "hay"; focus: true
    Accessible.role: Accessible.EditableText; Accessible.name: "field"
  }
}
"""


class TestAccessibleByQt(KeptTest, InFolder):
  """QAccessibleViewportInterface, QAccessibleHyperlinkInterface,
  QAccessibleInterface and QAccessibleTableInterface."""

  @classmethod
  def setUpClass(cls) -> None:
    """The scene is drawn by the processor. Where there are widgets, the
    application is one that can have them."""
    super().setUpClass()
    parts = Rituals.getInstalledParts()
    if 'QtQuick' not in parts:
      raise unittest.SkipTest('there is no QtQuick here')
    from cutienator.QtQuick import QQuickWindow, QSGRendererInterface
    make = QGuiApplication
    if 'QtWidgets' in parts:
      from cutienator.QtWidgets import QApplication
      make = QApplication
    cls.app = QGuiApplication.instance() or make(sys.argv[:1])
    QQuickWindow.setGraphicsApi(QSGRendererInterface.GraphicsApi.Software)

  def scene(self, name: str) -> Any:
    """Gives an item of the scene."""
    from cutienator.QtQuick import QQuickItem, QQuickView
    self.write('Scene.qml', SCENE)
    self.view = QQuickView()
    self.view.setSource(QUrl.fromLocalFile('%s/Scene.qml' % self.folder))
    self.assertEqual([*self.view.errors()], [])
    self.view.show()
    self.addCleanup(self.view.hide)
    one = self.view.rootObject().findChild(QQuickItem, name)
    self.assertIsNotNone(one)
    return one

  def ask(self, one: Any) -> QAccessibleInterface:
    """Gives what stands for an object."""
    given = QAccessible.queryAccessibleInterface(one)
    self.assertIsNotNone(given)
    self.assertIs(given.object(), one)
    return given

  def test_page(self) -> None:
    """How much of a page is seen, and which part; and another part."""
    item = self.scene('page')
    one = self.ask(item)
    page = one.viewportInterface()
    self.assertIsInstance(page, QAccessibleViewportInterface)
    self.assertEqual(page.contentSize(), QSizeF(400.0, 500.0))
    #  Both are parts of the whole: 40 of 400, and 100 of 400.
    self.assertEqual(page.position(), QPointF(.1, .1))
    self.assertEqual(page.viewportSize(), QSizeF(.25, .1))
    self.assertFalse(page.isIndexed())
    page.setPosition(QPointF(.5, .25))
    self.assertEqual(item.property('contentX').value(), 200.0)
    self.assertEqual(item.property('contentY').value(), 125.0)
    self.assertEqual(page.position(), QPointF(.5, .25))
    self.assertIsNone(self.ask(self.view.rootObject().findChild(
        type(item), 'field')).viewportInterface())

  def test_list(self) -> None:
    """A list counts by its rows, and not by dots."""
    page = self.ask(self.scene('list')).viewportInterface()
    self.assertTrue(page.isIndexed())
    self.assertEqual(page.contentSize().height(), 50.0)

  def test_links(self) -> None:
    """The links in a text, each with its words and where it leads."""
    text = self.ask(self.scene('links'))
    self.assertEqual(text.childCount(), 2)
    found = []
    for at in range(2):
      child = text.child(at)
      self.assertEqual(child.role(), ROLE.Link)
      link = child.hyperlinkInterface()
      self.assertIsInstance(link, QAccessibleHyperlinkInterface)
      self.assertTrue(link.isValid())
      found.append((link.anchor(), link.anchorTarget(), link.startIndex(),
                    link.endIndex()))
      self.assertEqual(child.text(TEXT.Name), link.anchor())
      #  A link has no name to be changed, and nothing in it.
      child.setText(TEXT.Name, 'other')
      self.assertEqual(link.anchor(), found[-1][0])
      self.assertIsNone(child.focusChild())
      self.assertIsNone(child.virtual_hook(1, None))
      self.assertTrue(child.interface_cast(KIND.HyperlinkInterface))
      self.assertIsNone(child.interface_cast(KIND.TableInterface))
    #  'to barn or field': the words, where each begins, and what is behind.
    self.assertEqual([each[:2] for each in found],
                     [('barn', 'hay:one'), ('field', 'hay:two')])
    self.assertEqual([each[2] for each in found], [3, 11])
    self.assertEqual([each[3] for each in found], [7, 16])

  def test_field(self) -> None:
    """A helper writes into a field, and finds what has the focus."""
    item = self.scene('field')
    one = self.ask(item)
    one.setText(TEXT.Value, 'needle')
    self.assertEqual(item.property('text').value(), 'needle')
    self.assertEqual(one.text(TEXT.Value), 'needle')
    self.view.requestActivate()
    self.until(lambda: QGuiApplication.focusWindow() is self.view)
    top = self.view.accessibleRoot()
    self.assertIs(top.focusChild().object(), item)

  def test_table(self) -> None:
    """A table that is told that a row came before the others gives the
    cells anew."""
    if type(self.app).__name__ != 'QApplication':
      self.skipTest('this application has no widgets')
    from cutienator.QtWidgets import QTableWidget, QTableWidgetItem
    widget, change = QTableWidget(2, 2), QAccessibleTableModelChangeEvent
    for row in range(2):
      for column in range(2):
        widget.setItem(row, column, QTableWidgetItem(
            '%d%d' % (row, column)))
    one = self.ask(widget).tableInterface()
    cell = one.cellAt(1, 0)
    self.assertEqual(cell.text(TEXT.Name), '10')
    self.assertEqual(cell.tableCellInterface().rowIndex(), 1)
    widget.insertRow(0)
    widget.setItem(0, 0, QTableWidgetItem('new'))
    event = change(widget, change.ModelChangeType.RowsInserted)
    event.setFirstRow(0)
    event.setLastRow(0)
    one.modelChange(event)
    self.assertEqual(one.rowCount(), 3)
    self.assertEqual([one.cellAt(row, 0).text(TEXT.Name)
                      for row in range(3)], ['new', '00', '10'])
    self.assertEqual(
        one.cellAt(2, 0).tableCellInterface().rowIndex(), 2)
