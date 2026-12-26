"""
TestRunAndLocked goes on where the tests of processes, files, settings and
threads end: programs begun in other ways, a file that Qt made, locks that
wait for a while, settings of the whole program, a slot found by its name.
By hand: each needs a program, a file or a thread.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import signal
import sys
import threading
import time
from array import array
from typing import Any, List

from cutienator.cute import Slot
from cutienator.QtCore import QBasicReadWriteLock, QCommandLineOption
from cutienator.QtCore import QCommandLineParser, QCoreApplication
from cutienator.QtCore import QDeadlineTimer, QFile, QFileDevice
from cutienator.QtCore import QInternal, QIODevice, QLibrary, QLockFile
from cutienator.QtCore import QMetaObject, QMutex, QObject, QProcess
from cutienator.QtCore import QReadLocker, QReadWriteLock, QResource
from cutienator.QtCore import QSemaphore, QSemaphoreReleaser, QSettings
from cutienator.QtCore import QString, QStringList, QSystemSemaphore
from cutienator.QtCore import QTemporaryFile, QTimer, QVariant
from cutienator.QtCore import QWaitCondition, QWriteLocker

from tests.cute.own_program import runProgram
from tests.in_folder import InFolder
from tests.QtCore.test_resources import pack

WAIT = 60000
READ = QIODevice.OpenModeFlag.ReadOnly
WRITE = QIODevice.OpenModeFlag.WriteOnly

#  A program that says its version, its help or a mistake by Qt, and ends.
SPEAKER = """
import sys
from cutienator.QtCore import QCommandLineParser, QCoreApplication
app = QCoreApplication(sys.argv)
app.setApplicationName('speaker')
app.setApplicationVersion('4.2')
one = QCommandLineParser()
one.setApplicationDescription('It speaks.')
if sys.argv[1] == 'version':
  one.showVersion()
elif sys.argv[1] == 'help':
  one.showHelp()
elif sys.argv[1] == 'message':
  kind = QCommandLineParser.MessageType.Information
  QCommandLineParser.showMessageAndExit(kind, 'as you like')
