"""
Ledger P255: a class of a program that is a type of QML has all its class of
Qt has. QML hid what a later Qt added to QQuickItem, as 'activeFocusOnTab',
since the module of the program has a version of its own.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import Any
from unittest import SkipTest, TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QUrl  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA
from cutienator.cute import Property  # NOQA
from cutienator.occult import Rituals  # NOQA


class TestItems(TestCase):
  """Items of a program."""

  @classmethod
  def setUpClass(cls) -> None:
    """Three classes, in modules of two versions."""
    if 'QtQuick' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuick is not here')
    from cutienator.QtQml import qmlRegisterType
    from cutienator.QtQuick import QQuickItem
    cls.app = QApplication.instance() or QApplication([])

    class Bare(QQuickItem):
      """Declares nothing."""

    class Holder(QQuickItem):
      """Holds an item, and has a property newer Qt has too."""

      def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self.held, self.tab = Bare(), 'none'

      @Property(Bare)
      def bare(self) -> Bare:
        """An item of the program."""
        return self.held

      @Property(QQuickItem)
      def item(self) -> QQuickItem:
        """The same, as an item of Qt."""
        return self.held

      @Property(str)
      def containmentMask(self) -> str:
        """Its own, by a name QQuickItem has as well."""
        return self.tab

      @containmentMask.setter
      def containmentMask(self, word: str) -> None:
        self.tab = word

    class Second(Holder):
      """Built on another class of the program."""

    for one in (Bare, Holder, Second):
      qmlRegisterType(one, 'P255', 1, 0, one.__name__)
      qmlRegisterType(one, 'P255Six', 6, 0, one.__name__)

  def setUp(self) -> None:
    """Each test has an engine."""
    from cutienator.QtQml import QQmlEngine
    self.engine = QQmlEngine()

  def _make(self, text: str, head: str = 'import P255 1.0') -> Any:
    """Makes the object of a text, or gives what QML says of it."""
    from cutienator.QtQml import QQmlComponent
    component = QQmlComponent(self.engine)
    component.setData(
        ('import QtQuick\n%s\n%s' % (head, text)).encode(), QUrl())
    if component.isError():
      return component.errorString()
    return component.create()

  def test_newer_properties(self) -> None:
    """In a text of QML, whatever the version of the module."""
    for head in ('import P255 1.0', 'import P255Six 6.0'):
      for name in ('Bare', 'Holder', 'Second'):
        with self.subTest(head=head, name=name):
          made = self._make('%s { activeFocusOnTab: true }' % name, head)
          self.assertNotIsInstance(made, str, made)
          self.assertTrue(made.activeFocusOnTab())
    made = self._make('Bare { containmentMask: other; Item { id: other } }')
    self.assertNotIsInstance(made, str, made)
    self.assertIs(made.containmentMask(), made.childItems()[0])

  def test_newer_functions(self) -> None:
    """In JavaScript, and a signal that is newer."""
    made = self._make('''Bare { x: 3; property real got: -1
        property int heard: 0
        onActiveFocusOnTabChanged: heard += 1
        Component.onCompleted: {
          got = mapToGlobal(4, 0).x
          activeFocusOnTab = true } }''')
    self.assertNotIsInstance(made, str, made)
    self.assertEqual(made.property('got'), 7.0)
    self.assertEqual(made.property('heard'), 1)

  def test_its_own_by_that_name(self) -> None:
    """A property of the program goes before one of Qt."""
    made = self._make('Second { containmentMask: "mine" }')
    self.assertNotIsInstance(made, str, made)
    self.assertEqual(made.tab, 'mine')

  def test_what_a_property_holds(self) -> None:
    """Of the item a property holds as well."""
    made = self._make('Holder { bare.activeFocusOnTab: true }')
    self.assertNotIsInstance(made, str, made)
    self.assertTrue(made.held.activeFocusOnTab())
    made = self._make('Holder { item.activeFocusOnTab: true }')
    self.assertNotIsInstance(made, str, made)
    self.assertTrue(made.held.activeFocusOnTab())

  def test_an_item_of_qt_by_an_old_version(self) -> None:
    """Qt's own types stay as they are."""
    said = self._make('Q.Item { activeFocusOnTab: true }',
                      'import P255 1.0\nimport QtQuick 2.0 as Q')
    self.assertIn('is not available', str(said))
