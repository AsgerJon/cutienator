"""
TestLedgerP131Telling tests the classes of programs built on the two
classes of Qt whose objects each tell Qt themselves what they have, built
by hand on 2026-12-19 (the ledger's P131). A signal or slot of a program
gave the object an extra method list, handed to Qt in the place of its
own: QML read 'undefined' for every entry of a QQmlPropertyMap, and found
no method of the other program of a QDBusInterface. Now a map of such a
class is made on the list of its class, as Qt's constructor for derived
classes makes one, and an interface has a list built on what it tells
(the D-Bus part runs as a program of its own on a bus of its own:
'd_bus_p131_check.py'). What each test expects was first seen with Qt
6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from typing import Any, List

from worktoy.work_test import BaseTest

from cutienator.cute import Property, Signal, Slot
from cutienator.QtCore import QCoreApplication, QEvent, QObject, QUrl
from cutienator.QtQml import QQmlComponent, QQmlEngine, QQmlPropertyMap
from cutienator.QtWidgets import QApplication

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(os.path.dirname(HERE), 'src')


class Said(QQmlPropertyMap):
  """A map with a signal."""
  said = Signal(int)


class Hit(QQmlPropertyMap):
  """A map with a slot."""

  @Slot
  def twice(self, number: int) -> int:
    """Gives twice the number."""
    return number * 2


class Level(QQmlPropertyMap):
  """A map with a property, its signal, and its own 'updateValue'."""
  changed = Signal()

  def __init__(self, parent: QObject = None) -> None:
    """Makes it."""
    super().__init__(parent)
    self._level = 1
    self.updated = []  # type: List[str]

  @Property(int, notify=changed)
  def level(self) -> int:
    """The level."""
    return self._level

  @level.setter
  def level(self, level: int) -> None:
    """Sets it."""
    self._level = level
    self.changed.emit()

  def updateValue(self, key: str, input: Any) -> Any:
    """Notes the key QML set."""
    self.updated.append(key)
    return input


class Louder(Said):
  """Built on a class with a signal."""
  told = Signal(str)


class TestLedgerP131Telling(BaseTest):
  """Classes of programs built on QQmlPropertyMap and QDBusInterface."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application."""
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _make(self, text: str, **names: Any) -> Any:
    """Makes the object of a QML text, with objects handed over."""
    engine = QQmlEngine()
    for name, held in names.items():
      engine.rootContext().setContextProperty(name, held)
    component = QQmlComponent(engine)
    component.setData(('import QtQml\n%s' % text).encode(), QUrl())
    self.assertFalse(component.isError(), component.errorString())
    made = component.create()
    self.addCleanup(lambda: (engine, component, made) and None)
    return made

  @staticmethod
  def _read(made: Any, name: str) -> Any:
    """A property of what QML made, as Python reads it."""
    return made.property(name).value()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QQMLPROPERTYMAP  # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_signal_hides_nothing(self) -> None:
    """QML reads what is put into a map with a signal of a program, and
    hears the signal: it read 'undefined'."""
    own = Said()
    own.insert('name', 'first')
    made = self._make('QtObject { property var got: 0\n'
                      'property var n: own.name\n'
                      'property var c: Connections { target: own\n'
                      'function onSaid(n) { got = n } } }', own=own)
    own.insert('name', 'second')
    own.said.emit(7)
    self.assertEqual(self._read(made, 'n'), 'second')
    self.assertEqual(self._read(made, 'got'), 7)

  def test_slot_hides_nothing(self) -> None:
    """QML calls a slot of a program and reads the map beside it."""
    own = Hit()
    own.insert('name', 'first')
    made = self._make('QtObject { property var r: own.twice(4)\n'
                      'property var n: own.name }', own=own)
    self.assertEqual(self._read(made, 'r'), 8)
    self.assertEqual(self._read(made, 'n'), 'first')

  def test_written_from_qml(self) -> None:
    """QML sets an entry of the map and a property of the class: the map
    tells 'valueChanged' and asks 'updateValue', the setter runs. Before,
    the entry was not set."""
    own = Level()
    own.insert('name', 'first')
    changed = []  # type: List[str]
    own.valueChanged.connect(lambda key, given: changed.append(key))
    made = self._make('QtObject { property var l: own.level\n'
                      'Component.onCompleted: { own.level = 9;'
                      ' own.name = "set" } }', own=own)
    self.assertEqual(own.value('name').value(), 'set')
    self.assertEqual(changed, ['name'])
    self.assertEqual(own.updated, ['name'])
    self.assertEqual(own.level, 9)
    self.assertEqual(self._read(made, 'l'), 9)

  def test_class_on_class(self) -> None:
    """A class built on a class with a signal: both signals, the map, and
    the name of the class in its method list."""
    own = Louder()
    own.insert('name', 'n')
    got = []  # type: List[Any]
    own.said.connect(got.append)
    own.told.connect(got.append)
    made = self._make('QtObject { property var n: own.name\n'
                      'property var c: Connections { target: own\n'
                      'function onTold(t) { own.name = t } } }', own=own)
    own.said.emit(1)
    own.told.emit('x')
    self.assertEqual(self._read(made, 'n'), 'x')
    self.assertEqual(got, [1, 'x'])
    meta = own.metaObject()
    self.assertEqual(meta.className(), 'Louder')
    self.assertGreaterEqual(meta.indexOfProperty('name'), 0)
    self.assertEqual(list(own.keys()), ['name'])

  def test_two_classes(self) -> None:
    """Maps of two classes, each read by QML."""
    first, second = Said(), Hit()
    first.insert('name', 'one')
    second.insert('name', 'two')
    made = self._make('QtObject { property var a: first.name\n'
                      'property var b: second.name }', first=first,
                      second=second)
    self.assertEqual((self._read(made, 'a'), self._read(made, 'b')),
                     ('one', 'two'))

  def test_plain_map_as_before(self) -> None:
    """A map of Qt's class, and one of a class with nothing of a program,
    are made as before; the second is known by its name (P228)."""
    plain = QQmlPropertyMap()
    empty = type(QQmlPropertyMap)('Empty', (QQmlPropertyMap,), {})()
    for one, name in ((plain, 'QQmlPropertyMap'), (empty, 'Empty')):
      one.insert('name', 'n')
      self.assertEqual(one.metaObject().className(), name)
      self.assertTrue(one.inherits('QQmlPropertyMap'))
      made = self._make('QtObject { property var n: own.name }', own=one)
      self.assertEqual(self._read(made, 'n'), 'n')

  def test_removed(self) -> None:
    """A map of a class removed by Qt is told of, and many are made."""
    holder = QObject()
    own = Said(holder)
    own.insert('name', 'n')
    gone = []  # type: List[int]
    own.destroyed.connect(lambda *_: gone.append(1))
    own.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.assertEqual(gone, [1])
    with self.assertRaises(RuntimeError):
      own.value('name')
    more = [Said() for _ in range(200)]
    for one in more:
      one.insert('k', 1)
    self.assertEqual(more[-1].value('k').value(), 1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  QDBUSINTERFACE # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_d_bus(self) -> None:
    """Every check of 'd_bus_p131_check.py' passes, on a bus of its own;
    what it printed is the message when one does not."""
    if not shutil.which('dbus-run-session'):
      self.skipTest('needs dbus-run-session')
    environment = dict(os.environ)
    environment['QT_QPA_PLATFORM'] = 'offscreen'
    environment['DBUS_SYSTEM_BUS_ADDRESS'] = 'unix:path=/nonexistent'
    environment['PYTHONPATH'] = os.pathsep.join(
        [SOURCE, *filter(None, [environment.get('PYTHONPATH', '')])])
    done = subprocess.run(
        ('dbus-run-session', '--', sys.executable, '-B',
         os.path.join(HERE, 'd_bus_p131_check.py')),
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        universal_newlines=True, timeout=180, env=environment)
    self.assertEqual(done.returncode, 0, done.stdout)
