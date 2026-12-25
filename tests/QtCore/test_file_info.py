"""
TestFileInfo asks QFileInfo for what 'os' and 'pathlib' of Python tell of the
same files. By hand: Charon leaves what works on files to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import unittest
from pathlib import Path

from cutienator.QtCore import QDir, QFile, QFileDevice, QFileInfo
from cutienator.QtCore import QTimeZone

from tests.in_folder import InFolder

ON_POSIX = os.name == 'posix'
SPEC = QFileDevice.Permissions


class TestFileInfo(InFolder):
  """Each function of QFileInfo."""

  def test_parts_of_a_name(self) -> None:
    """They need no file."""
    for name, base, whole, suffix, last in (
        ('/x/a.tar.gz', 'a', 'a.tar', 'tar.gz', 'gz'),
        ('sub/.hidden', '', '', 'hidden', 'hidden'),
        ('plain', 'plain', 'plain', '', ''), ('a.', 'a', 'a', '', '')):
      with self.subTest(name=name):
        info = QFileInfo(name)
        self.assertEqual(info.filePath(), name)
        self.assertEqual(info.fileName(), name.rpartition('/')[2])
        self.assertEqual(info.baseName(), base)
        self.assertEqual(info.completeBaseName(), whole)
        self.assertEqual(info.completeSuffix(), suffix)
        self.assertEqual(info.suffix(), last)
        self.assertEqual(info.path(), os.path.dirname(name) or '.')
        self.assertEqual(info.filesystemFilePath(), Path(name))
        self.assertEqual(info.isRelative(), not info.isAbsolute())
        self.assertFalse(info.exists())
        self.assertEqual(info.size(), 0)

  def test_paths(self) -> None:
    """Relative to the folder one is in, and through '..'."""
    self.write('sub/a.txt', b'abc')
    info = QFileInfo('sub/../sub/a.txt')
    self.assertEqual(
        info.absoluteFilePath(), '%s/sub/a.txt' % self.folder)
    self.assertEqual(
        info.canonicalFilePath(), '%s/sub/a.txt' % self.folder)
    self.assertEqual(info.canonicalPath(), '%s/sub' % self.folder)
    self.assertEqual(
        info.filesystemCanonicalFilePath(), Path(self.folder, 'sub/a.txt'))
    self.assertEqual(
        info.filesystemCanonicalPath(), Path(self.folder, 'sub'))
    self.assertEqual(info.filesystemPath(), Path('sub/../sub'))
    self.assertEqual(info.dir().path(), 'sub/../sub')
    self.assertEqual(info.absoluteDir().canonicalPath(),
                     '%s/sub' % self.folder)
    self.assertEqual(QFileInfo('none').canonicalFilePath(), '')
    self.assertTrue(info.isRelative())
    self.assertTrue(info.makeAbsolute())
    self.assertFalse(info.isRelative())
    self.assertFalse(info.makeAbsolute())
    self.assertEqual(info.filesystemAbsolutePath(),
                     Path(info.absolutePath()))
    self.assertEqual(info.filesystemAbsoluteFilePath(),
                     Path(info.absoluteFilePath()))

  def test_what_it_is(self) -> None:
    """A file, a folder, and the root."""
    self.write('a.txt', b'abc')
    os.mkdir('sub')
    for name in ('a.txt', 'sub', 'none'):
      with self.subTest(name=name):
        info = QFileInfo(name)
        self.assertEqual(info.exists(), os.path.exists(name))
        self.assertEqual(QFileInfo.exists(name), os.path.exists(name))
        self.assertEqual(info.isFile(), os.path.isfile(name))
        self.assertEqual(info.isDir(), os.path.isdir(name))
        self.assertFalse(info.isRoot())
        self.assertFalse(info.isSymLink())
        self.assertFalse(info.isSymbolicLink())
        self.assertFalse(info.isShortcut())
        self.assertFalse(info.isAlias())
        self.assertFalse(info.isJunction())
        self.assertFalse(info.isBundle())
        self.assertFalse(info.isOther())
        self.assertEqual(info.bundleName(), '')
        self.assertEqual(info.symLinkTarget(), '')
        self.assertEqual(info.readSymLink(), '')
        self.assertEqual(info.junctionTarget(), '')
    self.assertEqual(QFileInfo('a.txt').size(), 3)
    self.assertTrue(QFileInfo(QDir.rootPath()).isRoot())
    self.assertTrue(QFileInfo('a.txt').isNativePath())
    self.assertFalse(QFileInfo(':/a.txt').isNativePath())

  @unittest.skipUnless(ON_POSIX, 'links and owners as POSIX has them')
  def test_as_posix_has_it(self) -> None:
    """Links, owners and rights."""
    self.write('.a', b'abc')
    os.symlink('.a', 'link')
    info, link = QFileInfo('.a'), QFileInfo('link')
    self.assertTrue(info.isHidden())
    self.assertFalse(link.isHidden())
    self.assertTrue(link.isSymLink())
    self.assertTrue(link.isSymbolicLink())
    self.assertTrue(link.isFile())
    self.assertEqual(link.readSymLink(), '.a')
    self.assertEqual(link.symLinkTarget(), '%s/.a' % self.folder)
    self.assertEqual(link.filesystemReadSymLink(), Path('.a'))
    self.assertEqual(
        link.filesystemSymLinkTarget(), Path(self.folder, '.a'))
    self.assertEqual(info.ownerId(), os.stat('.a').st_uid)
    self.assertEqual(info.groupId(), os.stat('.a').st_gid)
    path = Path('.a')
    for asked, wanted in ((info.owner, path.owner),
                          (info.group, path.group)):
      try:
        name = wanted()
      except KeyError:
        #  A number the machine has no name for.
        name = ''
      self.assertEqual(asked(), name)
    os.chmod('.a', 0o640)
    info.refresh()
    self.assertTrue(info.permission(SPEC.ReadOwner | SPEC.WriteOwner))
    self.assertTrue(info.permission(SPEC.ReadGroup))
    self.assertFalse(info.permission(SPEC.ReadOther))
    self.assertFalse(info.permission(SPEC.ReadOwner | SPEC.ReadOther))
    self.assertEqual(info.permissions(), QFile.permissions('.a'))
    self.assertTrue(info.isReadable())
    self.assertTrue(info.isWritable())
    self.assertFalse(info.isExecutable())
    os.chmod('.a', 0o740)
    info.refresh()
    self.assertTrue(info.isExecutable())

  def test_times(self) -> None:
    """In the time of the machine, and in another one."""
    self.write('a', b'abc')
    os.utime('a', (1000000000, 1100000000))
    info = QFileInfo('a')
    kind = QFileDevice.FileTime
    self.assertEqual(info.lastModified().toSecsSinceEpoch(), 1100000000)
    self.assertEqual(info.lastRead().toSecsSinceEpoch(), 1000000000)
    self.assertEqual(
        info.fileTime(kind.FileModificationTime), info.lastModified())
    self.assertEqual(info.fileTime(kind.FileAccessTime), info.lastRead())
    changed = os.stat('a').st_ctime
    if ON_POSIX:
      self.assertEqual(
          info.metadataChangeTime().toSecsSinceEpoch(), int(changed))
    zone = QTimeZone(3600)
    for ask in (info.lastModified, info.lastRead, info.metadataChangeTime,
                info.birthTime):
      with self.subTest(ask=ask.__name__):
        here, there = ask(), ask(zone)
        self.assertEqual(here.isValid(), there.isValid())
        if here.isValid():
          self.assertEqual(here, there)
          self.assertEqual(there.offsetFromUtc(), 3600)
    there = info.fileTime(kind.FileModificationTime, zone)
    self.assertEqual(there.time().hour(), 12)

  def test_kept_and_read_anew(self) -> None:
    """What it knows is kept until it is told to look again."""
    self.write('a', b'abc')
    info = QFileInfo('a')
    self.assertTrue(info.caching())
    self.assertEqual(info.size(), 3)
    self.write('a', b'abcdef')
    self.assertEqual(info.size(), 3)
    info.refresh()
    self.assertEqual(info.size(), 6)
    info.setCaching(False)
    self.assertFalse(info.caching())
    self.write('a', b'a')
    self.assertEqual(info.size(), 1)
    info.setCaching(True)
    info.stat()
    os.remove('a')
    self.assertTrue(info.exists())
    info.refresh()
    self.assertFalse(info.exists())

  def test_made_and_compared(self) -> None:
    """Of a name, a path, a file and a folder."""
    self.write('sub/a', b'abc')
    wanted = QFileInfo('sub/a')
    for one in (QFileInfo(Path('sub/a')), QFileInfo(QFile('sub/a')),
                QFileInfo(QDir('sub'), 'a'), QFileInfo(wanted)):
      self.assertEqual(one, wanted)
      self.assertEqual(one.size(), 3)
    other = QFileInfo()
    self.assertNotEqual(other, wanted)
    self.assertEqual(other.filePath(), '')
    for args in (('sub/a',), (QFile('sub/a'),), (QDir('sub'), Path('a'))):
      other.setFile(*args)
      self.assertEqual(other, wanted)
    empty = QFileInfo()
    other.swap(empty)
    self.assertEqual(empty, wanted)
    self.assertEqual(other.filePath(), '')
