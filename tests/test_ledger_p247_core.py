"""
Ledger P247: plain arguments that ended the program, those of QtCore: a
number that is no address, a property on an object of another class, places
past the end of a QRangeModel, and what a class keeps closed.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import os
import subprocess
import sys
import tempfile
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QAbstractConcatenable, QBuffer, QChar  # NOQA
from cutienator.QtCore import QCborStreamReader, QCborValue  # NOQA
from cutienator.QtCore import QCollator, QContiguousCacheData  # NOQA
from cutienator.QtCore import QByteArray, QDebug, QJsonDocument  # NOQA
from cutienator.QtCore import QCryptographicHash, QEasingCurve  # NOQA
from cutienator.QtCore import QDirListing, QException, QLatin1String  # NOQA
from cutienator.QtCore import QIODevice, QItemSelectionRange  # NOQA
from cutienator.QtCore import QLoggingCategory, QMessageLogger  # NOQA
from cutienator.QtCore import QMetaMethod, QMetaObject  # NOQA
from cutienator.QtCore import QMetaProperty, QMetaType, QMimeData  # NOQA
from cutienator.QtCore import QModelIndex, QObject, QRangeModel  # NOQA
from cutienator.QtCore import QSaveFile, QStaticPlugin, QString  # NOQA
from cutienator.QtCore import QStringMatcher, QStringView  # NOQA
from cutienator.QtCore import QTextStream, QTimer, Qt, QVariant  # NOQA
from cutienator.QtGui import QStandardItemModel  # NOQA
from cutienator.QtWidgets import QApplication, QListView  # NOQA
from cutienator.QtWidgets import QListWidget, QSpinBox  # NOQA
from cutienator.QtWidgets import QTableView, QTableWidget  # NOQA
from cutienator.QtWidgets import QTreeView, QTreeWidget  # NOQA


class TestPlainArguments(TestCase):
  """What each says now, or does."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def test_no_address(self) -> None:
    """A number no system uses as an address is refused."""
    for number in (1, -1, 300, 65535, 0):
      with self.subTest(number=number):
        with self.assertRaises(ValueError):
          QTextStream(number)
        with self.assertRaises(ValueError):
          QMessageLogger().debug(number)
        with self.assertRaises(ValueError):
          QMessageLogger().warning(number)
    with self.assertRaises(ValueError):
      QLoggingCategory.installFilter(5)
    with self.assertRaises(ValueError):
      QEasingCurve().setCustomType(3)
    with self.assertRaises(ValueError):
      QMetaType.fromName(b'QString').create(5)

  def test_an_address(self) -> None:
    """An address is taken as before."""
    held = ctypes.c_int(42)
    given = QVariant(QMetaType.fromName(b'int'), ctypes.addressof(held))
    self.assertEqual(given.value(), 42)
    text = ctypes.create_unicode_buffer('hello')
    where = ctypes.addressof(text)
    self.assertEqual(str(QString.fromWCharArray(where)), 'hello')
    was = QLoggingCategory.installFilter(None)
    QLoggingCategory.installFilter(was)
    self.assertEqual(QLoggingCategory.installFilter(was), was)
    #  A note for the program's own function is any number.
    self.assertEqual(QObject._memoryOf(12), (12, None))

  def test_property_of_another(self) -> None:
    """Qt goes by the number of a property alone."""
    box, timer, other = QSpinBox(), QTimer(), QObject()
    meta = box.metaObject()
    value = meta.property(meta.indexOfProperty('value'))
    for call in (lambda: value.read(other), lambda: value.reset(other),
                 lambda: value.write(other, QVariant(3)),
                 lambda: value.bindable(other)):
      with self.assertRaises(TypeError):
        call()
    self.assertTrue(value.write(box, QVariant(3)))
    self.assertEqual(value.read(box).value(), 3)
    self.assertFalse(QMetaProperty().bindable(other).isValid())
    meta = timer.metaObject()
    interval = meta.property(meta.indexOfProperty('interval'))
    self.assertTrue(interval.bindable(timer).isValid())

  def test_letters_and_counts(self) -> None:
    """None is no letter, and there is no count of letters below 0."""
    for count in (-1, -300, 1):
      with self.subTest(count=count):
        with self.assertRaises(ValueError):
          QStringMatcher(None, count)
        with self.assertRaises(ValueError):
          QStringMatcher('a').indexIn(None, count)
        with self.assertRaises(ValueError):
          QCollator().compare(None, count, None, count)
        with self.assertRaises(ValueError):
          QString('abc').replace(0, 1, None, count)
    self.assertEqual(QCollator().compare(None, 0, None, 0), 0)

  def test_range_model_rows(self) -> None:
    """Rows and columns past the end are not put in, nor taken out."""
    model = QRangeModel(['a', 'b', 'c'])
    for row, count in ((300, 300), (4, 1), (-1, 1), (0, -1), (0, 0)):
      self.assertFalse(model.insertRows(row, count))
      self.assertFalse(model.removeRows(row, count))
    self.assertEqual(model.rowCount(), 3)
    self.assertTrue(model.insertRows(3, 2))
    self.assertTrue(model.removeRows(0, 1))
    self.assertEqual(model.rowCount(), 4)
    table, top = QRangeModel([[1, 2, 3], [4, 5, 6]]), QModelIndex()
    for column, count in ((300, 1), (4, 1), (-1, 1), (0, -1)):
      self.assertFalse(table.insertColumns(column, count))
      self.assertFalse(table.removeColumns(column, count))
    for start, count, to in ((0, 1, 300), (-1, 1, 0), (0, -1, 2), (2, 9, 0)):
      self.assertFalse(table.moveColumns(top, start, count, top, to))
    self.assertTrue(table.moveColumns(top, 0, 1, top, 3))
    row = [table.index(0, k).data().value() for k in range(3)]
    self.assertEqual(row, [2, 3, 1])
    self.assertTrue(table.insertColumns(3, 1))
    self.assertEqual(table.columnCount(), 4)

  def test_range_model_drop(self) -> None:
    """Data dropped past the end is not taken."""
    model, top = QRangeModel(['a', 'b']), QModelIndex()
    data = model.mimeData([model.index(0, 0)])
    copy = Qt.DropAction.CopyAction
    for row, column in ((300, 300), (-300, 0), (0, 300), (3, 0)):
      self.assertFalse(model.dropMimeData(data, copy, row, column, top))
    self.assertTrue(model.dropMimeData(data, copy, -1, -1, top))
    self.assertTrue(model.dropMimeData(data, copy, 0, 0, top))
    self.assertEqual(model.rowCount(), 4)
    with self.assertRaises(TypeError):
      model.canDropMimeData(None, copy, 0, 0, top)
    self.assertFalse(model.canDropMimeData(QMimeData(), copy, 0, 0, top))

  def test_nothing_read(self) -> None:
    """A hash of no device, and a range of nothing."""
    digest = QCryptographicHash(QCryptographicHash.Algorithm.Md5)
    with self.assertRaises(TypeError):
      digest.addData(None)
    device = QBuffer()
    device.setData(b'abc')
    device.open(QIODevice.OpenModeFlag.ReadOnly)
    self.assertTrue(digest.addData(device))
    empty = QItemSelectionRange()
    self.assertFalse(empty.intersected(empty).isValid())
    model = QStandardItemModel(4, 4)
    first = QItemSelectionRange(model.index(0, 0), model.index(2, 2))
    second = QItemSelectionRange(model.index(1, 1), model.index(3, 3))
    both = first.intersected(second)
    self.assertEqual((both.top(), both.bottom()), (1, 2))
    self.assertFalse(first.intersected(empty).isValid())

  def test_cache_data(self) -> None:
    """Memory for a QContiguousCacheData holds one, and is freed once."""
    for size, alignment in ((0, 0), (-1, -1), (39, 8), (80, 3)):
      with self.assertRaises(ValueError):
        QContiguousCacheData.allocateData(size, alignment)
    data = QContiguousCacheData.allocateData(80, 8)
    data.count = 3
    self.assertEqual(data.count, 3)
    QContiguousCacheData.freeData(data)
    with self.assertRaises(RuntimeError):
      QContiguousCacheData.freeData(data)
    with self.assertRaises(ValueError):
      QContiguousCacheData.freeData(QContiguousCacheData())

  def test_kept_closed(self) -> None:
    """What Qt keeps private in a class: its model, and closing it."""
    model = QStandardItemModel(3, 2)
    for kind in (QListWidget, QTreeWidget, QTableWidget):
      with self.subTest(kind=kind.__name__):
        view = kind()
        held = view.model()
        for given in (model, None):
          with self.assertRaises(RuntimeError):
            view.setModel(given)
        self.assertIs(view.model(), held)
        view.show()
        self.app.processEvents()
    for kind in (QListView, QTreeView, QTableView):
      view = kind()
      view.setModel(model)
      self.assertIs(view.model(), model)
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'x.txt')
      file = QSaveFile(path)
      self.assertTrue(file.open(QIODevice.OpenModeFlag.WriteOnly))
      file.write(b'abc')
      with self.assertRaises(RuntimeError):
        file.close()
      self.assertTrue(file.commit())
      with open(path) as read:
        self.assertEqual(read.read(), 'abc')

  def test_room_for_letters(self) -> None:
    """Letters are written where there is room for all of them alone: a QChar
    of the program is one."""
    write = QAbstractConcatenable
    text = QString('.....')
    after = write.convertFromUtf8(b'abc', text.data())
    write.appendLatin1To(QLatin1String('de'), after)
    self.assertEqual(str(text), 'abcde')
    letter = QChar('.')
    for call, given in (
        (write.convertFromUtf8, b'ab'),
        (write.appendLatin1To, QLatin1String('ab'))):
      with self.assertRaises(ValueError):
        call(given, letter)
    self.assertEqual(letter.unicode(), ord('.'))
    self.assertIsNone(write.convertFromUtf8(b'a', letter))
    self.assertEqual(letter.unicode(), ord('a'))
    self.assertIsNone(write.convertFromAscii('b', letter))
    self.assertEqual(letter.unicode(), ord('b'))
    self.assertIs(write.convertFromUtf8(b'', letter), letter)
    with self.assertRaises(TypeError):
      write.appendLatin1To(QLatin1String('ab'), None)
    room = (ctypes.c_wchar * 5)()
    for given in (QString('abcd'), QStringView('abcd')):
      self.assertEqual(given.toWCharArray(ctypes.addressof(room)), 4)
      self.assertEqual(room.value, 'abcd')
      with self.assertRaises(TypeError):
        given.toWCharArray(None)
      with self.assertRaises(ValueError):
        given.toWCharArray(0)

  def test_raised_in_python(self) -> None:
    """No exception of C++ goes through Python."""

    class Mine(QException):
      """One of the program."""

    for one in (QException(), Mine()):
      with self.subTest(one=type(one).__name__):
        with self.assertRaises(RuntimeError) as raised:
          one.raise_()
        self.assertIn(type(one).__name__, str(raised.exception))
    with self.assertRaises(ValueError):
      QStaticPlugin(0, 0)

  def test_nothing_to_enter(self) -> None:
    """A reader enters arrays and maps alone, and no method has no name."""
    for reader in (QCborStreamReader(), QCborStreamReader(b'\x05'),
                   QCborStreamReader(b'')):
      self.assertFalse(reader.enterContainer())
    reader = QCborStreamReader(QCborValue([1, 2]).toCbor())
    self.assertTrue(reader.enterContainer())
    self.assertEqual(reader.toInteger(), 1)
    self.assertFalse(reader.enterContainer())
    self.assertEqual(QMetaMethod().nameView().size(), 0)
    empty = QMetaMethod.Data()
    for call in (empty.name, empty.argc, empty.parameters, empty.tag,
                 empty.flags, empty.metaTypeOffset):
      self.assertRaises(RuntimeError, call)
    meta = QObject().metaObject()
    place = meta.indexOfSlot('deleteLater()')
    self.assertEqual(
        bytes(meta.method(place).nameView().toByteArray()), b'deleteLater')

  def test_a_writer_that_goes(self) -> None:
    """What an operator of Qt gives back holds the text it writes into, and
    a class nobody has named is found."""
    for kind, given in ((QByteArray, b'a'), (QString, 'a')):
      text = kind(given)
      back = QJsonDocument().__rlshift__(QDebug(text))
      gc.collect()
      back << QString('bcd')
      del back
      gc.collect()
      self.assertIn('bcd', str(text))
      back = QJsonDocument().__rlshift__(QDebug(kind(given)))
      gc.collect()
      back << QString('bcd')
      del back
      gc.collect()
    first, second = QString(), QString()
    one, other = QDebug(first), QDebug(second)
    one.swap(other)
    self.assertIs(QJsonDocument().__rlshift__(one), one)
    self.assertIs(QJsonDocument().__rlshift__(other), other)
    del one, other
    gc.collect()

  def test_classes_nobody_imported(self) -> None:
    """A list in a JSON value, where the program names no QJsonArray."""
    script = """if 1:
      from cutienator.QtCore import QCborValue, QJsonValue
      from cutienator.QtCore import Qt, QStringListModel
      model, told = QStringListModel(['a']), []
      model.headerDataChanged.connect(lambda *args: told.append(args))
      model.headerDataChanged.emit(Qt.Orientation.Vertical, 0, 0)
      assert len(told) == 1
      assert QJsonValue([1, 2]).isArray()
      assert QJsonValue({'a': 1}).isObject()
      assert QCborValue([1, 2]).isArray()
      assert QCborValue({1: 2}).isMap()
      """
    done = subprocess.run(
        [sys.executable, '-B', '-c', script], stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, universal_newlines=True)
    self.assertEqual(done.returncode, 0, done.stdout)

  def test_range_model_indexes(self) -> None:
    """An index of another model, and one whose row is gone."""
    model, other = QRangeModel([1, 2, 3]), QStandardItemModel(30, 2)
    last, far = model.index(2, 0), other.index(20, 1)
    self.assertEqual(model.data(last).value(), 3)
    calls = (model.data, model.itemData, model.flags, model.clearItemData)
    for call in calls:
      self.assertRaises(ValueError, call, far)
    self.assertRaises(ValueError, model.setData, far, QVariant(1))
    self.assertTrue(model.removeRows(0, 1))
    self.assertTrue(last.isValid())
    for call in calls:
      self.assertRaises(RuntimeError, call, last)
    self.assertEqual(model.data(model.index(1, 0)).value(), 3)

  def test_range_model_match(self) -> None:
    """From an index of nothing nothing is found, as by any other model."""
    exactly, text = Qt.MatchFlag.MatchExactly, Qt.ItemDataRole.DisplayRole
    for model in (QRangeModel(['a', 'b']), QRangeModel([])):
      for hits in (1, -1):
        found = model.match(
            QModelIndex(), text, QVariant('a'), hits, exactly)
        self.assertEqual(len(found), 0)
    model = QRangeModel(['a', 'b', 'a'])
    found = model.match(
        model.index(0, 0), text, QVariant('a'), -1, exactly)
    self.assertEqual([index.row() for index in found], [0, 2])

  def test_an_entry_of_no_listing(self) -> None:
    """An entry that a program made is of no file."""
    entry = QDirListing.DirEntry()
    for call in (entry.fileName, entry.isDir, entry.size, entry.fileInfo):
      self.assertRaises(RuntimeError, call)
    with tempfile.TemporaryDirectory() as folder:
      open(os.path.join(folder, 'a.txt'), 'w').close()
      names = [each.fileName() for each in QDirListing(folder)]
    self.assertEqual(names, ['a.txt'])
