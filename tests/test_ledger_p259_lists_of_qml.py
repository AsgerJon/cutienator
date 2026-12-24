"""
Ledger P259: a list or an object QML writes into a property of 'object' is a
list or a dict, as in a slot. It was a closed QVariant.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import Any
from unittest import SkipTest, TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QObject, QUrl, QVariant  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA
from cutienator.cute import CuteValue, Property, Signal, Slot  # NOQA
from cutienator.occult import Rituals  # NOQA


class TestListsOfQml(TestCase):
  """One host, and what is written into it."""

  @classmethod
  def setUpClass(cls) -> None:
    """The class is a type of QML."""
    if 'QtQml' not in Rituals.getInstalledParts():
      raise SkipTest('QtQml is not here')
    from cutienator.QtQml import QQmlEngine, qmlRegisterType
    cls.app = QApplication.instance() or QApplication([])

    class Host(QObject):
      """Holds anything."""

      changed = Signal()

      def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self.held, self.handed = None, []

      @Property(object, notify=changed)
      def held_(self) -> Any:
        """What it holds."""
        return self.held

      @held_.setter
      def held_(self, value: Any) -> None:
        self.held = value
        self.changed.emit()

      @Slot(object)
      def take(self, value: Any) -> None:
        """The same by a slot."""
        self.handed.append(value)

    qmlRegisterType(Host, 'Lists', 1, 0, 'Host')
    cls.engine = QQmlEngine()

  def _made(self, text: str) -> Any:
    """Makes a host of QML with a value."""
    from cutienator.QtQml import QQmlComponent
    part = QQmlComponent(self.engine)
    source = 'import QtQml\nimport Lists\nHost { %s }' % text
    part.setData(source.encode(), QUrl())
    made = part.create()
    self.assertIsNotNone(made, part.errorString())
    self.part = part
    return made

  def test_lists_and_objects(self) -> None:
    """Of plain things, one inside of the other too."""
    for text, wanted in (
        ('[1, 2.5, "a", true, null]', [1, 2.5, 'a', True, None]),
        ('[]', []), ('({})', {}), ('({a: 1, b: [2, {c: "d"}]})',
                                   {'a': 1, 'b': [2, {'c': 'd'}]})):
      with self.subTest(text=text):
        made = self._made(
            'held_: %s; Component.onCompleted: take(held_)' % text)
        self.assertEqual(made.held, wanted)
        self.assertIs(type(made.held), type(wanted))
        self.assertEqual(made.handed, [wanted])

  def test_a_function(self) -> None:
    """It can be called, an array holding one is a list."""
    value = self.engine.evaluate('(function(a, b) { return a + b })')
    held = CuteValue.fromScript(QVariant.fromValue(value))
    self.assertEqual(type(held).__name__, 'QJSValue')
    self.assertTrue(held.isCallable())
    listed = self.engine.evaluate('[1, [2, 3]]')
    self.assertEqual(
        CuteValue.fromScript(QVariant.fromValue(listed)), [1, [2, 3]])

  def test_plain_ones(self) -> None:
    """As before."""
    for text, wanted in (('5', 5), ('"a"', 'a'), ('null', None),
                         ('undefined', None), ('true', True)):
      with self.subTest(text=text):
        self.assertEqual(self._made('held_: %s' % text).held, wanted)

  def test_a_circle(self) -> None:
    """An object that holds itself comes to an end."""
    made = self._made(
        'Component.onCompleted: { var a = {n: 1}; a.me = a; held_ = a }')
    self.assertEqual(made.held['n'], 1)
