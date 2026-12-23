"""
Ledger P254: a property of a program that holds an object tells Qt the class
of it, as in C++. 'Host { shoe.size: 12 }' in QML sets the size of the shoe
of a Host, and an object of another class is refused.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import Any, List
from unittest import SkipTest, TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QAbstractItemModel, QMetaType, QObject  # NOQA
from cutienator.QtCore import QStringListModel, QTimer, QUrl  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA
from cutienator.cute import Property, Signal, Slot  # NOQA
from cutienator.occult import Rituals  # NOQA


class Shoe(QObject):
  """What a property holds."""

  sizeChanged = Signal(int)
  __size__ = 1

  @Property(int, notify=sizeChanged)
  def size(self) -> int:
    """The size."""
    return self.__size__

  @size.setter
  def size(self, size: int) -> None:
    self.__size__ = size
    self.sizeChanged.emit(size)


class Boot(Shoe):
  """A shoe."""


class Host(QObject):
  """Has a shoe and a timer."""

  shoeChanged = Signal(Shoe)

  def __init__(self, *args: Any) -> None:
    super().__init__(*args)
    self.held, self.clock = Shoe(), QTimer()

  @Property(Shoe, notify=shoeChanged)
  def shoe(self) -> Shoe:
    """The shoe."""
    return self.held

  @shoe.setter
  def shoe(self, shoe: Shoe) -> None:
    self.held = shoe
    self.shoeChanged.emit(shoe)

  @Property(QTimer, constant=True)
  def timer(self) -> QTimer:
    """An object of a class of Qt."""
    return self.clock

  @Property(QObject)
  def anything(self) -> QObject:
    """An object of any class."""
    return self.held


class Deep(QObject):
  """Holds a Host."""

  def __init__(self, *args: Any) -> None:
    super().__init__(*args)
    self.held = Host()

  @Property(Host)
  def host(self) -> Host:
    """The host."""
    return self.held


class Node(QObject):
  """Holds one of its own kind."""

  def __init__(self, *args: Any) -> None:
    super().__init__(*args)
    self.held, self.count = None, 0

  @Property(int)
  def number(self) -> int:
    """A number."""
    return self.count

  @number.setter
  def number(self, number: int) -> None:
    self.count = number

  def _getChild(self) -> 'Node':
    return self.held

  def _setChild(self, child: Any) -> None:
    self.held = child

  child = Property(None, _getChild, _setChild)


def _types(held: QObject) -> List[str]:
  """The types the class of an object says of its own properties."""
  meta = held.metaObject()
  return [meta.property(i).typeName()
          for i in range(meta.propertyOffset(), meta.propertyCount())]


class TestWhatItTells(TestCase):
  """What Qt is told, and what is refused."""

  def test_the_types(self) -> None:
    """That of a class of Qt by its name, that of a class of the program
    with a number, and QObject as it was."""
    shoe, timer, anything = _types(Host())
    self.assertRegex(shoe, r'^Shoe_\d+\*$')
    self.assertEqual((timer, anything), ('QTimer*', 'QObject*'))
    self.assertRegex(_types(Node())[1], r'^Node_\d+\*$')

  def test_two_of_one_name(self) -> None:
    """Two classes of one name are two."""

    def make() -> type:
      """Gives a class."""

      class Same(QObject):
        """One of two."""

      return Same

    first, second = make(), make()
    self.assertNotEqual(Signal.findObjectType(first),
                        Signal.findObjectType(second))
    self.assertEqual(Signal.findObjectType(first),
                     Signal.findObjectType(first))

  def test_by_name(self) -> None:
    """'setProperty' takes a shoe, one of a class built on it and None, and
    refuses another object: the property is left as it was."""
    host, shoe, boot = Host(), Shoe(), Boot()
    self.assertTrue(host.setProperty('shoe', shoe))
    self.assertIs(host.held, shoe)
    self.assertIs(host.property('shoe').value(), shoe)
    self.assertFalse(host.setProperty('shoe', QTimer()))
    self.assertIs(host.held, shoe)
    self.assertTrue(host.setProperty('shoe', boot))
    self.assertIs(host.held, boot)
    meta = host.metaObject()
    prop = meta.property(meta.indexOfProperty('shoe'))
    self.assertFalse(prop.write(host, QObject()))
    self.assertIs(host.held, boot)
    self.assertTrue(host.setProperty('shoe', None))
    self.assertIsNone(host.held)

  def test_told_by_the_signal_of_a_base(self) -> None:
    """Its signal hands over the shoe and is in another list: Qt finds it by
    its argument, a QObject."""

    class Own(Host):
      """Has another property its base tells of."""

      @Property(Shoe, notify=Host.shoeChanged)
      def other(self) -> Shoe:
        """The shoe again."""
        return self.held

    self.assertEqual(_types(Own()), ['QObject*'])


class TestHintsInQuotes(TestCase):
  """With 'from __future__ import annotations' they are read twice."""

  def test_of_a_slot(self) -> None:
    """What it takes and what it gives."""

    class Own(QObject):
      """Has a slot."""

      @Slot
      def twice(self, number: 'int', shoe: 'Shoe') -> 'float':
        """Twice a number."""
        return 2.0 * number

    meta = Own().metaObject()
    method = meta.method(meta.methodOffset())
    self.assertEqual(
        method.methodSignature(), b'twice(qlonglong,QObject*)')
    self.assertEqual(method.returnType(), QMetaType.fromType(float).id())


class TestInQml(TestCase):
  """What QML makes of it."""

  @classmethod
  def setUpClass(cls) -> None:
    """The classes are types of QML."""
    if 'QtQuick' not in Rituals.getInstalledParts():
      raise SkipTest('QtQuick is not here')
    from cutienator.QtQml import qmlRegisterType
    cls.app = QApplication.instance() or QApplication([])
    for one in (Shoe, Boot, Host, Deep, Node):
      qmlRegisterType(one, 'P254', 1, 0, one.__name__)

  def setUp(self) -> None:
    """Each test has an engine."""
    from cutienator.QtQml import QQmlEngine
    self.engine = QQmlEngine()

  def _make(self, text: str) -> Any:
    """Makes the object of a text, or gives what QML says of it."""
    from cutienator.QtQml import QQmlComponent
    component = QQmlComponent(self.engine)
    component.setData(
        ('import QtQuick\nimport P254\n' + text).encode(), QUrl())
    if component.isError():
      return component.errorString()
    return component.create()

  def test_grouped(self) -> None:
    """Both ways to write it, one inside another, and a binding."""
    self.assertEqual(self._make('Host { shoe.size: 12 }').held.size, 12)
    self.assertEqual(self._make('Host { shoe { size: 13 } }').held.size, 13)
    self.assertEqual(
        self._make('Host { timer.interval: 77 }').clock.interval(), 77)
    self.assertEqual(
        self._make('Deep { host.shoe.size: 14 }').held.held.size, 14)
    made = self._make('Host { property int one: 3; shoe.size: one + 1 }')
    self.assertEqual(made.held.size, 4)
    made.setProperty('one', 5)
    self.assertEqual(made.held.size, 6)

  def test_an_object_given(self) -> None:
    """One of the class or of one built on it, and no other."""
    self.assertEqual(
        self._make('Host { shoe: Shoe { size: 4 } }').held.size, 4)
    self.assertIsInstance(self._make('Host { shoe: Boot {} }').held, Boot)
    self.assertIsNone(self._make('Host { shoe: null }').held)
    said = self._make('Host { shoe: Item {} }')
    self.assertIn('Cannot assign object of type "Item"', said)
    self.assertIn('Cannot assign', self._make('Host { shoe: Host {} }'))

  def test_a_class_qml_was_not_told_of(self) -> None:
    """The class a property holds is no type of QML, that of the object is
    one; so for a class of Qt, for one inside another, and for a list."""
    from cutienator.QtQml import QQmlListProperty, qmlRegisterType

    class Person(QObject):
      """No type of QML."""

      def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self.held = None  # type: Any

      @Property(QTimer)
      def clock(self) -> QTimer:
        """A class of Qt QML does not know."""
        return self.held

      @clock.setter
      def clock(self, clock: QTimer) -> None:
        self.held = clock

    class Boy(Person):
      """One."""

    class Clock(QTimer):
      """One."""

    class Party(QObject):
      """One."""

      def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self.first, self.others = None, []  # type: Any, List[Person]

      @Property(Person)
      def host(self) -> Person:
        """The host."""
        return self.first

      @host.setter
      def host(self, host: Person) -> None:
        self.first = host

      @Property(QQmlListProperty[Person])
      def guests(self) -> List[Person]:
        """The guests."""
        return self.others

    for one in (Party, Boy, Clock):
      qmlRegisterType(one, 'P254', 1, 0, one.__name__)
    party = self._make('''Party { host: Boy { clock: Clock { interval: 5 } }
        guests: [Boy {}, Boy {}] }''')
    self.assertIsInstance(party, Party, party)
    self.assertIsInstance(party.first, Boy)
    self.assertEqual(party.first.held.interval(), 5)
    self.assertEqual(len(party.others), 2)
    self.assertIn('Cannot assign', self._make('Party { host: Clock {} }'))
    qmlRegisterType(Person, 'P254', 1, 0, 'Person')
    self.assertIsInstance(self._make('Party { host: Person {} }').first,
                          Person)

  def test_its_own_kind(self) -> None:
    """A class that holds one of its own."""
    made = self._make('''Node { number: 1
        child: Node { number: 2; child: Node { number: 3 } } }''')
    self.assertEqual(made.held.held.count, 3)

  def test_a_class_qml_does_not_know(self) -> None:
    """It need not be registered."""

    class Plain(QObject):
      """A class of the program."""

    class Holder(QObject):
      """Holds one."""

      held = None  # type: Any

      @Property(Plain)
      def plain(self) -> Plain:
        """The one."""
        return self.held

      @plain.setter
      def plain(self, plain: Plain) -> None:
        self.held = plain

    holder, plain = Holder(), Plain()
    self.engine.rootContext().setContextProperty('holder', holder)
    self.engine.rootContext().setContextProperty('plain', plain)
    self._make('Item { Component.onCompleted: holder.plain = plain }')
    self.assertIs(holder.held, plain)
    self._make('Item { Component.onCompleted: holder.plain = null }')
    self.assertIsNone(holder.held)

  def test_a_model(self) -> None:
    """A view takes the model a property holds."""

    class Words(QObject):
      """Holds a model."""

      def __init__(self) -> None:
        super().__init__()
        self.words = QStringListModel(['a', 'b', 'c'])

      @Property(QAbstractItemModel, constant=True)
      def model(self) -> QAbstractItemModel:
        """The model."""
        return self.words

    words = Words()
    self.engine.rootContext().setContextProperty('words', words)
    made = self._make('''ListView { model: words.model
        delegate: Item {} property int got: count }''')
    self.assertEqual(made.property('got'), 3)
