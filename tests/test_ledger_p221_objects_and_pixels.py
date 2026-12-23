"""
The ledger's P221: what a program of Python meets early and could not do: any
object with an item or in a QVariant, a tree whose indexes are made with its
nodes, a value that is pickled, and the pixels of a QImage as memory that
stays there.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import datetime
import gc
import os
import pickle
import tempfile
import unittest
import weakref
from typing import Any, List, Optional

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QAbstractItemModel, QByteArray  # NOQA
from cutienator.QtCore import QDate, QDateTime, QDir  # NOQA
from cutienator.QtCore import QDirIterator, QJsonDocument  # NOQA
from cutienator.QtCore import QList, QMargins  # NOQA
from cutienator.QtCore import QModelIndex, QObject, QPoint, QPointF  # NOQA
from cutienator.QtCore import QPersistentModelIndex, QRect  # NOQA
from cutienator.QtCore import QRegularExpression, QSize  # NOQA
from cutienator.QtCore import QTime, QTimer, QUrl, QUuid, QVariant  # NOQA
from cutienator.QtCore import Qt  # NOQA
from cutienator.QtGui import QBrush, QColor, QFont, QImage  # NOQA
from cutienator.QtGui import QKeySequence, QPainter, QPen  # NOQA
from cutienator.QtGui import QPolygonF, QStandardItem, QTransform  # NOQA
from cutienator.QtGui import QStandardItemModel  # NOQA
from cutienator.QtWidgets import QApplication, QComboBox  # NOQA
from cutienator.QtWidgets import QListWidgetItem, QTreeView  # NOQA
from cutienator.cute import CuteValue, Signal  # NOQA

ROLE = Qt.ItemDataRole.UserRole


class Thing:
  """An object Qt knows nothing of."""


class Dot(QPoint):
  """A value of a class of the program, with something of its own."""

  word = None


class Node:
  """One of a tree."""

  def __init__(self, name: str, above: Optional[Node] = None) -> None:
    """Below another one, or none."""
    self.name, self.above, self.below = name, above, []
    if above is not None:
      above.below.append(self)


class Tree(QAbstractItemModel):
  """A model over nodes, its indexes made with them."""

  def __init__(self, root: Any) -> None:
    """The root is not shown."""
    super().__init__()
    self.root = root

  def nodeOf(self, index: QModelIndex) -> Any:
    """The node of an index."""
    return index.internalPointer() if index.isValid() else self.root

  def index(self, row: int, column: int,
            parent: QModelIndex = QModelIndex()) -> QModelIndex:
    """Made with the node."""
    if not self.hasIndex(row, column, parent):
      return QModelIndex()
    return self.createIndex(row, column, self.nodeOf(parent).below[row])

  def parent(self, index: QModelIndex) -> QModelIndex:
    """Made with the node above."""
    above = index.internalPointer().above
    if above is self.root:
      return QModelIndex()
    return self.createIndex(above.above.below.index(above), 0, above)

  def rowCount(self, parent: QModelIndex = QModelIndex()) -> int:
    """How many are below."""
    return len(self.nodeOf(parent).below)

  def columnCount(self, parent: QModelIndex = QModelIndex()) -> int:
    """One."""
    return 1

  def data(self, index: QModelIndex, role: int = 0) -> Any:
    """The name, and the node itself."""
    if role == Qt.ItemDataRole.DisplayRole:
      return index.internalPointer().name
    return index.internalPointer() if role == ROLE else None


class TestObjects(unittest.TestCase):
  """
  Objects of Python where C++ has a QVariant or a pointer.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    cls.app = QApplication.instance() or QApplication(['p221'])

  def test_any_object_in_a_variant(self) -> None:
    """The very object comes back, and what Qt has a QVariant of is that."""
    things = (Thing(), {1, 2}, datetime.date(2020, 1, 1), len, Thing,
              {'a': Thing()}, [Thing()], {1: 'a'}, 1 + 2j)
    for thing in things:
      with self.subTest(thing=type(thing).__name__):
        for made in (QVariant(thing), QVariant.fromValue(thing)):
          self.assertTrue(made.isValid())
          given = QVariant(made).value()
          self.assertTrue(given is thing or given == thing)
    self.assertEqual(QVariant('a').typeName(), 'QString')
    self.assertEqual(QVariant([1, 'a']).value(), [1, 'a'])
    self.assertEqual(QVariant(QColor('red')).typeName(), 'QColor')
    self.assertEqual(QVariant(Qt.Key.Key_A).value(), 65)
    self.assertFalse(QVariant.fromValue(None).isValid())

  def test_an_object_with_an_item(self) -> None:
    """Of a model, a list, a combo box, and as a property."""
    thing = Thing()
    model, item = QStandardItemModel(), QStandardItem('a')
    model.appendRow(item)
    item.setData(thing, ROLE)
    self.assertIs(item.data(ROLE).value(), thing)
    self.assertIs(model.index(0, 0).data(ROLE).value(), thing)
    self.assertTrue(model.setData(model.index(0, 0), None, ROLE))
    self.assertFalse(item.data(ROLE).isValid())
    self.assertEqual(item.text(), 'a')
    row = QListWidgetItem('a')
    row.setData(ROLE, thing)
    self.assertIs(row.data(ROLE).value(), thing)
    self.assertIs(copy.copy(row).data(ROLE).value(), thing)
    box = QComboBox()
    box.addItem('a', thing)
    box.addItem('b', {'k': thing})
    self.assertIs(box.itemData(0).value(), thing)
    self.assertIs(box.itemData(1).value()['k'], thing)
    owner = QObject()
    owner.setProperty('thing', thing)
    self.assertIs(owner.property('thing').value(), thing)

  def test_an_object_goes_with_the_last_copy(self) -> None:
    """Nothing is kept of it after that."""
    before = len(CuteValue.__python_objects__)
    item, thing = QStandardItem('a'), Thing()
    seen = weakref.ref(thing)
    item.setData(thing, ROLE)
    del thing
    gc.collect()
    self.assertIsNotNone(seen())
    held = item.data(ROLE)
    item.setData(5, ROLE)
    self.assertIs(held.value(), seen())
    del held
    gc.collect()
    self.assertIsNone(seen())
    self.assertEqual(len(CuteValue.__python_objects__), before)

  @staticmethod
  def _sent(held: Any) -> Any:
    """Gives a list or a dict as a slot gets it from a signal."""

    class Sender(QObject):
      """Hands on a list and a dict."""
      listed = Signal(list)
      mapped = Signal(dict)

    sender, got = Sender(), []
    signal = sender.listed if isinstance(held, list) else sender.mapped
    signal.connect(got.append)
    signal.emit(held)
    return got[0]

  def test_nothing_in_a_list_or_a_map(self) -> None:
    """The null of JSON and an empty QVariant are None."""
    text = b'{"a": [1, null, {"b": null}], "c": null}'
    self.assertEqual(
        QJsonDocument.fromJson(text).toVariant().value(),
        {'a': [1, None, {'b': None}], 'c': None})
    self.assertEqual(QVariant([1, None]).value(), [1, None])
    for held in ([None], [1, None, {'b': None}], {'a': None, 'b': [None]}):
      self.assertEqual(QVariant.fromValue(held).value(), held)
      self.assertEqual(self._sent(held), held)
    self.assertIsNone(QJsonDocument.fromJson(b'[null]').array()[0]
                      .toVariant().value())

  def test_a_value_is_shown(self) -> None:
    """By its numbers, and an object of Qt as one of Python."""
    self.assertEqual(repr(QPoint(1, 2)), 'QPoint(1,2)')
    self.assertEqual(str(QSize(3, 4)), 'QSize(3, 4)')
    self.assertEqual('%r' % [QPoint(1, 2)], '[QPoint(1,2)]')
    self.assertIn('QDate("2020-01-02")', repr(QDate(2020, 1, 2)))
    self.assertIn('QColor(', repr(QColor('red')))
    self.assertEqual(repr(Dot(1, 2)), '<Dot: QPoint(1,2)>')
    for one in (QObject(), QTimer(), QStandardItemModel()):
      self.assertIn('object at 0x', repr(one))
    gone = QPoint(1, 2)
    gone.uglySide.setEmptied('it went')
    self.assertIn('object at 0x', repr(gone))

  def test_a_loop_over_what_is_left(self) -> None:
    """The matches of an expression, and the files of a folder."""
    matches = QRegularExpression(r'(\w)@').globalMatch('a@ b@ c@')
    self.assertEqual(matches.next().captured(1), 'a')
    self.assertEqual([each.captured(1) for each in matches], ['b', 'c'])
    self.assertEqual(list(matches), [])
    with tempfile.TemporaryDirectory() as folder:
      for name in 'xy':
        open(os.path.join(folder, name), 'w').close()
      self.assertEqual(
          sorted(os.path.basename(each) for each in QDirIterator(
              folder, QDir.Filter.Files)), ['x', 'y'])

  def test_a_wrong_type_is_still_one(self) -> None:
    """An object fits where a QVariant is taken, and nowhere else."""
    with self.assertRaises(TypeError):
      QStandardItem('a').setText(Thing())
    with self.assertRaises(TypeError):
      QStandardItem('a').setData(5, Thing())

  def test_a_tree_of_nodes(self) -> None:
    """The ordinary shape of such a model, shown by a view."""
    root = Node('root')
    one = Node('one', root)
    two = Node('two', one)
    Node('three', root)
    model, view = Tree(root), QTreeView()
    view.setModel(model)
    view.expandAll()
    view.show()
    view.grab()
    index = model.index(0, 0, model.index(0, 0))
    self.assertIs(index.internalPointer(), two)
    self.assertIs(index.constInternalPointer(), two)
    self.assertEqual(index.data().value(), 'two')
    self.assertEqual(index.parent().data().value(), 'one')
    self.assertIs(index.data(ROLE).value(), two)
    self.assertIs(QPersistentModelIndex(index).internalPointer(), two)
    self.assertEqual(index.internalId(), id(two))
    self.assertEqual(model.rowCount(), 2)
    view.close()

  def test_what_an_index_is_made_with(self) -> None:
    """The model holds what Python has no weak reference to, and nothing
    else; what is made for the call is refused."""
    model = QStandardItemModel()
    held = {'a': []}
    self.assertIs(model.createIndex(0, 0, held).internalPointer(), held)
    address = id(held)
    index = model.createIndex(0, 0, held)
    del held
    gc.collect()
    self.assertEqual(index.internalPointer(), {'a': []})
    del model
    gc.collect()
    self.assertEqual(index.internalPointer(), address)
    model, node = QStandardItemModel(), Thing()
    index, seen = model.createIndex(0, 0, node), weakref.ref(node)
    del node
    gc.collect()
    self.assertIsNone(seen())
    self.assertIsInstance(index.internalPointer(), int)
    for wrong in ((1, 2), 'word', 2.5):
      with self.assertRaises(TypeError):
        model.createIndex(0, 0, wrong)
    self.assertEqual(model.createIndex(0, 0, 7).internalId(), 7)
    self.assertIsNone(model.createIndex(0, 0, None).internalPointer())
    self.assertIsNone(model.createIndex(0, 0).internalPointer())


