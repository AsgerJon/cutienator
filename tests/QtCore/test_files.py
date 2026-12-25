"""
TestFiles writes, reads, copies and removes files by QFile and its like, and
holds what comes of it against what Python itself finds. By hand: Charon
leaves what works on files to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

from cutienator.QtCore import QByteArray, QDateTime, QFile, QFileDevice
from cutienator.QtCore import QIODevice, QLockFile, QObject, QSaveFile
from cutienator.QtCore import QString, QTemporaryDir, QTemporaryFile

from tests.in_folder import InFolder

ON_POSIX = os.name == 'posix'
FLAG = QIODevice.OpenModeFlag
SPEC = QFileDevice.Permissions
ERROR = QFileDevice.FileError


class TestFiles(InFolder):
  """QFile, QFileDevice, QSaveFile, QTemporaryFile, QTemporaryDir and
  QLockFile."""

  def test_written_and_read(self) -> None:
    """Bytes go there and come back, and the place moves along."""
    data = b'one\ntwo\n\x00\xff'
    file = QFile('a.txt')
    self.assertFalse(file.exists())
    self.assertFalse(file.isOpen())
    self.assertEqual(file.handle(), -1)
    self.assertTrue(file.open(FLAG.WriteOnly))
    self.assertGreater(file.handle(), 2)
    self.assertFalse(file.isSequential())
    self.assertEqual(file.write(data), len(data))
    self.assertEqual(file.pos(), len(data))
    self.assertTrue(file.flush())
    self.assertEqual(self.read('a.txt'), data)
    file.close()
    self.assertEqual(file.size(), len(data))
    self.assertTrue(file.exists())
    self.assertTrue(file.open(FLAG.ReadOnly))
    self.assertFalse(file.atEnd())
    self.assertEqual(bytes(file.readLine()), b'one\n')
    self.assertEqual(file.pos(), 4)
    self.assertEqual(bytes(file.read(3)), b'two')
    self.assertEqual(bytes(file.peek(2)), b'\n\x00')
    self.assertTrue(file.seek(1))
    self.assertEqual(bytes(file.readAll()), data[1:])
    self.assertTrue(file.atEnd())
    self.assertEqual(file.write(b'x'), -1)
    file.close()

  def test_modes(self) -> None:
    """What each way to open does with a file that is there."""
    for mode, wanted in (
        (FLAG.WriteOnly, b'xy'), (FLAG.ReadWrite, b'xyc'),
        (FLAG.Append, b'abcxy'), (FLAG.WriteOnly | FLAG.Truncate, b'xy'),
        (FLAG.WriteOnly | FLAG.Append, b'abcxy'),
        (FLAG.ExistingOnly | FLAG.ReadWrite, b'xyc')):
      with self.subTest(mode=str(mode)):
        self.write('a', b'abc')
        file = QFile('a')
        self.assertTrue(file.open(mode))
        self.assertEqual(file.write(b'xy'), 2)
        file.close()
        self.assertEqual(self.read('a'), wanted)
    self.assertFalse(QFile('a').open(FLAG.NewOnly))
    self.assertTrue(QFile('new').open(FLAG.NewOnly))
    self.assertFalse(QFile('none').open(FLAG.ReadOnly))
    self.assertFalse(QFile('no').open(FLAG.WriteOnly | FLAG.ExistingOnly))
    self.assertEqual(sorted(os.listdir()), ['a', 'new'])

  def test_errors(self) -> None:
    """What went wrong is kept until it is let go of."""
    file = QFile('none')
    self.assertEqual(file.error(), ERROR.NoError)
    self.assertFalse(file.open(FLAG.ReadOnly))
    self.assertEqual(file.error(), ERROR.OpenError)
    self.assertNotEqual(file.errorString(), '')
    file.unsetError()
    self.assertEqual(file.error(), ERROR.NoError)
    self.assertFalse(file.remove())
    self.assertEqual(file.error(), ERROR.RemoveError)
    self.assertFalse(file.rename('other'))
    self.assertEqual(file.error(), ERROR.RenameError)
    self.assertFalse(file.copy('other'))
    self.assertEqual(file.error(), ERROR.CopyError)
    self.assertFalse(file.resize(3))
    self.assertEqual(file.error(), ERROR.ResizeError)

  def test_names(self) -> None:
    """The name of the file, as text, as bytes and as a path of Python."""
    file = QFile()
    self.assertEqual(file.fileName(), '')
    for name in ('a b.txt', Path('sub') / 'c', 'h\u00e4.txt'):
      file.setFileName(name)
      self.assertEqual(file.fileName(), str(name).replace(os.sep, '/'))
      self.assertEqual(file.filesystemFileName(), Path(name))
    self.assertEqual(QFile('x', QObject()).fileName(), 'x')
    self.assertEqual(QFile(QObject()).fileName(), '')
    if ON_POSIX and sys.platform != 'darwin':
      name = 'h\u00e4.txt'
      self.assertEqual(bytes(QFile.encodeName(name)), os.fsencode(name))
      self.assertEqual(
          QFile.decodeName(QByteArray(os.fsencode(name))), name)
      self.assertEqual(QFile.decodeName('abc'), 'abc')

  def test_moved_and_copied(self) -> None:
    """By an object, and by the function of the class."""
    self.write('a', b'abc')
    self.assertTrue(QFile('a').copy('b'))
    self.assertTrue(QFile.copy('b', Path('c')))
    self.assertFalse(QFile.copy('b', 'c'))
    self.assertEqual(self.read('c'), b'abc')
    file = QFile('c')
    self.assertTrue(file.rename('d'))
    self.assertEqual(file.fileName(), 'd')
    self.assertTrue(QFile.rename('d', 'e'))
    self.assertFalse(QFile.rename('e', 'a'))
    self.assertEqual(sorted(os.listdir()), ['a', 'b', 'e'])
    self.assertTrue(QFile('a').remove())
    self.assertTrue(QFile.remove(Path('b')))
    self.assertFalse(QFile.remove('b'))
    self.assertTrue(QFile.exists('e'))
    self.assertFalse(QFile.exists(Path('b')))

  def test_resized(self) -> None:
    """Shorter, and longer with zeros."""
    self.write('a', b'abcdef')
    self.assertTrue(QFile.resize('a', 3))
    self.assertEqual(self.read('a'), b'abc')
    self.assertTrue(QFile('a').resize(5))
    self.assertEqual(self.read('a'), b'abc\0\0')
    file = QFile('a')
    self.assertTrue(file.open(FLAG.ReadWrite))
    self.assertTrue(file.resize(1))
    self.assertEqual(file.size(), 1)
    file.close()

  @unittest.skipUnless(ON_POSIX, 'links and rights as POSIX has them')
  def test_links_and_rights(self) -> None:
    """Where a link points, and who may do what."""
    self.write('a', b'abc')
    self.assertTrue(QFile('a').link('one'))
    self.assertTrue(QFile.link('a', Path('two')))
    self.assertTrue(os.path.islink('one'))
    wanted = '%s/a' % self.folder
    self.assertEqual(QFile.symLinkTarget('one'), wanted)
    self.assertEqual(QFile('two').symLinkTarget(), wanted)
    self.assertEqual(QFile('two').filesystemSymLinkTarget(), Path(wanted))
    self.assertEqual(QFile.filesystemSymLinkTarget('one'), Path(wanted))
    self.assertEqual(QFile('a').symLinkTarget(), '')
    for mode, wanted in (
        (0o600, SPEC.ReadOwner | SPEC.WriteOwner),
        (0o744, SPEC.ReadOwner | SPEC.WriteOwner | SPEC.ExeOwner
         | SPEC.ReadGroup | SPEC.ReadOther)):
      with self.subTest(mode=oct(mode)):
        os.chmod('a', mode)
        #  Beside the owner Qt says it of the one who asks, 'User'.
        both = QFile('a').permissions()
        self.assertEqual(both, QFile.permissions('a'))
        self.assertEqual(both & wanted, wanted)
        self.assertFalse(both & SPEC.WriteOther)
        os.chmod('a', 0o400)
        self.assertTrue(QFile('a').setPermissions(wanted))
        self.assertEqual(os.stat('a').st_mode & 0o777, mode)
        os.chmod('a', 0o400)
        self.assertTrue(QFile.setPermissions(Path('a'), wanted))
        self.assertEqual(os.stat('a').st_mode & 0o777, mode)
    self.assertTrue(QFile('a').copy('k', SPEC.ReadOwner))
    self.assertEqual(os.stat('k').st_mode & 0o777, 0o400)

  def test_times(self) -> None:
    """The time it was changed, read and set."""
    self.write('a', b'abc')
    os.utime('a', (1000000000, 1000000000))
    file = QFile('a')
    self.assertTrue(file.open(FLAG.ReadWrite))
    kind = QFileDevice.FileTime.FileModificationTime
    self.assertEqual(file.fileTime(kind).toSecsSinceEpoch(), 1000000000)
    self.assertTrue(file.setFileTime(
        QDateTime.fromSecsSinceEpoch(1100000000), kind))
    file.close()
    self.assertEqual(int(os.stat('a').st_mtime), 1100000000)
    self.assertEqual(
        datetime.fromtimestamp(1100000000, timezone.utc).year, 2004)

  def test_handle_of_python(self) -> None:
    """A file Python has opened is written on by its number."""
    with open('a', 'wb') as held:
      file = QFile()
      self.assertTrue(file.open(
          held.fileno(), FLAG.WriteOnly,
          QFileDevice.FileHandleFlag.DontCloseHandle))
      self.assertEqual(file.write(b'abc'), 3)
      file.close()
      held.write(b'def')
    self.assertEqual(self.read('a'), b'abcdef')

  def test_mapped(self) -> None:
    """The bytes of a file as memory of the program."""
    self.write('a', b'abcdef')
    file = QFile('a')
    self.assertTrue(file.open(FLAG.ReadWrite))
    memory = file.map(1, 3)
    self.assertEqual(bytes(memory), b'bcd')
    memory[0] = ord('X')
    self.assertTrue(file.unmap(memory))
    file.close()
    self.assertEqual(self.read('a'), b'aXcdef')

  def test_saved_whole_or_not(self) -> None:
    """A QSaveFile shows what was written once it is whole."""
    self.write('a', b'old')
    file = QSaveFile('a')
    self.assertEqual(file.fileName(), 'a')
    self.assertFalse(file.directWriteFallback())
    self.assertTrue(file.open(FLAG.WriteOnly))
    file.write(b'new')
    self.assertEqual(self.read('a'), b'old')
    self.assertTrue(file.commit())
    self.assertEqual(self.read('a'), b'new')
    self.assertTrue(file.open(FLAG.WriteOnly))
    file.write(b'other')
    file.cancelWriting()
    self.assertFalse(file.commit())
    self.assertEqual(self.read('a'), b'new')
    self.assertEqual(os.listdir(), ['a'])
    file.setFileName(Path('b'))
    self.assertEqual(file.filesystemFileName(), Path('b'))
    file.setDirectWriteFallback(True)
    self.assertTrue(file.directWriteFallback())

  def test_temporary_file(self) -> None:
    """It has a name of its own, and goes with its object."""
    file = QTemporaryFile('%s/x_XXXXXX.txt' % self.folder)
    self.assertEqual(file.fileTemplate(), '%s/x_XXXXXX.txt' % self.folder)
    self.assertTrue(file.autoRemove())
    self.assertEqual(file.fileName(), '')
    self.assertTrue(file.open())
    name = file.fileName()
    self.assertRegex(os.path.basename(name), r'^x_\w{6}\.txt$')
    file.write(b'abc')
    file.close()
    self.assertEqual(self.read(name), b'abc')
    self.assertTrue(file.remove())
    self.assertFalse(os.path.exists(name))
    kept = QTemporaryFile()
    kept.setFileTemplate('%s/y_XXXXXX' % self.folder)
    kept.setAutoRemove(False)
    self.assertFalse(kept.autoRemove())
    self.assertTrue(kept.open())
    self.write('there', b'')
    self.assertTrue(kept.renameOverwrite('there'))
    kept.close()
    self.assertEqual(os.listdir(), ['there'])
    self.assertTrue(kept.rename('here'))
    self.assertEqual(os.listdir(), ['here'])
    self.write('there', b'')
    self.assertFalse(kept.rename('there'))

  def test_temporary_folder(self) -> None:
    """It is empty, and goes with all that is in it."""
    made = QTemporaryDir('%s/d_XXXXXX' % self.folder)
    self.assertTrue(made.isValid())
    self.assertEqual(made.errorString(), '')
    self.assertTrue(made.autoRemove())
    path = made.path()
    self.assertRegex(path, r'/d_\w{6}$')
    self.assertEqual(os.listdir(path), [])
    self.assertEqual(made.filePath('a.txt'), '%s/a.txt' % path)
    self.write(made.filePath('sub/a.txt'), b'abc')
    self.assertTrue(made.remove())
    self.assertFalse(os.path.exists(path))
    other = QTemporaryDir('%s/no/such/d_XXXXXX' % self.folder)
    self.assertFalse(other.isValid())
    self.assertNotEqual(other.errorString(), '')
    other.setAutoRemove(False)
    self.assertFalse(other.autoRemove())

  def test_locked(self) -> None:
    """A second one waits, and learns who has it."""
    one, two = QLockFile('lock'), QLockFile('lock')
    self.assertEqual(one.fileName(), 'lock')
    self.assertFalse(one.isLocked())
    self.assertTrue(one.lock())
    self.assertTrue(one.isLocked())
    self.assertTrue(os.path.exists('lock'))
    self.assertFalse(two.tryLock(1))
    self.assertEqual(two.error(), QLockFile.LockError.LockFailedError)
    host, name = QString(), QString()
    found, process = two.getLockInfo(host, name)
    self.assertTrue(found)
    self.assertEqual(process, os.getpid())
    self.assertFalse(two.removeStaleLockFile())
    one.unlock()
    self.assertFalse(one.isLocked())
    self.assertTrue(two.tryLock(1))
    self.assertEqual(two.error(), QLockFile.LockError.NoError)
    two.unlock()
    self.assertEqual(two.staleLockTime(), 30000)
    two.setStaleLockTime(5)
    self.assertEqual(two.staleLockTime(), 5)
