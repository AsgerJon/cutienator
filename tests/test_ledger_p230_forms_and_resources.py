"""
The ledger's P230: what Qt's own tools write as Python, and what PySide6's
example programs do: resources of 'rcc', a signal of any class of Python, a
list and a dict of Qt used as Python's own, and a graph with no OpenGL.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import subprocess
import sys
import unittest
from pathlib import Path
from typing import Any, List, NamedTuple, Optional, Union

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator import QtCore  # NOQA
from cutienator.cute import Property, Signal, Slot  # NOQA
from cutienator.QtCore import QCoreApplication, QFile, QHash  # NOQA
from cutienator.QtCore import QIODevice, QList, QMap  # NOQA
from cutienator.QtCore import QObject, QPoint, QPointF  # NOQA
from cutienator.QtCore import QResource, Qt, QStringList  # NOQA

#  What 'rcc -g python' of Qt 6.12 writes of two files, ':/p230/a.txt' and
#  ':/p230/long.txt', the second compressed.
DATA = (b'\x00\x00\x00\x05hello\x00\x00\x00\x16(\xb5/\xfd`\xe8\x02e\x00\x00('
        b'word \x01\x00\xe0Q\x15-')
NAME = (b'\x00\x04\x00\x075`\x00p\x002\x003\x000\x00\x05\x00d[\xf4\x00a\x00.'
        b'\x00t\x00x\x00t\x00\x08\x06JU\x94\x00l\x00o\x00n\x00g\x00.\x00t'
        b'\x00x\x00t')
TREE = (b'\x00\x00\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00\x00\x01'
        b'\x00\x00\x00\x00\x00\x00\x00\x00'
        b'\x00\x00\x00\x00\x00\x02\x00\x00\x00\x02\x00\x00\x00\x02'
        b'\x00\x00\x00\x00\x00\x00\x00\x00'
        b'\x00\x00\x00\x0e\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00'
        b'\x00\x00\x01\xa2\xa0\xef\xba\xb8'
        b'\x00\x00\x00\x1e\x00\x04\x00\x00\x00\x01\x00\x00\x00\x09'
        b'\x00\x00\x01\xa2\xa0\xef\xba\xb9')


def read(name: str) -> bytes:
  """Gives what is in a file."""
  file = QFile(name)
  if not file.open(QIODevice.OpenModeFlag.ReadOnly):
    return b''
  return bytes(file.readAll())


class _Tests(unittest.TestCase):
  """What the tests below share."""

  @classmethod
  def setUpClass(cls) -> None:
    """Queued calls need an application."""
    cls.app = QCoreApplication.instance() or QCoreApplication(['p230'])


class TestResources(_Tests):
  """'import resources_rc', as 'rcc -g python' writes it."""

  def test_registered_and_ended(self) -> None:
    """Both files are there, once, until they are taken back."""
    self.assertEqual(read(':/p230/a.txt'), b'')
    for _ in range(2):
      self.assertTrue(QtCore.qRegisterResourceData(3, TREE, NAME, DATA))
    self.assertEqual(read(':/p230/a.txt'), b'hello')
    self.assertEqual(read(':/p230/long.txt'), b'word ' * 200)
    file = QFile(':/p230/a.txt')
    file.open(QIODevice.OpenModeFlag.ReadOnly)
    self.assertTrue(QtCore.qUnregisterResourceData(3, TREE, NAME, DATA))
    gc.collect()
    self.assertEqual(bytes(file.readAll()), b'hello')
    self.assertEqual(read(':/p230/a.txt'), b'')
    self.assertTrue(QtCore.qUnregisterResourceData(3, TREE, NAME, DATA))
    self.assertFalse(QtCore.qRegisterResourceData(4, TREE, NAME, DATA))
    self.assertFalse(QtCore.qUnregisterResourceData(4, TREE, NAME, DATA))

  def test_tables_that_are_not_whole(self) -> None:
    """A number that leads out of a table is seen before Qt follows it."""
    def changed(place: int, value: bytes) -> bytes:
      """The tree with other bytes at a place."""
      return TREE[:place] + value + TREE[place + len(value):]

    for tree, name, data in (
        (TREE[:-9], NAME, DATA), (TREE, NAME[:-6], b''),
        (changed(6, b'\x00\x00\x40\x00'), NAME, DATA),
        (changed(10, b'\x00\x00\x00\x00'), NAME, DATA),
        (changed(22, b'\x00\x01\x00\x00'), NAME, DATA),
        (changed(54, b'\x00\x00\x40\x00'), NAME, DATA),
        (b'', NAME, DATA), (TREE, NAME, DATA[:-1] + b'')):
      with self.subTest(sizes=(len(tree), len(name), len(data))):
        given = QtCore.qRegisterResourceData(3, tree, name, data)
        if given:
          #  What follows a table is the next one: it is inside at least.
          self.assertTrue(QtCore.qUnregisterResourceData(
              3, tree, name, data))
    self.assertFalse(QtCore.qRegisterResourceData(
        3, changed(6, b'\x00\x00\x40\x00'), NAME, DATA))
    self.assertFalse(QtCore.qRegisterResourceData(
        3, changed(54, b'\x00\x00\x40\x00'), NAME, DATA))
    joined = b'qres' + b'\x00\x00\x00\x03' + b'\x00\x00\x00\x18' * 3 + (
        b'\x00' * 4) + b'\xff' * 40
    self.assertFalse(QResource.registerResource(joined))


class TestClassesOfPython(_Tests):
  """'Signal(Task)', a slot and a property of a class of Python."""

  class Task:
    """A class of the program."""

    def __init__(self, name: str) -> None:
      self.name = name

  class Pair(NamedTuple):
    """Built on a tuple, which Qt would take for a list."""
    one: int
    other: int

  def test_signals_and_slots(self) -> None:
    """The very objects arrive, at once and queued, and None."""
    Task, Pair = self.Task, self.Pair
    got = []  # type: List[Any]

    class Sender(QObject):
      """Tells of them."""
      made = Signal(Task)
      paired = Signal(Pair, Path)

      @Slot(Task)
      def take(self, task) -> None:
        """Found by its name."""
        got.append(task)

    sender, task = Sender(), Task('a')
    sender.made.connect(got.append)
    sender.made.connect(sender.take)
    sender.made.connect(got.append, Qt.ConnectionType.QueuedConnection)
    sender.made.emit(task)
    self.assertTrue(got[0] is got[1] is task)
    self.app.processEvents()
    self.assertIs(got[2], task)
    del got[:]
    sender.made.emit(None)
    self.assertEqual(got, [None, None])
    self.app.processEvents()
    del got[:]
    sender.paired.connect(lambda *given: got.extend(given))
    sender.paired.emit(Pair(1, 2), Path('a'))
    self.assertEqual(got, [(1, 2), Path('a')])
    self.assertIsInstance(got[0], Pair)
    for wrong in (5, 'a', Path('a')):
      with self.assertRaises(TypeError):
        sender.made.emit(wrong)

  def test_a_property(self) -> None:
    """Read and set through Qt."""
    Task = self.Task

    class Holder(QObject):
      """Has a task."""

      def __init__(self) -> None:
        super().__init__()
        self._task = Task('a')

      def _getTask(self) -> Task:
        return self._task

      def _setTask(self, task: Task) -> None:
        self._task = task

      task = Property(Task, _getTask, _setTask)

    holder, other = Holder(), Task('b')
    self.assertIs(holder.property('task').value(), holder._task)
    self.assertTrue(holder.setProperty('task', other))
    self.assertIs(holder.task, other)

  def test_a_hint_that_says_more(self) -> None:
    """Than '@Slot' writes; one that says other is refused."""
    class Takes(QObject):
      """Has slots with wide hints."""

      @Slot(QPointF)
      def point(self, point: Union[QPointF, QPoint]) -> None:
        """One of two."""

      @Slot(int)
      def number(self, number: Optional[float]) -> None:
        """An int is a float to a hint, and None may come."""

      @Slot(QObject)
      def any(self, held: Any) -> None:
        """Anything."""

    meta = Takes().metaObject()
    for name in ('point(QPointF)', 'number(qlonglong)', 'any(QObject*)'):
      self.assertGreaterEqual(meta.indexOfSlot(name), 0, name)
    with self.assertRaises(TypeError):
      class Wrong(QObject):
        """Says one thing and hints another."""

        @Slot(int)
        def f(self, text: Union[str, bytes]) -> None:
          """Neither is an int."""


class TestListsAndMaps(_Tests):
  """What Python's own list and dict have."""

  def test_a_list(self) -> None:
    """'index', 'extend', 'pop', 'reverse', 'sort' and 'copy'."""
    row = QList[int]([3, 1, 2, 1])
    self.assertEqual((row.index(1), row.index(1, 2)), (1, 3))
    for wrong in (lambda: row.index(9), lambda: row.index(1, 2, 3)):
      with self.assertRaises(ValueError):
        wrong()
    row.extend((5, 4))
    self.assertEqual((row.pop(), row.pop(0)), (4, 3))
    other = row.copy()
    row.sort()
    self.assertEqual([*row], [1, 1, 2, 5])
    row.sort(key=lambda each: each % 5, reverse=True)
    self.assertEqual([*row], [2, 1, 1, 5])
    row.reverse()
    self.assertEqual([*row], [5, 1, 1, 2])
    self.assertEqual([*other], [1, 2, 1, 5])
    with self.assertRaises(TypeError):
      row.extend([6, 'a'])
    self.assertEqual(row.size(), 4)
    with self.assertRaises(IndexError):
      QList[int]().pop()

  def test_texts_and_objects(self) -> None:
    """Texts are sorted as Qt does, or by a key; an object stays itself."""
    names = QStringList(['b', 'A', 'cc'])
    names.sort()
    self.assertEqual([*names], ['A', 'b', 'cc'])
    names.sort(Qt.CaseSensitivity.CaseInsensitive)
    names.sort(key=len, reverse=True)
    self.assertEqual(names[0], 'cc')
    parent = QObject()
    for name in 'cab':
      QObject(parent).setObjectName(name)
    children = parent.children()
    held = [*children]
    children.sort(key=lambda each: each.objectName())
    self.assertEqual([each.objectName() for each in children],
                     ['a', 'b', 'c'])
    self.assertIs(children[0], held[1])
    self.assertEqual(children.index(held[0]), 2)

  def test_a_map(self) -> None:
    """'get', 'pop', 'setdefault', 'update' and 'copy'."""
    for made in (QMap, QHash):
      held = made[int, int]({1: 1, 2: 2})
      self.assertEqual(
          (held.get(1), held.get(9), held.get(9, 7), held.get('a')),
          (1, None, 7, None))
      other = held.copy()
      self.assertEqual((held.pop(1), held.pop(1, 9)), (1, 9))
      with self.assertRaises(KeyError):
        held.pop(1)
      with self.assertRaises(TypeError):
        held.pop(1, 2, 3)
      self.assertEqual(held.setdefault(2, 5), 2)
      self.assertEqual(held.setdefault(3, 5), 5)
      held.update({4: 6})
      held.update([(2, 3)])
      held.update(made[int, int]({6: 8}))
      self.assertEqual(dict(held.items()), {2: 3, 3: 5, 4: 6, 6: 8})
      self.assertEqual(dict(other.items()), {1: 1, 2: 2})
    texts = QMap[str, str]({'a': 'b'})
    texts.update({'c': 'd'}, e='f')
    self.assertEqual(dict(texts.items()), {'a': 'b', 'c': 'd', 'e': 'f'})