class TestPickles(unittest.TestCase):
  """
  Values through 'pickle'.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """The application, for the fonts."""
    cls.app = QApplication.instance() or QApplication(['p221'])

  def test_values(self) -> None:
    """Each comes back equal, by every way 'pickle' has to write it."""
    picture = QImage(3, 2, QImage.Format.Format_ARGB32)
    picture.fill(QColor(1, 2, 3))
    for value in (
        QPoint(1, 2), QPointF(1.5, 2.), QSize(3, 4), QRect(0, 1, 2, 3),
        QDate(2020, 1, 2), QTime(1, 2, 3), QUrl('http://a.b/c'),
        QDateTime(QDate(2020, 1, 2), QTime(1, 2)), QByteArray(b'a\0b'),
        QUuid.createUuid(), QColor(1, 2, 3, 4), QFont('Arial', 12), picture,
        QPen(QColor('red')), QBrush(QColor('blue')), QMargins(1, 2, 3, 4),
        QKeySequence('Ctrl+A'), QTransform(1, 2, 3, 4, 5, 6),
        QPolygonF([QPointF(0., 1.)])):
      with self.subTest(value=type(value).__name__):
        for protocol in range(pickle.HIGHEST_PROTOCOL + 1):
          made = pickle.loads(pickle.dumps(value, protocol))
          self.assertIs(type(made), type(value))
          self.assertEqual(made, value)
          self.assertTrue(made.uglySide.isOwned())
    points = [QPoint(1, 2), {'a': QColor('red')}]
    self.assertEqual(pickle.loads(pickle.dumps(points)), points)
    for held in (5, 'a', QColor('red'), {1, 2}, [1, 'a']):
      made = pickle.loads(pickle.dumps(QVariant(held)))
      self.assertIsInstance(made, QVariant)
      self.assertEqual(made.value(), held)

  def test_a_value_of_the_program(self) -> None:
    """What it holds besides goes along."""
    dot = Dot(3, 4)
    dot.word = ['here']
    made = pickle.loads(pickle.dumps(dot))
    self.assertIs(type(made), Dot)
    self.assertEqual((made.x(), made.y(), made.word), (3, 4, ['here']))

  def test_what_is_no_value(self) -> None:
    """An object of Qt, and a value Qt cannot write, say so."""
    for one in (QObject(), QTimer(), QModelIndex(),
                QList[QPoint]([QPoint(1, 2)])):
      with self.subTest(one=type(one).__name__):
        with self.assertRaises(TypeError) as caught:
          pickle.dumps(one)
        self.assertIn('cannot be pickled', str(caught.exception))
    text = pickle.dumps(QPoint(1, 2)).replace(b'\1\0\0\0\2', b'\1')
    with self.assertRaises(Exception):
      pickle.loads(text)


class TestPixels(unittest.TestCase):
  """
  The pixels of a QImage as memory.
  """

  @staticmethod
  def _image(number: int = 7, size: int = 64) -> QImage:
    """A picture of one grey."""
    image = QImage(size, size, QImage.Format.Format_Grayscale8)
    image.fill(number)
    return image

  def _stir(self) -> List[bytearray]:
    """Fills what memory was let go of."""
    gc.collect()
    return [bytearray(b'\xee' * 4096) for _ in range(200)]

  def test_reading_and_writing(self) -> None:
    """A line, all of them, and what is written is in the picture."""
    image = self._image()
    twin = QImage(image)
    self.assertEqual(bytes(image.constBits()), bytes([7]) * 64 * 64)
    self.assertEqual(bytes(image.constScanLine(1)), bytes([7]) * 64)
    with self.assertRaises(TypeError):
      image.constBits()[0] = 1
    with self.assertRaises(TypeError):
      image.constScanLine(0)[0] = 1
    view = image.bits()
    view[0] = 1
    image.scanLine(1)[2] = 9
    self.assertEqual(image.pixelColor(0, 0).red(), 1)
    self.assertEqual(image.pixelColor(2, 1).red(), 9)
    self.assertEqual(twin.pixelColor(0, 0).red(), 7)
    #  Two views at once, and what Qt changes in place, are the same pixels.
    image.setPixelColor(5, 0, QColor(3, 3, 3))
    self.assertEqual([view[0], view[5], image.bits()[5]], [1, 3, 3])
    painter = QPainter(image)
    painter.fillRect(0, 0, 64, 64, QColor(8, 8, 8))
    painter.end()
    view[1] = 4
    self.assertEqual([view[0], image.pixelColor(1, 0).red()], [8, 4])
    for wrong in (-1, 64):
      for name in ('scanLine', 'constScanLine'):
        with self.assertRaises(IndexError):
          getattr(image, name)(wrong)
    self.assertEqual(len(QImage().bits()), 0)
    self.assertEqual(len(QImage().constBits()), 0)

  def test_the_pixels_stay_there(self) -> None:
    """Whatever becomes of the picture: Qt let go of them, and the view read
    and wrote what was somebody else's."""
    changes = (
        lambda one: one.convertTo(QImage.Format.Format_RGB32),
        lambda one: one.load('/nowhere.png'),
        lambda one: one.swap(QImage()),
        lambda one: one.loadFromData(b'nothing'))
    for number, change in enumerate(changes):
      for name in ('bits', 'constBits'):
        with self.subTest(change=number, name=name):
          image = self._image()
          view = getattr(image, name)()
          change(image)
          held = self._stir()
          self.assertEqual(bytes(view), bytes([7]) * 64 * 64)
          del held
    image = self._image()
    view, shared = image.bits(), QImage(image)
    image.setPixelColor(0, 0, QColor(1, 1, 1))
    del shared, image
    held = self._stir()
    self.assertEqual(view[0], 7)
    line = self._image(5).constScanLine(3)
    held = self._stir()
    self.assertEqual(bytes(line), bytes([5]) * 64)
    del held

  def test_they_go_with_the_last_of_both(self) -> None:
    """800 pictures of 1 MB, each with a view, after 200 more: none is left
    behind."""

    def resident() -> int:
      """The memory of the program, in MB."""
      with open('/proc/self/statm') as file:
        return int(file.read().split()[1]) * 4 // 1024

    if not os.path.exists('/proc/self/statm'):
      self.skipTest('no /proc here')
    before = 0
    for turn in range(1000):
      if turn == 200:
        before = resident()
      image = self._image(turn % 200, 1024)
      view = image.bits() if turn % 2 else image.constBits()
      if turn % 3:
        del image
      else:
        del view
    self.assertLess(resident() - before, 20)

  def test_memory_of_the_program(self) -> None:
    """The view of a picture over it holds that. Written into, the picture
    gets pixels of its own first, as in C++ for memory it only reads."""
    memory = bytearray(bytes([6]) * 64 * 64)
    image = QImage(memory, 64, 64, 64, QImage.Format.Format_Grayscale8)
    seen = image.constBits()
    memory[0] = 1
    self.assertEqual(seen[0], 1)
    view = image.bits()
    view[0] = 2
    self.assertEqual([memory[0], image.pixelColor(0, 0).red()], [1, 2])
    del memory, image, view
    held = self._stir()
    self.assertEqual(bytes(seen[:3]), bytes([1, 6, 6]))
    del held


if __name__ == '__main__':
  unittest.main()
