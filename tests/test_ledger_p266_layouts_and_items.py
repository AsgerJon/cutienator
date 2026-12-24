"""
TestLayoutsAndItems tests calls of QtWidgets that ended the program where
what they are called on is on the screen.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QEvent, QObject
from cutienator.QtWidgets import QApplication, QCompleter, QGraphicsRectItem
from cutienator.QtWidgets import QGraphicsScene, QHBoxLayout, QListView
from cutienator.QtWidgets import QPushButton, QVBoxLayout, QWidget


class TestLayoutsAndItems(BaseTest):
  """The ledger's P266."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def test_the_layout_of_a_widget(self) -> None:
    """It has no other parent: the widget goes on asking it."""
    room, layout = QWidget(), QVBoxLayout()
    layout.addWidget(QPushButton('a'))
    room.setLayout(layout)
    room.show()
    self.app.processEvents()
    for parent in (None, QObject(), QWidget()):
      with self.assertRaises(RuntimeError):
        layout.setParent(parent)
    self.assertIs(room.layout(), layout)
    layout.setParent(room)
    room.resize(200, 200)
    self.app.processEvents()

  def test_what_can_be_done(self) -> None:
    """Another widget takes it by 'setLayout'; and where it is removed the
    widget has a new one."""
    room, other, layout = QWidget(), QWidget(), QVBoxLayout()
    room.setLayout(layout)
    other.setLayout(layout)
    self.assertIsNone(room.layout())
    self.assertIs(other.layout(), layout)
    layout.deleteLater()
    QCoreApplication.sendPostedEvents(
        layout, QEvent.Type.DeferredDelete.value)
    self.assertIsNone(other.layout())
    new = QHBoxLayout()
    other.setLayout(new)
    self.assertIs(other.layout(), new)

  def test_a_layout_of_no_widget(self) -> None:
    """One inside of another, or on its own, takes another layout as its
    parent, or none. A plain QObject it took until 2026-12-24 (the ledger's
    P280): Qt reads that as a layout, and 'spacing()' ended the program."""
    outer, inner, alone = QVBoxLayout(), QHBoxLayout(), QHBoxLayout()
    outer.addLayout(inner)
    outer.removeItem(inner)
    inner.setParent(None)
    self.assertIsNone(inner.parent())
    with self.assertRaises(ValueError):
      alone.setParent(QObject())
    alone.setParent(outer)
    self.assertIs(alone.parent(), outer)
    self.assertIsInstance(alone.spacing(), int)
    alone.setParent(None)
    self.assertIsNone(alone.parent())

  def test_items_of_two_scenes(self) -> None:
    """One is stacked before another of the same scene."""
    first, second = QGraphicsScene(), QGraphicsScene()
    a, b = QGraphicsRectItem(), QGraphicsRectItem()
    first.addItem(a)
    first.addItem(b)
    far, loose = QGraphicsRectItem(), QGraphicsRectItem()
    second.addItem(far)
    for other in (far, loose):
      with self.assertRaises(ValueError):
        b.stackBefore(other)
    b.stackBefore(a)
    self.assertEqual([one is b for one in first.items()], [False, True])
    loose.stackBefore(a)
    b.stackBefore(None)
    child = QGraphicsRectItem(a)
    child.stackBefore(b)

  def test_none(self) -> None:
    """None is no list for a completer, and no item that hears."""
    completer = QCompleter()
    with self.assertRaises(DispatchException):
      completer.setPopup(None)
    popup = QListView()
    completer.setPopup(popup)
    self.assertIs(completer.popup(), popup)
    scene, item = QGraphicsScene(), QGraphicsRectItem()
    scene.addItem(item)
    for function in (
        item.installSceneEventFilter, item.removeSceneEventFilter):
      with self.assertRaises(DispatchException):
        function(None)


if __name__ == '__main__':
  unittest.main()
