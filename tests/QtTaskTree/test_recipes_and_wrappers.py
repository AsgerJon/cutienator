"""
TestRecipesAndWrappers runs recipes made of copies and of parts that have
changed places, and the tasks that send, ask and start a program. By hand:
Charon leaves what works on the network and starts programs to it, and has
no items of a recipe to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, List
from unittest import SkipTest

from cutienator.QtCore import QByteArray, QCoreApplication, QEvent, QObject
from cutienator.QtCore import QProcess, QStringList, QThreadPool
from cutienator.QtCore import QTimerEvent, QUrl
from cutienator.QtNetwork import QHostAddress, QNetworkAccessManager
from cutienator.QtNetwork import QNetworkRequest, QSslError, QTcpServer
from cutienator.occult import Rituals

from tests.QtNetwork.test_own_reply import Answer
from tests.noted_test import NotedTest

if 'QtTaskTree' not in Rituals.getInstalledParts():
  raise SkipTest('QtTaskTree is not installed here')

from cutienator.QtTaskTree import Do, DoneResult, DoneWith, Else, ElseIf
from cutienator.QtTaskTree import ElseIfItem, ElseItem, ExecutableItem, For
from cutienator.QtTaskTree import Forever, Group, GroupItem, If, Iterator
from cutienator.QtTaskTree import QNetworkReplyWrapper, QProcessTaskAdapter
from cutienator.QtTaskTree import QProcessTaskDeleter, QSyncTask
from cutienator.QtTaskTree import QTaskInterface, QTaskTree
from cutienator.QtTaskTree import QTcpSocketWrapper, QThreadFunctionBase
from cutienator.QtTaskTree import RepeatIterator, Storage, StorageBase
from cutienator.QtTaskTree import Then, ThenItem

HERE = QHostAddress(QHostAddress.SpecialAddress.LocalHost)
KIND = QNetworkAccessManager.Operation


class Manager(QNetworkAccessManager):
  """Answers each request itself, and keeps what was asked."""

  def __init__(self) -> None:
    """Nobody has asked yet."""
    super().__init__()
    self.asked = []  # type: List[Any]

  def createRequest(self, kind: QNetworkAccessManager.Operation,
                    request: QNetworkRequest, data: Any = None) -> Any:
    """Notes what is asked, and answers it."""
    body = bytes(data.readAll()) if data is not None else b''
    verb = request.attribute(
        QNetworkRequest.Attribute.CustomVerbAttribute).value()
    self.asked.append((kind, request.url().toString(), body,
                       bytes(verb) if verb is not None else b''))
    return Answer(request, b'needle', kind)


class TestRecipesAndWrappers(NotedTest):
  """The items of a recipe, and the tasks around sockets and programs."""

  @classmethod
  def setUpClass(cls) -> None:
    """A task tree needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def setUp(self) -> None:
    """No task has run yet."""
    super().setUp()
    self.ran = []  # type: List[str]

  def task(self, word: str, isGood: bool = True) -> QSyncTask:
    """Gives a task that notes a word, and is done with success or not."""
    return QSyncTask(lambda: self.ran.append(word) or isGood)

  def assertRuns(self, recipe: Any, *words: str,
                 isGood: bool = True) -> None:
    """Asserts which tasks run in a recipe, and how it ends."""
    del self.ran[:]
    found = QTaskTree.runBlocking(
        recipe if isinstance(recipe, Group) else Group([recipe]))
    self.assertEqual(self.ran, [*words])
    self.assertEqual(found, DoneWith.Success if isGood else DoneWith.Error)

  def test_copied_and_changed_over(self) -> None:
    """A copy does what the first does, and two that change places do what
    the other did."""
    task = self.task
    for kind, make, recipe in (
        (Do, lambda word: Do([task(word)]), lambda one: For(1) >> one),
        (Then, lambda word: Then([task(word)]), lambda one: one.body()),
        (Else, lambda word: Else([task(word)]), lambda one: one.body()),
        (If, lambda word: If(task(word)), lambda one: one.condition()),
        (ElseIf, lambda word: ElseIf(task(word)),
         lambda one: one.condition()),
        (GroupItem, lambda word: GroupItem([task(word)]),
         lambda one: one)):
      with self.subTest(kind=kind.__name__):
        one, two = make('a'), make('b')
        copy = kind(one)
        self.assertRuns(recipe(copy), 'a')
        one.swap(two)
        self.assertRuns(recipe(one), 'b')
        self.assertRuns(recipe(two), 'a')
        #  The copy has a life of its own.
        self.assertRuns(recipe(copy), 'a')

  def test_again_and_again(self) -> None:
    """How often a part runs goes with it, copied or changed over."""
    one, two = For(1), For(3)
    body = Do([self.task('a')])
    copy = For(two)
    self.assertRuns(copy >> body, 'a', 'a', 'a')
    one.swap(two)
    self.assertRuns(one >> body, 'a', 'a', 'a')
    self.assertRuns(two >> body, 'a')
    once, twice = [
        For(RepeatIterator(count)).iterator() for count in (1, 2)]
    again = Iterator(twice)
    self.assertRuns(For(again) >> body, 'a', 'a')
    once.swap(twice)
    self.assertRuns(For(once) >> body, 'a', 'a')
    self.assertRuns(For(twice) >> body, 'a')
    #  An iterator within a group is what a 'For' makes of it.
    self.assertRuns(
        Group([GroupItem(RepeatIterator(2)), self.task('b')]), 'b', 'b')

  def test_until_it_fails(self) -> None:
    """A part that runs for ever ends with the first error."""

    def step() -> bool:
      """The third one fails."""
      self.ran.append('x')
      return len(self.ran) < 3

    self.assertRuns(
        Group(Forever(Forever([QSyncTask(step)]))), 'x', 'x', 'x',
        isGood=False)

  def test_items_of_nothing(self) -> None:
    """An item with nothing in it, of each kind, runs nothing."""
    kinds = GroupItem.Type
    for item in (GroupItem(), GroupItem(kinds.List), GroupItem(kinds.Group),
                 GroupItem(GroupItem.GroupData())):
      self.assertRuns(Group([self.task('a'), item, self.task('b')]),
                      'a', 'b')
    self.assertRuns(Group([self.task('a'), GroupItem.groupHandler(
        GroupItem.GroupHandler(GroupItem.GroupHandler())),
        self.task('b')]), 'a', 'b')
    #  At a handler that makes no task Qt stops taking items in, and says
    #  so.
    empty = GroupItem.TaskHandler(GroupItem.TaskHandler())
    for item in (GroupItem(empty), ExecutableItem(empty),
                 GroupItem(GroupItem(empty).taskHandler())):
      self.assertRuns(Group([self.task('a'), item, self.task('b')]), 'a')
    one = GroupItem(kinds.List)
    one.addChildren([self.task('c')])
    self.assertRuns(Group([one]), 'c')
    copy = ExecutableItem(self.task('d'))
    self.assertRuns(copy.withLog('d'), 'd')

  def test_stores(self) -> None:
    """A store is the same as its copy, and as no other."""
    one, two = StorageBase(Storage[dict]()), StorageBase(Storage[dict]())
    copy = StorageBase(one)
    self.assertTrue(copy == one)
    self.assertFalse(copy == two)
    one.swap(two)
    self.assertTrue(copy == two)
    self.assertFalse(copy == one)

  def test_if_this_then_that(self) -> None:
    """The first condition that holds says what runs."""
    for isFirst, isSecond, words in (
        (True, True, ('if', 'one')), (False, True, ('if', 'or', 'two')),
        (False, False, ('if', 'or', 'three'))):
      with self.subTest(isFirst=isFirst, isSecond=isSecond):
        choice = If(self.task('if', isFirst)) >> Then([
            self.task('one')]) >> ElseIf(self.task('or', isSecond)) >> (
                Then([self.task('two')])) >> Else([self.task('three')])
        self.assertIsInstance(choice, ElseItem)
        self.assertRuns(ExecutableItem(choice), *words)

  def test_items_of_a_choice(self) -> None:
    """The parts of a choice, copied and changed over."""
    first, second = [
        If(self.task('if')) >> Then([self.task(word)]) for word in 'ab']
    copy = ThenItem(first)
    first.swap(second)
    self.assertRuns(ExecutableItem(first), 'if', 'b')
    self.assertRuns(ExecutableItem(second), 'if', 'a')
    self.assertRuns(ExecutableItem(copy), 'if', 'a')
    no = If(self.task('no', False)) >> Then([])
    one, two = [no >> Else([self.task(word)]) for word in 'cd']
    copy = ElseItem(one)
    one.swap(two)
    self.assertRuns(ExecutableItem(one), 'no', 'd')
    self.assertRuns(ExecutableItem(two), 'no', 'c')
    self.assertRuns(ExecutableItem(copy), 'no', 'c')
    one, two = [no >> ElseIf(self.task(word)) for word in 'ef']
    copy = ElseIfItem(one)
    one.swap(two)
    self.assertRuns(one.nextCondition(), 'f')
    self.assertRuns(two.nextCondition(), 'e')
    self.assertRuns(copy.nextCondition(), 'e')

  def test_sent(self) -> None:
    """The task that sends data to a place. It is done when it parts, and
    with an error when the other end does so first."""
    server = QTcpServer()
    self.assertTrue(server.listen(HERE))
    self.addCleanup(server.close)
    one, begun, done = self.noting(
        QTcpSocketWrapper, 'event')(), [], []
    one.started.connect(lambda: begun.append(one.socket().peerPort()))
    one.done.connect(done.append)
    self.assertIsNone(one.socket())
    one.setAddress(HERE)
    one.setPort(server.serverPort())
    one.setData(QByteArray(b'needle'))
    one.start()
    self.until(lambda: begun and server.hasPendingConnections())
    self.assertEqual(begun, [server.serverPort()])
    there = server.nextPendingConnection()
    self.until(lambda: there.bytesAvailable() == 6)
    self.assertEqual(bytes(there.readAll()), b'needle')
    self.assertEqual(done, [])
    one.socket().disconnectFromHost()
    self.until(lambda: done)
    self.assertEqual(done, [DoneResult.Success])
    self.assertIsNone(one.socket())
    del done[:]
    one.start()
    self.until(server.hasPendingConnections)
    server.nextPendingConnection().disconnectFromHost()
    self.until(lambda: done)
    self.assertEqual(done, [DoneResult.Error])
    self.assertTaken(one)
    #  Where nobody listens it is done with an error.
    port = server.serverPort()
    server.close()
    one.setPort(port)
    one.start()
    self.until(lambda: len(done) == 2)
    self.assertEqual(done[1], DoneResult.Error)

  def assertTaken(self, one: QObject) -> None:
    """Asserts that events come to an object, which takes that of a timer
    and tells who is connected when it is done."""
    for event, taken in ((QTimerEvent(12345), True),
                         (QEvent(QEvent.Type.Show), False)):
      self.assertIs(QCoreApplication.sendEvent(one, event), taken)
      self.assertNoted(one, 'event', type(event).__name__, gives=taken)
    told = self.noting(type(one).__mro__[1])()
    for result in (DoneResult.Error, DoneResult.Success):
      self.assertTold(told, 'done', result)

  def test_asked(self) -> None:
    """The task that asks a manager, in each way there is."""
    manager = Manager()
    one, done = self.noting(QNetworkReplyWrapper, 'event')(), []
    one.done.connect(done.append)
    one.start()
    self.assertEqual(done, [DoneResult.Error])
    one.setNetworkAccessManager(manager)
    one.setRequest(QNetworkRequest(QUrl('hay:stack')))
    one.setData(QByteArray(b'data'))
    one.setVerb(QByteArray(b'LIST'))
    for kind, body, verb in (
        (KIND.GetOperation, b'', b''), (KIND.HeadOperation, b'', b''),
        (KIND.PutOperation, b'data', b''),
        (KIND.PostOperation, b'data', b''),
        (KIND.DeleteOperation, b'', b''),
        (KIND.CustomOperation, b'data', b'LIST')):
      with self.subTest(kind=kind):
        del done[:]
        one.setOperation(kind)
        self.assertIsNone(one.reply())
        one.start()
        reply = one.reply()
        self.assertIsInstance(reply, Answer)
        self.assertEqual(manager.asked[-1], (kind, 'hay:stack', body, verb))
        self.until(lambda: done)
        self.assertEqual(done, [DoneResult.Success])
        self.assertIsNone(one.reply())
    self.assertTaken(one)
    wrong = [QSslError(QSslError.SslError.SelfSignedCertificate)]
    told = []
    one.sslErrors.connect(
        lambda errors: told.append([each.error() for each in errors]))
    one.sslErrors.emit(wrong)
    self.assertEqual(told, [[QSslError.SslError.SelfSignedCertificate]])

  def program(self, words: str) -> QProcess:
    """Gives a program of Python that has not begun."""
    out = QProcess()
    out.setProgram(sys.executable)
    out.setArguments(QStringList(['-c', words]))
    return out

  def test_program(self) -> None:
    """A program that ends well or not, as the task it is."""
    for words, wanted in (('pass', DoneResult.Success),
                          ('raise SystemExit(3)', DoneResult.Error),
                          (None, DoneResult.Error)):
      with self.subTest(words=words):
        process, line, done = self.program(words or ''), (
            QTaskInterface()), []
        if words is None:
          process.setProgram('/no/such/program')
        line.done.connect(done.append)
        make = QProcessTaskAdapter(QProcessTaskAdapter())
        make(process, line)
        self.until(lambda: done)
        self.assertEqual(done, [wanted])
        self.until(lambda: (
            process.state() == QProcess.ProcessState.NotRunning))

  def test_reported(self) -> None:
    """Who waits for a task hears how it was done with."""
    line, done = QTaskInterface(), []
    line.done.connect(done.append)
    for each in (DoneResult.Error, DoneResult.Success):
      line.reportDone(each)
    self.assertEqual(done, [DoneResult.Error, DoneResult.Success])

  def test_program_that_goes_on(self) -> None:
    """One that still runs is ended elsewhere, and can be waited for."""
    process, gone = self.program('import time; time.sleep(60)'), []
    #  The process itself is parted from all who listen; what is its own
    #  goes with it.
    own = QObject(process)
    own.destroyed.connect(lambda: gone.append(1))
    process.start()
    self.assertTrue(process.waitForStarted(30000))
    number = process.processId()
    QProcessTaskDeleter()(process)
    QProcessTaskDeleter.syncAll()
    self.assertEqual(gone, [1])
    if os.name == 'posix':
      with self.assertRaises(ProcessLookupError):
        os.kill(number, 0)
    idle = self.program('pass')
    own = QObject(idle)
    own.destroyed.connect(lambda: gone.append(2))
    QProcessTaskDeleter()(idle)
    self.assertEqual(gone, [1, 2])

  def test_threads(self) -> None:
    """Which threads a function of a task runs on."""
    one, pool = QThreadFunctionBase(), QThreadPool()
    self.assertIsNone(one.threadPool())
    one.setThreadPool(pool)
    self.assertIs(one.threadPool(), pool)
    one.setThreadPool(None)
    self.assertIsNone(one.threadPool())
    #  Nothing runs, and there is nothing to wait for.
    QThreadFunctionBase.syncAll()

  def test_told_of_the_end(self) -> None:
    """A tree tells how it was done with."""
    for each in (DoneWith.Success, DoneWith.Error, DoneWith.Cancel):
      self.assertTold(QTaskTree(), 'done', each)
