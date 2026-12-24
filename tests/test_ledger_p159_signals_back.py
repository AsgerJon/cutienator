"""
TestLedgerP159SignalsBack tests eighteen signals Qt alone sends in C++, which
had no place in their cute classes from 2026-12-08 to 2026-12-17 (the
ledger's P159): the fourteen a model tells of its rows and columns by, the
two of QFileSystemWatcher, 'QSocketNotifier.activated' and
'QTcpServer.pendingConnectionAvailable'. The last test asks Qt for every
signal it has.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
import os
import shutil
import socket
import sys
import tempfile
import time
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import Signal
from cutienator.occult import Rituals
from cutienator.QtCore import QAbstractItemModel, QAbstractListModel
from cutienator.QtCore import QCoreApplication, QFileSystemWatcher
from cutienator.QtCore import QMetaMethod, QMetaObject, QModelIndex
from cutienator.QtCore import QSocketDescriptor, QSocketNotifier
from cutienator.QtCore import QStringListModel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List

#  The signals of a model with a parent, a first and a last place.
CHANGES = ('rowsAboutToBeInserted', 'rowsInserted', 'rowsAboutToBeRemoved',
           'rowsRemoved', 'columnsAboutToBeInserted', 'columnsInserted',
           'columnsAboutToBeRemoved', 'columnsRemoved')
MOVES = ('rowsAboutToBeMoved', 'rowsMoved', 'columnsAboutToBeMoved',
         'columnsMoved')
RESETS = ('modelAboutToBeReset', 'modelReset')
#  What is left out on purpose: HTTP is deferred.
LEFT_OUT = ('QtHttpServer.QAbstractHttpServer.newWebSocketConnection',)


class TestLedgerP159SignalsBack(BaseTest):
  """Tests of the signals that were gone."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])

  def setUp(self) -> None:
    """What the functions connected note."""
    self.seen = []  # type: List[Any]

  def _note(self, model: Any) -> None:
    """Notes every signal of a model with what it hands over: an index by
    its row, or None for none."""

    def noting(name: str) -> Callable:
      """The function of one signal."""

      def note(*args: Any) -> None:
        """Notes the call."""
        self.seen.append((name, *(
            (one.row() if one.isValid() else None)
            if isinstance(one, QModelIndex) else one for one in args)))

      return note

    for name in (*CHANGES, *MOVES, *RESETS):
      getattr(model, name).connect(noting(name))

  @staticmethod
  def _wait(until: Callable[[], Any], seconds: float = 20.0) -> Any:
    """Lets Qt work until 'until' gives something true, or the time is
    up."""
    end = time.monotonic() + seconds
    while not until() and time.monotonic() < end:
      QCoreApplication.processEvents()
      time.sleep(0.004)
    return until()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  MODELS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_model_of_qt(self) -> None:
    """A model says what happens to its rows, before and after."""
    model = QStringListModel(['a', 'b', 'c'])
    self._note(model)
    self.assertTrue(model.insertRows(1, 2))
    self.assertTrue(model.removeRows(0, 1))
    self.assertTrue(
        model.moveRows(QModelIndex(), 0, 1, QModelIndex(), 3))
    model.setStringList(['x'])
    self.assertEqual(self.seen, [
        ('rowsAboutToBeInserted', None, 1, 2), ('rowsInserted', None, 1, 2),
        ('rowsAboutToBeRemoved', None, 0, 0), ('rowsRemoved', None, 0, 0),
        ('rowsAboutToBeMoved', None, 0, 0, None, 3),
        ('rowsMoved', None, 0, 0, None, 3),
        ('modelAboutToBeReset',), ('modelReset',)])

  def test_columns(self) -> None:
    """The same of its columns, and of what is under an item."""
    if 'QtGui' not in Rituals.getInstalledParts():
      raise SkipTest('QtGui is not installed here')
    from cutienator.QtGui import QStandardItem, QStandardItemModel
    model = QStandardItemModel(1, 1)
    self._note(model)
    model.insertColumns(1, 2)
    model.removeColumns(0, 1)
    model.setItem(0, 0, QStandardItem('a'))
    del self.seen[4:]
    self.assertEqual(self.seen, [
        ('columnsAboutToBeInserted', None, 1, 2),
        ('columnsInserted', None, 1, 2),
        ('columnsAboutToBeRemoved', None, 0, 0),
        ('columnsRemoved', None, 0, 0)])
    self.seen.clear()
    model.item(0).appendRow(QStandardItem('b'))
    self.assertIn(('rowsInserted', 0, 0, 0), self.seen)

  def test_model_of_a_program(self) -> None:
    """A model of a program tells by 'beginInsertRows' and its like, and may
    connect in the body of its class."""
    seen = self.seen

    class Words(QAbstractListModel):
      """Holds words."""

      def __init__(self) -> None:
        """No word yet."""
        super().__init__()
        self.words = []  # type: List[str]

      def rowCount(self, parent: Any = None) -> int:
        """How many there are."""
        return len(self.words)

      def data(self, index: Any, role: int = 0) -> Any:
        """The word of a row."""
        return self.words[index.row()] if role == 0 else None

      def add(self, word: str) -> None:
        """One more."""
        place = len(self.words)
        self.beginInsertRows(QModelIndex(), place, place)
        self.words.append(word)
        self.endInsertRows()

      @QAbstractListModel.rowsInserted.connect
      def onInserted(self, parent: Any, first: int, last: int) -> None:
        """Notes the word that came."""
        seen.append(self.words[first:last + 1])

    words = Words()
    words.rowsAboutToBeInserted.connect(
        lambda *_: seen.append(len(words.words)))
    words.add('a')
    words.add('b')
    self.assertEqual(seen, [0, ['a'], 1, ['b']])

  def test_emitted_by_a_program(self) -> None:
    """A program sends each as any signal, and a wrong argument is
    refused."""
    model = QStringListModel([*'abcdefgh'])
    index = model.index(1, 0)
    self._note(model)
    places = {name: (0, 0) if 'column' in name else (3, 4)
              for name in (*CHANGES, *MOVES)}
    top = QModelIndex()
    for name in CHANGES:
      getattr(model, name).emit(top, *places[name])
    for name in MOVES:
      getattr(model, name).emit(
          top, *places[name], top, 1 if 'column' in name else 7)
    for name in RESETS:
      getattr(model, name).emit()
    self.assertEqual(self.seen, [
        *((name, None, *places[name]) for name in CHANGES),
        *((name, None, *places[name], None, 1 if 'column' in name else 7)
          for name in MOVES),
        *((name,) for name in RESETS)])
    #  Rows the model has not end a view of Qt (the ledger's P248).
    with self.assertRaises(ValueError):
      model.rowsAboutToBeMoved.emit(index, 3, 4, top, 5)
    for wrong in ((), (1, 2, 3), (index, 'a', 1)):
      with self.assertRaises(DispatchException):
        model.rowsInserted.emit(*wrong)
    for name in (*CHANGES, *MOVES, *RESETS):
      self.assertIsInstance(
          QAbstractItemModel.__dict__[name], Signal, name)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  FILES AND SOCKETS  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_watched_files(self) -> None:
    """A file that is written to, and a folder that gets one more."""
    folder = tempfile.mkdtemp(prefix='cutienator_')
    self.addCleanup(shutil.rmtree, folder, True)
    path = os.path.join(folder, 'a.txt')
    with open(path, 'w') as file:
      file.write('a')
    watcher = QFileSystemWatcher([folder, path])
    files, folders = [], []  # type: List[str], List[str]
    watcher.fileChanged.connect(files.append)
    watcher.directoryChanged.connect(folders.append)
    with open(path, 'a') as file:
      file.write('b')
    self.assertTrue(self._wait(lambda: files))
    with open(os.path.join(folder, 'b.txt'), 'w'):
      pass
    self.assertTrue(self._wait(lambda: folders))
    self.assertEqual({*files}, {path})
    self.assertEqual({*folders}, {folder})

  def test_socket_to_be_read(self) -> None:
    """A socket that can be read, in both forms of the signal."""
    first, second = socket.socketpair()
    self.addCleanup(first.close)
    self.addCleanup(second.close)
    notifier = QSocketNotifier(first.fileno(), QSocketNotifier.Type.Read)
    numbers = []  # type: List[int]

    def ready(*args: Any) -> None:
      """Reads what is there."""
      self.seen.append(args)
      first.recv(9)

    notifier.activated[int].connect(numbers.append)
    notifier.activated.connect(ready)
    second.send(b'x')
    self.assertTrue(self._wait(lambda: self.seen and numbers))
    descriptor, kind = self.seen[0]
    self.assertIsInstance(descriptor, QSocketDescriptor)
    self.assertTrue(descriptor.isValid())
    self.assertIs(kind, QSocketNotifier.Type.Read)
    self.assertEqual(numbers[0], first.fileno())
    notifier.setEnabled(False)

  def test_waiting_connection(self) -> None:
    """A server tells that a connection waits to be taken."""
    if 'QtNetwork' not in Rituals.getInstalledParts():
      raise SkipTest('QtNetwork is not installed here')
    from cutienator.QtNetwork import QHostAddress, QTcpServer, QTcpSocket
    server, client = QTcpServer(), QTcpSocket()
    self.assertTrue(server.listen(QHostAddress('127.0.0.1'), 0))
    server.pendingConnectionAvailable.connect(
        lambda: self.seen.append(server.hasPendingConnections()))
    client.connectToHost('127.0.0.1', server.serverPort())
    self.assertTrue(self._wait(lambda: self.seen))
    self.assertEqual(self.seen, [True])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  EVERY SIGNAL # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_barrier(self) -> None:
    """It says when it is done, and how."""
    if 'QtTaskTree' not in Rituals.getInstalledParts():
      raise SkipTest('QtTaskTree is not installed here')
    from cutienator.QtTaskTree import DoneResult, QBarrier
    barrier = QBarrier()
    barrier.done.connect(self.seen.append)
    barrier.setLimit(2)
    barrier.start()
    barrier.advance()
    self.assertEqual(self.seen, [])
    barrier.advance()
    self.assertEqual(self.seen, [DoneResult.Success])
    barrier.start()
    barrier.stopWithResult(DoneResult.Error)
    barrier.done.emit(DoneResult.Success)
    self.assertEqual(
        self.seen[1:], [DoneResult.Error, DoneResult.Success])

  def test_every_signal(self) -> None:
    """Each signal the method list of a class of Qt has is a 'Signal' of its
    cute class, and each of its arguments is one a function is handed (the
    ledger's P7)."""
    if 'QtWidgets' in Rituals.getInstalledParts():
      #  The types of QtGui have a name once it is there.
      importlib.import_module('cutienator.QtWidgets').QWidget
    import cutienator
    missing, refused, total = [], [], 0
    for partName in sorted(os.listdir(os.path.dirname(cutienator.__file__))):
      if partName not in Rituals.getInstalledParts():
        continue
      part = importlib.import_module('cutienator.%s' % partName)
      for name in part.__class_files__:
        try:
          cls = getattr(part, name)
          meta = QMetaObject._cuteAt(Rituals.callFrom(
              partName, 'ritual_method_list_%s' % (
                  cls.__dict__['__qt_class__'].replace('::', '_'))))
        except (AttributeError, KeyError, NotImplementedError):
          continue
        for index in range(meta.methodOffset(), meta.methodCount()):
          method = meta.method(index)
          if method.methodType() != QMetaMethod.MethodType.Signal:
            continue
          total += 1
          word = method.name().data().decode()
          where = '%s.%s.%s' % (partName, name, word)
          found = [one.__dict__[word] for one in cls.__mro__
                   if isinstance(one.__dict__.get(word, None), Signal)]
          if not found:
            missing.append(where)
            continue
          try:
            self._readEach(found[0], method)
          except TypeError as error:
            refused.append('%s: %s' % (where, error))
    self.assertEqual([one for one in missing if one not in LEFT_OUT], [])
    self.assertEqual(refused, [])
    self.assertGreater(total, 100)

  @staticmethod
  def _readEach(signal: Signal, method: Any) -> None:
    """Makes what reads each argument of a signal."""
    for place, given in enumerate(signal._findMethodForms(method, None)[0]):
      typeId = method.parameterType(place)
      if Signal._makeLender(given, method, place, typeId) is None:
        Signal._makeReader(given, typeId)