print('never said')
"""


class Named(QObject):
  """Has slots that Qt finds by their names."""

  def __init__(self) -> None:
    """Heard nothing."""
    super().__init__()
    self.heard = []  # type: List[Any]

  @Slot(str)
  def on_child_objectNameChanged(self, name: str) -> None:
    """For the child called 'child'."""
    self.heard.append(name)


class TestRunAndLocked(InFolder):
  """QProcess, QFile, QSettings, the locks and QMetaObject."""

  @classmethod
  def setUpClass(cls) -> None:
    """What waits needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  @staticmethod
  def words(code: str) -> QStringList:
    """Gives what Python is handed to run some code."""
    return QStringList(['-I', '-c', code])

  def test_begun_in_other_ways(self) -> None:
    """By 'start' alone, by 'open', and from one line of words."""
    say = "print('here', input())"
    for name in ('start', 'open'):
      with self.subTest(name=name):
        one = QProcess()
        one.setProgram(sys.executable)
        one.setArguments(self.words(say))
        getattr(one, name)(QIODevice.OpenModeFlag.ReadWrite)
        self.assertTrue(one.waitForStarted(WAIT))
        one.write(b'you\n')
        self.assertTrue(one.waitForReadyRead(WAIT))
        self.assertTrue(one.waitForFinished(WAIT))
        self.assertEqual(bytes(one.readAll()).split(), [b'here', b'you'])
        self.assertEqual(one.bytesToWrite(), 0)
        one.close()
        self.assertFalse(one.isOpen())
    one = QProcess()
    one.startCommand('"%s" -I -c "print(5 * \'ab\')"' % sys.executable, READ)
    self.assertTrue(one.waitForFinished(WAIT))
    self.assertEqual(bytes(one.readAll()).split(), [b'ababababab'])
    one.closeReadChannel(QProcess.ProcessChannel.StandardOutput)

  def test_asked_to_end(self) -> None:
    """Politely: Python ends of it, on a system that has signals."""
    one = QProcess()
    one.start(sys.executable, self.words('input()'))
    self.assertTrue(one.waitForStarted(WAIT))
    if os.name == 'nt':
      one.kill()
    else:
      one.terminate()
    self.assertTrue(one.waitForFinished(WAIT))
    self.assertEqual(one.exitStatus(), QProcess.ExitStatus.CrashExit)
    if os.name != 'nt':
      self.assertEqual(one.exitCode(), signal.SIGTERM.value)

  def test_left_alone(self) -> None:
    """One that lives on without its QProcess."""
    one = QProcess()
    one.setProgram(sys.executable)
    one.setArguments(self.words("open('was.txt', 'w').write('x')"))
    one.setWorkingDirectory(self.folder)
    begun, number = one.startDetached()
    self.assertTrue(begun)
    self.assertGreater(number, 0)
    end = time.monotonic() + 60
    while not (os.path.exists('was.txt') and self.read('was.txt')):
      self.assertLess(time.monotonic(), end)
      time.sleep(0.01)
    self.assertEqual(one.state(), QProcess.ProcessState.NotRunning)

  def test_state_of_a_program(self) -> None:
    """A class of a program may set the state itself, and is told."""

    class Own(QProcess):
      """Sets it."""

      def begin(self) -> None:
        """As if it had begun."""
        self.setProcessState(QProcess.ProcessState.Running)

    one, told = Own(), []
    one.stateChanged.connect(told.append)
    one.begin()
    self.assertEqual(one.state(), QProcess.ProcessState.Running)
    one.setProcessState(QProcess.ProcessState.NotRunning)
    self.assertEqual(told, [QProcess.ProcessState.Running,
                            QProcess.ProcessState.NotRunning])
    if os.name != 'nt':
      parts = QProcess.UnixProcessParameters()
      flag = QProcess.UnixProcessFlag.CloseFileDescriptors
      one.setUnixProcessParameters(flag)
      self.assertEqual(one.unixProcessParameters().flags, flag)
      self.assertNotEqual(parts.flags, flag)

  def test_file_qt_made(self) -> None:
    """A QTemporaryFile of a resource, which only Qt can make: every
    function of a file, on an object of its own."""
    data = pack({'some.txt': b'one\ntwo\nthree'})
    self.assertTrue(QResource.registerResource(data))
    self.addCleanup(QResource.unregisterResource, data)
    self.assertIsNone(QTemporaryFile.createNativeFile('there.txt'))
    for given in (':/some.txt', QFile(':/some.txt')):
      with self.subTest(given=type(given).__name__):
        one = QTemporaryFile.createNativeFile(given)
        self.assertIs(type(one), QTemporaryFile)
        self.assertFalse(one.uglySide.isOurs())
        name = one.fileName()
        self.assertTrue(os.path.exists(name))
        self.assertEqual((one.size(), one.pos()), (13, 0))
        one.close()
        self.assertTrue(one.open(QIODevice.OpenModeFlag.ReadWrite))
        self.assertFalse(one.isSequential())
        self.assertFalse(one.atEnd())
        self.assertTrue(one.seek(4))
        self.assertEqual((one.pos(), bytes(one.readLine())), (4, b'two\n'))
        self.assertTrue(one.resize(7))
        self.assertEqual(one.size(), 7)
        right = QFileDevice.Permission
        self.assertTrue(
            one.setPermissions(right.ReadOwner | right.WriteOwner))
        self.assertTrue(one.permissions() & right.ReadOwner)
        self.assertFalse(one.permissions() & right.ExeOwner)
        one.remove()
        self.assertFalse(os.path.exists(name))

  def test_opened_with_rights(self) -> None:
    """A new file, and who may read it; and one that is thrown away."""
    one, right = QFile('new.txt'), QFileDevice.Permission
    self.assertTrue(one.open(WRITE, right.ReadOwner | right.WriteOwner))
    one.write(b'x')
    one.close()
    if os.name != 'nt':
      self.assertEqual(os.stat('new.txt').st_mode & 0o777, 0o600)
    self.assertIsInstance(QFile.supportsMoveToTrash(), bool)
    self.assertFalse(QFile('none.txt').moveToTrash())

  def test_library(self) -> None:
    """A function of the library of C, by its name."""
    if not sys.platform.startswith('linux'):
      self.skipTest('the library of C has another name here')
    place = QLibrary.resolve('c', 6, 'abs')
    self.assertEqual(QLibrary.resolve('c', '6', 'abs'), place)
    call = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_int)(place)
    self.assertEqual(call(-7), 7)
    self.assertIsNone(QLibrary.resolve('no such library', 'abs'))
    one = QLibrary()
    one.setFileNameAndVersion('c', 6)
    self.assertEqual(one.resolve('abs'), place)

  def test_settings_of_the_program(self) -> None:
    """Those of its organization and name, kept in a folder of the test."""
    ini, user = QSettings.Format.IniFormat, QSettings.Scope.UserScope
    before = (QSettings.defaultFormat(), self.app.organizationName(),
              self.app.applicationName())
    self.addCleanup(QSettings.setDefaultFormat, before[0])
    self.addCleanup(self.app.setOrganizationName, before[1])
    self.addCleanup(self.app.setApplicationName, before[2])
    QSettings.setPath(ini, user, self.folder)
    QSettings.setDefaultFormat(ini)
    self.app.setOrganizationName('Those')
    self.app.setApplicationName('Thing')
    one = QSettings()
    one.setValue('key', QVariant('word'))
    one.sync()
    self.assertTrue(one.fileName().endswith('Those/Thing.ini'))
    self.assertIn(b'key=word', self.read('Those/Thing.ini'))
    same = QSettings(user)
    self.assertEqual(same.value('key').toString(), 'word')
    self.assertEqual(same.scope(), user)
    #  With names it is the format of the system, whatever was set; nothing
    #  is written there, as that lies outside of the folder of the test.
    other = QSettings(user, 'Those', 'Thing')
    self.assertEqual(
        (other.applicationName(), other.scope(), other.format()),
        ('Thing', user, QSettings.Format.NativeFormat))

  def test_command_line(self) -> None:
    """What was asked for, and the programs that only say something."""
    one = QCommandLineParser()
    one.addOption(QCommandLineOption('v', 'speaks more'))
    before = self.app.arguments()
    one.process(self.app)
    self.assertFalse(one.isSet('v'))
    self.assertEqual(len(one.positionalArguments()), max(len(before) - 1, 0))
    self.assertEqual(
        runProgram(SPEAKER, 'version').strip(), 'speaker 4.2')
    said = runProgram(SPEAKER, 'help')
    self.assertIn('It speaks.', said)
    self.assertNotIn('never said', said)
    self.assertEqual(
        runProgram(SPEAKER, 'message').strip(), 'as you like')

  def test_waited_for_a_while(self) -> None:
    """A lock another thread has, a number that is used up, a condition
    nobody meets."""
    held, few = QMutex(), QSemaphore(2)
    self.assertTrue(held.try_lock())
    taken = []
    thread = threading.Thread(target=lambda: taken.append(held.try_lock()))
    thread.start()
    thread.join()
    self.assertEqual(taken, [False])
    begin = time.monotonic()
    self.assertFalse(few.tryAcquire(3, 40))
    self.assertGreaterEqual(time.monotonic() - begin, 0.035)
    self.assertTrue(few.tryAcquire(2, 40))
    self.assertEqual(few.available(), 0)
    for make in (lambda: QSemaphoreReleaser(few),
                 lambda: QSemaphoreReleaser(few, 1)):
      one = make()
      self.assertIs(one.semaphore(), few)
      del one
    self.assertEqual(few.available(), 2)
    kept = QWaitCondition()
    self.assertFalse(kept.wait(held, 10))
    held.unlock()
    both = QReadWriteLock()
    both.lockForWrite()
    self.assertFalse(kept.wait(both, 10))
    both.unlock()

  def test_locked_again(self) -> None:
    """A locker lets go and takes hold again."""
    one = QReadWriteLock()
    for make, reads in ((QWriteLocker, False), (QReadLocker, True)):
      with self.subTest(make=make.__name__):
        locker = make(one)
        self.assertIs(locker.readWriteLock(), one)
        self.assertFalse(one.tryLockForWrite())
        locker.unlock()
        self.assertTrue(one.tryLockForWrite())
        one.unlock()
        locker.relock()
        self.assertEqual(one.tryLockForRead(), reads)
        if reads:
          one.unlock()
        del locker
        self.assertTrue(one.tryLockForWrite())
        one.unlock()

  def test_simplest_lock(self) -> None:
    """The one that all others stand on."""
    one, soon = QBasicReadWriteLock(), QDeadlineTimer(20)
    self.assertTrue(one.tryLockForWrite(soon))
    self.assertFalse(one.tryLockForWrite(QDeadlineTimer(20)))
    self.assertFalse(one.tryLockForRead(QDeadlineTimer(20)))
    one.unlock()
    one.lock_shared()
    self.assertTrue(one.try_lock_shared())
    self.assertFalse(one.try_lock())
    one.unlock_shared()
    one.unlock_shared()
    self.assertTrue(one.try_lock())
    one.unlock()

  def test_semaphore_by_its_word(self) -> None:
    """A word of old, and the key made of it."""
    word = 'cutienator%d' % os.getpid()
    key = QSystemSemaphore.legacyNativeKey(word)
    if not QSystemSemaphore.isKeyTypeSupported(key.type()):
      self.skipTest('this system has none')
    mode = QSystemSemaphore.AccessMode.Create
    one = QSystemSemaphore(word, 1, mode)
    self.assertEqual((one.key(), one.nativeIpcKey()), (word, key))
    self.assertTrue(one.acquire(), one.errorString())
    self.assertTrue(one.release())
    one.setKey(word + 'b', 1, mode)
    self.assertEqual(one.key(), word + 'b')
    safe = QSystemSemaphore.platformSafeKey(word + 'c')
    one.setNativeKey(safe, 1, mode)
    self.assertEqual(one.nativeIpcKey(), safe)
    one.setNativeKey(safe.nativeKey(), 1, mode, safe.type())
    self.assertEqual(one.nativeIpcKey(), safe)

  def test_age_of_a_lock(self) -> None:
    """After which it counts as left behind."""
    one = QLockFile('lock')
    one.setStaleLockTime(1500)
    self.assertEqual(one.staleLockTimeAsDuration(), 1500)

  def test_found_by_name(self) -> None:
    """A slot named after a child and its signal is connected."""
    one = Named()
    child = QObject(one)
    child.setObjectName('child')
    QMetaObject.connectSlotsByName(one)
    child.setObjectName('other')
    self.assertEqual(one.heard, ['other'])

  def test_signal_by_its_number(self) -> None:
    """Sent as moc sends it, with the places of its values."""
    one, heard = QTimer(), []
    one.objectNameChanged.connect(heard.append)
    meta = QMetaObject.staticMetaObject(QObject)
    number = meta.indexOfSignal('objectNameChanged(QString)')
    self.assertGreaterEqual(number, 0)
    word = QString('hay')
    values = (ctypes.c_void_p * 2)(None, word.uglySide.getAddress())
    place = ctypes.addressof(values)
    QMetaObject.activate(one, number, place)
    QMetaObject.activate(one, meta, number - meta.methodOffset(), place)
    QMetaObject.activate(
        one, meta.methodOffset(), number - meta.methodOffset(), place)
    self.assertEqual(heard, ['hay'] * 3)

  def test_called_from_inside(self) -> None:
    """A function of C that QtCore calls for its friends."""
    kind = ctypes.CFUNCTYPE(ctypes.c_bool, ctypes.POINTER(ctypes.c_void_p))
    seen = []

    def take(values: Any) -> bool:
      """Notes what stands at the first place."""
      seen.append(values[0])
      return True

    held = kind(take)
    place = ctypes.cast(held, ctypes.c_void_p).value
    what = QInternal.Callback.EventNotifyCallback
    self.assertTrue(QInternal.registerCallback(what, place))
    values = array('Q', [77])
    self.assertTrue(QInternal.activateCallbacks(what, values))
    self.assertIn(77, seen)
    self.assertTrue(QInternal.unregisterCallback(what, place))
    del seen[:]
    self.assertFalse(QInternal.activateCallbacks(what, values))
    self.assertEqual(seen, [])