class TestGraphs(unittest.TestCase):
  """A graph of QtDataVisualization that found no OpenGL."""

  def test_no_opengl(self) -> None:
    """Every use says so, and the program goes on; also shown."""
    script = '''
import sys
from cutienator.QtGui import QGuiApplication
from cutienator.QtDataVisualization import Q3DBars, Q3DScatter, Q3DSurface
app = QGuiApplication(['x'])
for made in (Q3DBars, Q3DScatter, Q3DSurface):
  graph = made()
  if graph.hasContext():
    print('has it')
    continue
  for call in (graph.shadowQuality, graph.activeTheme, graph.scene,
               lambda: graph.setMargin(1.), graph.seriesList
               if made is not Q3DSurface else graph.selectedSeries):
    try:
      call()
    except RuntimeError as error:
      assert 'OpenGL' in str(error)
    else:
      raise AssertionError('called')
  graph.setTitle('t')
  graph.resize(30, 20)
  graph.show()
  app.processEvents()
  graph.hide()
  app.processEvents()
  print(graph.title())
'''
    try:
      from cutienator import QtDataVisualization  # NOQA
      _ = QtDataVisualization.Q3DBars
    except (ModuleNotFoundError, NotImplementedError, OSError) as error:
      self.skipTest('no QtDataVisualization here: %s' % (error,))
    out = subprocess.run(
        [sys.executable, '-B', '-c', script], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, timeout=120,
        #  With no display about: 'offscreen' has OpenGL by one, of a
        #  version that is refused at once (the ledger's P260).
        env={**{name: value for name, value in os.environ.items()
                if name not in ('DISPLAY', 'WAYLAND_DISPLAY')},
             'QT_QPA_PLATFORM': 'offscreen'})
    self.assertEqual(out.returncode, 0, out.stderr.decode()[-1500:])
    self.assertEqual(len(out.stdout.split()) >= 3, True)


if __name__ == '__main__':
  unittest.main()
