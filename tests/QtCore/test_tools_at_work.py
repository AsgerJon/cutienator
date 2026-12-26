"""
TestToolsAtWork gives the tools of QtCore something to do: animations and
devices of a program, a socket that is watched, entities of XML, settings in
a format of the program's own, objects that are gadgets. By hand: each needs
a class or a function of a program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
from typing import Any, List

from cutienator.QtCore import QAbstractAnimation, QAnimationGroup, QByteArray
from cutienator.QtCore import QCoreApplication, QDeadlineTimer, QDir
from cutienator.QtCore import QDirIterator, QEvent, QEventLoop
from cutienator.QtCore import QFileSelector, QGenericArgument
from cutienator.QtCore import QGenericReturnArgument, QIODevice
from cutienator.QtCore import QItemSelection, QItemSelectionModel
from cutienator.QtCore import QJsonArray, QJsonObject, QJsonValue
from cutienator.QtCore import QJsonValueConstRef, QMap, QMetaMethod
from cutienator.QtCore import QMetaObject, QMimeDatabase, QObject, QSettings
from cutienator.QtCore import QSocketNotifier, QString, QStringConverterBase
from cutienator.QtCore import QStringList, QStringListModel, QTemporaryDir
from cutienator.QtCore import QTimer, QVariant, QXmlStreamEntityResolver
from cutienator.QtCore import QXmlStreamReader, QXmlStreamWriter, Qt
from cutienator.occult import Rituals

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

HEARD = QEvent.Type(QEvent.registerEventType())
MODE = QIODevice.OpenModeFlag


class Move(QAbstractAnimation):
  """Notes where it is."""

  def __init__(self, parent: Any = None) -> None:
    """It has not moved."""
    super().__init__(parent)
    self.places, self.events = [], []  # type: Any

  def duration(self) -> int:
    """A hundred milliseconds."""
    return 100

  def updateCurrentTime(self, currentTime: int) -> None:
    """It is there now."""
    self.places.append(currentTime)

  def event(self, event: QEvent) -> bool:
    """Hands on what it hears."""
    given = super().event(event)
    if event.type() == HEARD:
      self.events.append(given)
    return given


class Both(QAnimationGroup):
  """Runs what is in it at the same time."""

  def __init__(self, parent: Any = None) -> None:
    """Nothing is in it."""
    super().__init__(parent)
    self.events = []  # type: List[bool]

  def duration(self) -> int:
    """That of the longest."""
    return max([self.animationAt(index).duration()
                for index in range(self.animationCount())], default=0)

  def updateCurrentTime(self, currentTime: int) -> None:
    """Moves each."""
    for index in range(self.animationCount()):
      self.animationAt(index).setCurrentTime(currentTime)

  def event(self, event: QEvent) -> bool:
    """Hands on what it hears."""
    given = super().event(event)
    if event.type() == HEARD:
      self.events.append(given)
    return given


class Tape(QIODevice):
  """Bytes one after the other, in the memory of the program."""

  def __init__(self, data: bytes = b'', parent: Any = None) -> None:
    """What is on it."""
    super().__init__(parent)
    self.data, self.notes = bytearray(data), []  # type: Any

  def readData(self, data: Any, maxlen: int) -> int:
    """Gives as much as there is."""
    at = self.pos()
    part = self.data[at:at + maxlen]
    data[:len(part)] = part
    return len(part)

  def writeData(self, data: Any) -> int:
    """Puts it behind the rest."""
    self.data += bytes(data)
    return len(data)

  def size(self) -> int:
    """How much there is; Qt's own says what a device without end has."""
    self.notes.append(super().size())
    return len(self.data)

  def close(self) -> None:
    """It is over."""
    self.notes.append('close')
    super().close()


class Words(QXmlStreamEntityResolver):
  """Knows one word."""

  def resolveUndeclaredEntity(self, name: str) -> str:
    """What stands for it."""
    return 'needle' if name == 'hay' else ''


