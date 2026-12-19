"""
TestLedgerP167Beyond tests what a C++ object has beyond its cute class, above
all what QML wrote into it, on the Python object, as it is since 2026-12-17
(the ledger's P167): 'item.start()', 'item.told.connect(f)', 'item.count' and
'item.count = 5'; and a signal connected to one Qt alone emits (P168).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import inspect
import os
import sys
import tempfile
import threading
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.work_test import BaseTest

from cutienator.cute import Property, Signal, Slot
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

ITEM = """
import QtQuick
Item {
  id: root
  signal told(int x)
  signal bare()
  signal loose(var x)
  signal words(string s)
  signal thing(Item what)
  signal numbers(list<int> all)
  property int count: 3
  property int twice: count * 2
  property string title: "a"
  property real share: 0.5
  property var any: [1, {b: 2}]
  property color tint: "red"
  property Item inner: text
  property list<int> all: [1, 2]
  property list<Item> kids: [text]
  readonly property int fixed: 7
  property int width2: 5
  function start() { count += 1 }
  function add(a, b) { return a + b }
  function typed(a: int, b: string): string { return b + a }
  function optional(a, b = 2) { return a + b }
  function nothing() {}
  function say() {
    told(7); bare(); loose([1, {a: 2}]); words("w"); thing(root)
    numbers([1, 2])
  }
  Text { id: text; text: "hello"; property int deep: 5 }
}
"""
CONTROLS = """
import QtQuick
import QtQuick.Controls.Basic
Column {
  property alias button: b
  property alias slider: s
  property alias field: f
  Button { id: b; text: "Go" }
  Slider { id: s; from: 0; to: 10 }
  TextField { id: f }
}
"""


class TestLedgerP167Beyond(BaseTest):
  """Tests of what an object has beyond its cute class."""

  #@ HELPERS

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    for partName in ('QtWidgets', 'QtQuick'):
      if partName not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % partName)
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('another test made another application')

  def _view(self, text: str) -> Any:
    """Gives the view of a QML file of a text, held by the test."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQuick import QQuickView
    folder = tempfile.TemporaryDirectory()
    self.addCleanup(folder.cleanup)
    path = os.path.join(folder.name, 'item.qml')
    with open(path, 'w', encoding='utf-8') as out:
      out.write(text)
    self.view = QQuickView()
    self.view.setSource(QUrl.fromLocalFile(path))
    return self.view

  def _item(self, text: str = ITEM) -> Any:
    """Gives the object QML makes of a text."""
    view = self._view(text)
    item = view.rootObject()
    if item is None:
      raise SkipTest('QML could not make it here: %s' % '; '.join(
          str(error.toString()) for error in view.errors()))
    return item

  #@ FUNCTIONS

  def test_function(self) -> None:
    """A function written in QML is called and gives its value."""
    item = self._item()
    self.assertIsNone(item.start())
    self.assertEqual(item.property('count').value(), 4)
    self.assertEqual(item.add(3, 4), 7)
    self.assertEqual(item.add('a', 'b'), 'ab')
    self.assertEqual(item.typed(3, 'x'), 'x3')
    self.assertIsNone(item.nothing())
    #  None is JavaScript's 'undefined', which takes the default.
    self.assertEqual(item.optional(1, None), 3)

  def test_function_refuses(self) -> None:
    """Arguments no form takes raise, and the message says the forms."""
    item = self._item()
    for name, args in (('add', (3,)), ('add', ()), ('start', (1,)),
                       ('typed', ('x', 3)), ('add', (object(), 1))):
      with self.subTest(name=name, args=args):
        with self.assertRaises(TypeError) as caught:
          getattr(item, name)(*args)
    with self.assertRaises(TypeError) as caught:
      item.typed('x', 3)
    self.assertIn('typed(int,QString)', str(caught.exception))

  def test_function_as_one_of_python(self) -> None:
    """It is a method: the same at each read, with the names of its
    parameters."""
    item = self._item()
    self.assertEqual(item.add, item.add)
    self.assertIs(item.add.__self__, item)
    self.assertEqual(item.add.__name__, 'add')
    names = list(inspect.signature(item.add).parameters)
    self.assertEqual(names, ['a', 'b'])
    self.assertIn('add(QVariant,QVariant)', item.add.__doc__)

  #@ SIGNALS

  def test_signal(self) -> None:
    """A signal written in QML hands a function its values as Python has
    them."""
    item, heard = self._item(), []
    for name in ('told', 'bare', 'loose', 'words', 'thing', 'numbers'):
      self.assertIsInstance(getattr(item, name), Signal)
      getattr(item, name).connect(
          lambda *args, name=name: heard.append((name, args)))
    item.say()
    self.assertEqual(heard[:4], [
        ('told', (7,)), ('bare', ()), ('loose', ([1, {'a': 2}],)),
        ('words', ('w',))])
    self.assertIs(heard[4][1][0], item)
    self.assertEqual(heard[5], ('numbers', ([1, 2],)))

  def test_signal_emitted(self) -> None:
    """'emit' makes each argument what the signal takes."""
    item, heard = self._item(), []
    item.told.connect(heard.append)
    item.told.emit(5)
    item.told.emit(6.0)
    self.assertEqual(heard, [5, 6])
    for args in ((), ('a',), (1, 2), (2 ** 40,)):
      with self.subTest(args=args):
        with self.assertRaises(TypeError):
          item.told.emit(*args)

  def test_signal_connected(self) -> None:
    """To a method, a function of Qt, another signal; and disconnected."""
    from cutienator.QtCore import QMetaMethod, QObject
    from cutienator.QtWidgets import QLabel, QSpinBox

    class Own(QObject):
      """Hears."""

      def __init__(self) -> None:
        """Nothing heard yet."""
        QObject.__init__(self)
        self.heard = []

      def take(self, number: int) -> None:
        """Takes the number."""
        self.heard.append(number)

      def none(self) -> None:
        """Takes nothing."""
        self.heard.append('none')

    item, own = self._item(), Own()
    spin, label = QSpinBox(), QLabel()
    item.told.connect(own.take)
    item.told.connect(own.none)
    item.told.connect(spin.setValue)
    item.loose.connect(label.setText)
    item.told.emit(8)
    item.loose.emit('hi')
    self.assertEqual(own.heard, [8, 'none'])
    self.assertEqual((spin.value(), label.text()), (8, 'hi'))
    self.assertTrue(item.told.disconnect(own.take))
    self.assertFalse(item.told.disconnect(own.take))
    item.told.emit(9)
    self.assertEqual(own.heard, [8, 'none', 'none'])
    method = QMetaMethod.fromSignal(item.told)
    self.assertEqual(method.methodSignature().data(), b'told(int)')
    self.assertIsInstance(item.told[int], Signal)

  def test_connected_to_it(self) -> None:
    """A signal of Qt calls a function written in QML, with as many
    arguments as it takes, and emits a signal written there."""
    from cutienator.QtWidgets import QPushButton
    item, button, heard = self._item(), QPushButton(), []
    item.bare.connect(lambda: heard.append('bare'))
    button.clicked.connect(item.start)
    button.clicked.connect(item.bare)
    button.click()
    self.assertEqual((item.count, heard), (4, ['bare']))
    self.assertTrue(button.clicked.disconnect(item.start))
    button.click()
    self.assertEqual((item.count, heard), (4, ['bare', 'bare']))

  def test_python_side_gone(self) -> None:
    """The connections go on where the Python object went and the C++ one
    stays."""
    from cutienator.QtCore import QTimer
    view, timer, heard = self._view(ITEM), QTimer(), []
    timer.timeout.connect(view.rootObject().start)
    view.rootObject().told.connect(heard.append)
    gc.collect()
    timer.timeout.emit()
    self.assertEqual(view.rootObject().count, 4)
    view.rootObject().say()
    self.assertEqual(heard, [7])

  def test_other_thread(self) -> None:
    """A signal emitted in another thread is heard in that of the
    receiver."""
    item, heard = self._item(), []
    item.told.connect(lambda number: heard.append(
        (number, threading.current_thread() is threading.main_thread())))
    other = threading.Thread(target=lambda: item.told.emit(1))
    other.start()
    other.join()
    self.assertEqual(heard, [])
    self.app.processEvents()
    self.assertEqual(heard, [(1, True)])

  #@ PROPERTIES

  def test_property_read(self) -> None:
    """A property written in QML is read as Python has it."""
    item = self._item()
    self.assertEqual(
        (item.count, item.twice, item.title, item.share, item.fixed),
        (3, 6, 'a', 0.5, 7))
    self.assertEqual((item.any, item.all), ([1, {'b': 2}], [1, 2]))
    self.assertEqual(item.tint.name(), '#ff0000')
    self.assertEqual((item.inner.text, item.inner.deep), ('hello', 5))
    #  A list of QML is a QQmlListProperty since P130 (2026-12-19).
    from cutienator.QtQml import QQmlListProperty
    self.assertIsInstance(item.kids, QQmlListProperty)
    self.assertEqual(len(item.kids), 1)

  def test_property_set(self) -> None:
    """It is set in QML, not on the Python object, and a binding on it
    goes on."""
    from cutienator.QtGui import QColor
    item, heard = self._item(), []
    item.countChanged.connect(lambda: heard.append(item.count))
    item.count = 5
    self.assertEqual(item.property('count').value(), 5)
    self.assertNotIn('count', vars(item))
    self.assertEqual((item.twice, heard), (10, [5]))
    item.title, item.share, item.any = 'b', 2, {'c': [1]}
    self.assertEqual((item.title, item.share), ('b', 2.0))
    self.assertEqual(item.any, {'c': [1]})
    item.all = [3, 4]
    self.assertEqual(item.all, [3, 4])
    self.assertEqual([*item.property('all').value()], [3, 4])
    item.tint = QColor('blue')
    self.assertEqual(item.tint.name(), '#0000ff')
    item.inner = None
    self.assertIsNone(item.inner)

  def test_property_refuses(self) -> None:
    """A value the property does not take raises and changes nothing."""
    from cutienator.QtCore import QObject
    item = self._item()
    for name, value in (('count', 'a'), ('count', 5.5), ('count', None),
                        ('count', 2 ** 40), ('title', 5), ('all', ['a']),
                        ('inner', QObject())):
      with self.subTest(name=name, value=value):
        before = item.property(name).value()
        with self.assertRaises(TypeError):
          setattr(item, name, value)
        after = item.property(name).value()
        self.assertIn(type(after), (type(before), type(item)))
        self.assertNotIn(name, vars(item))
    self.assertEqual((item.count, item.title), (3, 'a'))
    with self.assertRaises(AttributeError):
      item.fixed = 8
    self.assertEqual(item.fixed, 7)

  #@ WHAT STAYS AS IT WAS

  def test_own_names_first(self) -> None:
    """What the cute class has and what a program set come first."""
    from cutienator.QtWidgets import QLabel, QWidget
    item = self._item()
    self.assertEqual(item.width(), 0.0)
    item.note = 'mine'
    self.assertEqual((item.note, vars(item)['note']), ('mine', 'mine'))

    class Own(QWidget):
      """Has attributes of names of Qt's properties."""

      def __init__(self) -> None:
        """Before and after there is a C++ object."""
        self.early = 1
        QWidget.__init__(self)
        self.visible, self.enabled = 'mine', 5

    own, label = Own(), QLabel('a')
    self.assertEqual((own.early, own.visible, own.enabled), (1, 'mine', 5))
    self.assertTrue(own.isEnabled())
    label.visible = 'mine'
    self.assertEqual((label.visible, label.isVisible()), ('mine', False))

  def test_no_such_name(self) -> None:
    """A name nothing has raises Python's own AttributeError."""
    from cutienator.QtCore import QObject
    from cutienator.QtWidgets import QLabel

    class Own(QObject):
      """Has a property that fails."""

      @property
      def broken(self) -> Any:
        """Reads what is not there."""
        return self.nowhere

    for target in (self._item(), QLabel(), QObject(), Own()):
      self.assertFalse(hasattr(target, 'nope'))
      with self.assertRaises(AttributeError) as caught:
        _ = target.nope
      self.assertEqual(
          str(caught.exception), "'%s' object has no attribute 'nope'" % (
              type(target).__name__))
    with self.assertRaises(AttributeError) as caught:
      _ = Own().broken
    self.assertIn('nowhere', str(caught.exception))
    #  Qt's own properties are functions, as in C++.
    self.assertFalse(hasattr(QLabel(), 'enabled'))

  def test_object_gone(self) -> None:
    """Once Qt has removed the object, what QML wrote went with it."""
    from cutienator.QtCore import QUrl
    item = self._item()
    start, told = item.start, item.told
    self.view.setSource(QUrl())
    self.app.processEvents()
    self.assertFalse(hasattr(item, 'start'))
    with self.assertRaises(AttributeError) as caught:
      item.start()
    self.assertIn('Qt has removed', str(caught.exception))
    with self.assertRaises(RuntimeError):
      start()
    with self.assertRaises(RuntimeError):
      told.emit(5)

  def test_slot_of_a_gone_side(self) -> None:
    """A slot of a program whose Python object is gone is refused as
    before, and does not call itself."""
    from cutienator.QtCore import QObject

    class Own(QObject):
      """Has a slot."""

      @Slot(int)
      def work(self, number: int) -> None:
        """Never called here."""

    own = Own()
    plain = QObject._cuteAnew(own._addressAs('QObject'))
    self.assertIs(type(plain), QObject)
    with self.assertRaises(RuntimeError):
      plain.work(3)

  #@ ITS LIKE

  def test_controls(self) -> None:
    """A Button of Qt Quick Controls, which no cute class stands for."""
    root, heard = self._item(CONTROLS), []
    button, slider, field = root.button, root.slider, root.field
    self.assertEqual(button.text, 'Go')
    button.text = 'Stop'
    self.assertEqual(button.property('text').value(), 'Stop')
    button.clicked.connect(lambda: heard.append('clicked'))
    button.click()
    slider.valueChanged.connect(lambda: heard.append(slider.value))
    slider.value = 7
    self.assertEqual(heard, ['clicked', 7.0])
    field.text = 'typed'
    field.selectAll()
    self.assertEqual(field.selectedText, 'typed')

  def test_class_of_a_program(self) -> None:
    """QML writes into an object of a class of Python it made."""
    from cutienator.QtQml import qmlRegisterType
    from cutienator.QtQuick import QQuickItem

    class PageOfP167(QQuickItem):
      """A type of QML."""

      def __init__(self, parent: Any = None) -> None:
        """Sets an attribute QML has a property of the name of."""
        QQuickItem.__init__(self, parent)
        self.count = 'python'

      @Property(int)
      def size(self) -> int:
        """A property of Python."""
        return 5

    qmlRegisterType(PageOfP167, 'MineP167', 1, 0, 'PageOfP167')
    page, heard = self._item('''
import QtQuick
import MineP167
PageOfP167 {
  property int total: 3
  property int count: 9
  signal grown(int x)
  function grow() { total += 1; grown(total) }
}'''), []
    self.assertIsInstance(page, PageOfP167)
    page.total = 8
    page.grown.connect(heard.append)
    page.grow()
    self.assertEqual((heard, page.total), ([9], 9))
    self.assertEqual((page.count, page.size), ('python', 5))
    self.assertEqual(page.property('count').value(), 9)

  def test_signal_qt_alone_emits(self) -> None:
    """P168: a signal connected to one Qt alone emits gives it as many
    arguments as it takes."""
    from cutienator.QtCore import QTimer
    from cutienator.QtWidgets import QPushButton
    button, timer, heard = QPushButton(), QTimer(), []
    timer.timeout.connect(lambda: heard.append(1))
    button.clicked.connect(timer.timeout)
    button.click()
    self.assertEqual(heard, [1])