class TestToolsAtWork(InFolder, KeptTest):
  """Tools of QtCore with something to do."""

  @classmethod
  def setUpClass(cls) -> None:
    """Time and events need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_animation(self) -> None:
    """One of a program, by itself and in a group of a program."""
    holder = QObject()
    group, one = Both(holder), Move()
    self.assertIs(group.parent(), holder)
    self.assertEqual((one.duration(), one.totalDuration()), (100, 100))
    one.setCurrentTime(40)
    self.assertEqual(one.places, [40])
    one.setLoopCount(3)
    self.assertEqual(one.totalDuration(), 300)
    one.setLoopCount(1)
    group.addAnimation(one)
    self.assertIs(one.group(), group)
    group.setCurrentTime(70)
    self.assertEqual(one.places, [40, 70])
    for each in (group, one):
      self.assertTrue(QCoreApplication.sendEvent(each, QEvent(HEARD)))
      self.assertEqual(each.events, [True])
    group.start()
    self.until(lambda: group.state() == QAbstractAnimation.State.Stopped)
    self.assertEqual(one.places[-1], 100)
    self.assertEqual(one.places[2:], sorted(one.places[2:]))

  def test_device(self) -> None:
    """One of a program, read into memory and written as text of C."""
    holder = QObject()
    one = Tape(b'one\ntwo\nthree', holder)
    self.assertIs(one.parent(), holder)
    self.assertTrue(one.open(MODE.ReadWrite))
    room = bytearray(16)
    self.assertEqual(one.readLine(room, 16), 4)
    self.assertEqual(bytes(room[:5]), b'one\n\0')
    #  Room for three letters and the zero behind them.
    self.assertEqual(one.readLine(memoryview(room)[8:12], 4), 3)
    self.assertEqual(bytes(room[8:12]), b'two\0')
    self.assertEqual(one.write('four'), 4)
    self.assertEqual(bytes(one.data), b'one\ntwo\nthreefour')
    self.assertEqual(one.size(), 17)
    self.assertEqual(one.notes[-1], 0)
    one.close()
    self.assertEqual(one.notes[-1], 'close')
    self.assertFalse(one.isOpen())

  def test_socket_told_later(self) -> None:
    """A notifier that learns its socket after it was made."""
    out, into = os.pipe()
    try:
      told = []  # type: List[Any]
      one = QSocketNotifier(QSocketNotifier.Type.Read)
      self.assertFalse(one.isValid())
      one.setSocket(out)
      self.assertTrue(one.isValid())
      self.assertEqual(one.socket(), out)
      one.activated.connect(
          lambda *args: told.append(os.read(out, 1)))
      one.setEnabled(True)
      os.write(into, b'x')
      self.until(lambda: told)
      self.assertEqual(told, [b'x'])
      one.setEnabled(False)
    finally:
      os.close(out)
      os.close(into)

  def test_entities(self) -> None:
    """A word XML does not know, told by the program."""
    text = '<!DOCTYPE a><a>&hay;</a>'
    one, words = QXmlStreamReader(text), Words()
    one.setEntityResolver(words)
    self.assertIs(one.entityResolver(), words)
    self.assertTrue(one.readNextStartElement())
    self.assertEqual(one.readElementText(), 'needle')
    self.assertFalse(one.hasError())
    held = QString()
    writer = QXmlStreamWriter(held)
    writer.writeStartElement('a')
    writer.writeCharacters('<')
    writer.writeEndElement()
    self.assertEqual(str(held), '<a>&lt;</a>')

  def test_books_of_the_system(self) -> None:
    """Every type of file there is, and the words a file is chosen by."""
    names = [each.name() for each in QMimeDatabase().allMimeTypes()]
    self.assertIn('text/plain', names)
    self.assertGreater(len(names), 100)
    one = QFileSelector()
    one.setExtraSelectors(QStringList(['hay']))
    self.assertEqual([*one.allSelectors()][0], 'hay')

  def test_folders(self) -> None:
    """Two folders of the moment change places, and one is gone through."""
    one, other = QTemporaryDir(), QTemporaryDir()
    paths = one.path(), other.path()
    one.swap(other)
    self.assertEqual((other.path(), one.path()), paths)
    for name in ('a.txt', 'b.txt'):
      with open(os.path.join(paths[0], name), 'w') as file:
        file.write('x')
    os.mkdir(os.path.join(paths[0], 'in'))
    with open(os.path.join(paths[0], 'in', 'c.txt'), 'w') as file:
      file.write('x')
    deep = QDirIterator.IteratorFlag.Subdirectories
    folder = QDir(paths[0], '*.txt', QDir.SortFlag.Name, QDir.Filter.Files)
    for way, wanted in (
        (QDirIterator(folder), ['a.txt', 'b.txt']),
        (QDirIterator(folder, deep), ['a.txt', 'b.txt', 'c.txt']),
        (QDirIterator(paths[0], deep), None)):
      found = []
      while way.hasNext():
        way.next()
        found.append(way.fileName())
      if wanted is None:
        self.assertLessEqual({'a.txt', 'b.txt', 'in', 'c.txt'}, {*found})
      else:
        self.assertEqual(sorted(found), wanted)

  def test_state_of_a_converter(self) -> None:
    """What a converter keeps between two parts of a text."""
    one = QStringConverterBase.State()
    one.clear()
    one.reset()
    self.assertIsInstance(one, QStringConverterBase.State)

  def test_values_in_place(self) -> None:
    """Two values where they stand in an array and an object of JSON."""
    array, held = QJsonArray([1, 1, 2]), QJsonObject({'a': 2})
    one, same = QJsonValueConstRef(array, 0), QJsonValueConstRef(array, 1)
    other, inside = QJsonValueConstRef(array, 2), QJsonValueConstRef(held, 0)
    self.assertTrue(one == same)
    self.assertFalse(one != same)
    self.assertTrue(one != other)
    self.assertTrue(other == inside)
    self.assertTrue(one != QJsonValue(5))
    self.assertFalse(one != QJsonValue(1))

  def test_gadgets(self) -> None:
    """Values that have properties and methods by name, as an object has."""
    if 'QtPositioning' not in Rituals.getInstalledParts():
      self.skipTest('QtPositioning is not installed here')
    from cutienator.QtPositioning import QGeoCoordinate
    one, other = QGeoCoordinate(1., 2.), QGeoCoordinate(1., 3.)
    about = QMetaObject.staticMetaObject(QGeoCoordinate)
    latitude = about.property(about.indexOfProperty('latitude'))
    self.assertTrue(latitude.writeOnGadget(one, QVariant(1.5)))
    self.assertEqual(one.latitude(), 1.5)
    self.assertEqual(latitude.readOnGadget(one), 1.5)
    #  It has nothing to go back to.
    self.assertFalse(latitude.resetOnGadget(one))
    one.setLatitude(1.)
    method = about.method(about.indexOfMethod('distanceTo(QGeoCoordinate)'))
    self.assertEqual(
        method.methodType(), QMetaMethod.MethodType.Method)
    far, none = ctypes.c_double(), [QGenericArgument()] * 9
    given = QGenericArgument('QGeoCoordinate', other.uglySide.getAddress())
    self.assertTrue(method.invokeOnGadget(
        one, QGenericReturnArgument('double', ctypes.addressof(far)), given,
        *none))
    self.assertEqual(far.value, one.distanceTo(other))
    self.assertTrue(method.invokeOnGadget(one, given, *none))
    #  A value of another class has neither.
    for call in (lambda: latitude.readOnGadget(QVariant()),
                 lambda: latitude.writeOnGadget(QVariant(), QVariant(1.)),
                 lambda: latitude.resetOnGadget(QVariant()),
                 lambda: method.invokeOnGadget(QVariant(), given, *none)):
      with self.assertRaises(TypeError):
        call()
    #  The address does as well.
    self.assertEqual(
        latitude.readOnGadget(one.uglySide.getAddress()), 1.)

  def test_format_of_a_program(self) -> None:
    """Settings in a file of a form the program reads and writes."""
    notes = []  # type: List[Any]
    table = QMap[str, QVariant]

    def read(device: int, held: int) -> bool:
      """One pair a line."""
      for line in bytes(QIODevice._cuteAt(device).readAll()).splitlines():
        name, _, value = line.decode().partition(' is ')
        table._cuteAt(held).insert(name, QVariant(value))
      notes.append('read')
      return True

    def write(device: int, held: int) -> bool:
      """The same, back."""
      for name, value in table._cuteAt(held).items():
        line = '%s is %s\n' % (name, QVariant(value).toString())
        QIODevice._cuteAt(device).write(QByteArray(line.encode()))
      notes.append('write')
      return True

    kind = ctypes.CFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
    calls = kind(read), kind(write)
    kept = QSettings.registerFormat('hay', *[
        ctypes.cast(call, ctypes.c_void_p).value for call in calls])
    path = os.path.join(os.getcwd(), 'one.hay')
    with open(path, 'w') as file:
      file.write('color is red\n')
    one = QSettings(path, kept)
    self.assertEqual(one.value('color'), 'red')
    one.setValue('size', 'five')
    one.sync()
    self.assertEqual(one.status(), QSettings.Status.NoError)
    with open(path) as file:
      self.assertEqual(
          sorted(file.read().splitlines()), ['color is red', 'size is five'])
    self.assertIn('read', notes)
    self.assertIn('write', notes)

  def test_application(self) -> None:
    """What is asked of the application itself."""
    kind = QCoreApplication
    self.assertFalse(kind.isSetuidAllowed())
    kind.setSetuidAllowed(True)
    self.assertTrue(kind.isSetuidAllowed())
    kind.setSetuidAllowed(False)
    told = []  # type: List[Any]
    for name in ('organizationName', 'organizationDomain', 'applicationName',
                 'applicationVersion'):
      signal = getattr(self.app, name + 'Changed')

      def hear(name: str = name) -> None:
        """Notes it."""
        told.append(name)

      signal.connect(hear)
      signal.emit()
      signal.disconnect(hear)
    self.assertEqual(told, ['organizationName', 'organizationDomain',
                            'applicationName', 'applicationVersion'])
    one = Move()
    QCoreApplication.postEvent(one, QEvent(HEARD))
    QCoreApplication.processEvents(
        QEventLoop.ProcessEventsFlag.AllEvents, QDeadlineTimer(5000))
    self.assertEqual(one.events, [True])

  def test_shot_by_name(self) -> None:
    """A function of an object by its name, a little later."""
    one, gone = QObject(), []  # type: Any
    one.destroyed.connect(lambda *args: gone.append(1))
    QTimer.singleShot(
        1, Qt.TimerType.PreciseTimer, one, '1deleteLater()')
    self.until(lambda: gone)
    self.assertEqual(gone, [1])

  def test_selection_told(self) -> None:
    """The signal of a selection, as a class built on it tells it."""
    model = QStringListModel(QStringList(['a', 'b']))
    one, told = QItemSelectionModel(model), []  # type: Any
    one.selectionChanged.connect(lambda *args: told.append(args))
    chosen = QItemSelection(model.index(0, 0), model.index(1, 0))
    one.selectionChanged.emit(chosen, QItemSelection())
    self.assertEqual(
        [[len(each.indexes()) for each in args] for args in told], [[2, 0]])
