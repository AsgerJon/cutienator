"""
TestFolders walks, makes and removes folders by QDir and its like, and holds
what comes of it against what Python itself finds. By hand: Charon leaves
what works on files to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import shutil
import tempfile
from pathlib import Path

from cutienator.QtCore import QChar, QCoreApplication, QDir, QDirIterator
from cutienator.QtCore import QDirListing, QEventLoop, QFileInfo
from cutienator.QtCore import QFileSystemWatcher, QStorageInfo, QStringList
from cutienator.QtCore import QTimer

from tests.in_folder import InFolder

FILTER = QDir.Filter
SORT = QDir.SortFlag


class TestFolders(InFolder):
  """QDir, QDirIterator, QDirListing, QStorageInfo and
  QFileSystemWatcher."""

  def fill(self) -> None:
    """Makes three files of other sizes and names, and a folder in a
    folder."""
    self.write('b.txt', b'1')
    self.write('a.md', b'333')
    self.write('C.txt', b'22')
    self.write('sub/deep/d.txt', b'')

  def test_words_about_paths(self) -> None:
    """They need no folder."""
    for path, wanted in (
        ('a//b/../c/.', 'a/c'), ('./x', 'x'), ('/a/../b', '/b'),
        ('../a', '../a'), ('', '')):
      self.assertEqual(QDir.cleanPath(path), wanted)
    self.assertTrue(QDir.isRelativePath('a/b'))
    self.assertFalse(QDir.isRelativePath(self.folder))
    self.assertTrue(QDir.isAbsolutePath(self.folder))
    self.assertEqual(QDir.separator(), QChar(os.sep))
    self.assertEqual(QDir.listSeparator(), QChar(os.pathsep))
    self.assertEqual(QDir.toNativeSeparators('a/b'), os.path.join('a', 'b'))
    self.assertEqual(QDir.fromNativeSeparators(os.path.join('a', 'b')),
                     'a/b')
    self.assertEqual(
        [*QDir.nameFiltersFromString('*.a;*.b')], ['*.a', '*.b'])
    self.assertTrue(QDir.match('*.txt', 'a.txt'))
    self.assertFalse(QDir.match('*.txt', 'a.md'))
    self.assertTrue(QDir.match(QStringList(['*.md', '*.txt']), 'a.md'))

  def test_folders_of_the_machine(self) -> None:
    """The current one, that of the user, the root, and the one for a
    while."""
    self.assertEqual(QDir.currentPath(), self.folder)
    self.assertEqual(QDir.current().absolutePath(), self.folder)
    os.mkdir('sub')
    self.assertTrue(QDir.setCurrent('sub'))
    self.assertEqual(os.path.basename(os.getcwd()), 'sub')
    self.assertFalse(QDir.setCurrent('none'))
    os.chdir(self.folder)
    self.assertEqual(Path(QDir.homePath()), Path.home())
    self.assertEqual(QDir.home().absolutePath(), QDir.homePath())
    self.assertTrue(QDir.root().isRoot())
    self.assertTrue(QDir(QDir.rootPath()).exists())
    self.assertEqual(QDir.temp().absolutePath(), QDir.tempPath())
    self.assertTrue(os.path.samefile(QDir.tempPath(), tempfile.gettempdir()))
    self.assertTrue(all(each.isDir() for each in QDir.drives()))

  def test_listed(self) -> None:
    """Filtered and sorted."""
    self.fill()
    one = QDir('.', '*.txt', SORT.Size | SORT.Reversed, FILTER.Files)
    self.assertEqual([*one.entryList()], ['b.txt', 'C.txt'])
    self.assertEqual([*one.nameFilters()], ['*.txt'])
    self.assertEqual(one.filter(), FILTER.Files)
    self.assertEqual(one.sorting(), SORT.Size | SORT.Reversed)
    self.assertEqual(one.count(), 2)
    self.assertEqual([one[0], one[1]], ['b.txt', 'C.txt'])
    with self.assertRaises(IndexError):
      _ = one[2]
    one.setNameFilters(QStringList(['*']))
    one.setFilter(FILTER.AllEntries | FILTER.NoDotAndDotDot)
    one.setSorting(SORT.Name | SORT.IgnoreCase | SORT.DirsFirst)
    self.assertEqual([*one.entryList()], ['sub', 'a.md', 'b.txt', 'C.txt'])
    self.assertEqual(
        [*one.entryList(FILTER.Dirs | FILTER.NoDotAndDotDot)], ['sub'])
    self.assertEqual(
        [*one.entryList(QStringList(['*.md']), FILTER.Files)], ['a.md'])
    self.assertEqual(
        [each.size() for each in one.entryInfoList(
            QStringList(['*.txt']), FILTER.Files, SORT.Size)], [2, 1])
    self.assertEqual(
        [each.fileName() for each in one.entryInfoList(
            FILTER.Files, SORT.Name)], sorted(['b.txt', 'a.md', 'C.txt']))
    self.assertFalse(one.isEmpty())
    self.assertTrue(QDir('sub').isEmpty(FILTER.Files))
    self.write('e.txt')
    self.assertNotIn('e.txt', [*one])
    one.refresh()
    self.assertIn('e.txt', [*one])

  def test_made_and_removed(self) -> None:
    """One, several in one another, and all at once."""
    here = QDir()
    self.assertTrue(here.mkdir('a'))
    self.assertFalse(here.mkdir('a'))
    self.assertFalse(here.mkdir('x/y'))
    self.assertTrue(here.mkpath('x/y/z'))
    self.assertTrue(os.path.isdir('x/y/z'))
    self.assertTrue(here.rmdir('a'))
    self.assertFalse(here.rmdir('a'))
    self.assertFalse(here.rmdir('x'))
    self.assertTrue(here.rmpath('x/y/z'))
    self.assertEqual(os.listdir(), [])
    self.fill()
    self.assertTrue(here.rename('b.txt', 'z.txt'))
    self.assertFalse(here.rename('b.txt', 'y.txt'))
    self.assertTrue(here.remove('z.txt'))
    self.assertFalse(here.remove('z.txt'))
    self.assertTrue(QDir('sub').removeRecursively())
    self.assertEqual(sorted(os.listdir()), ['C.txt', 'a.md'])

  def test_paths(self) -> None:
    """Of the folder, and of what is in it."""
    self.fill()
    one = QDir('sub/../sub')
    self.assertEqual(one.path(), 'sub/../sub')
    self.assertEqual(one.dirName(), 'sub')
    self.assertEqual(one.canonicalPath(), '%s/sub' % self.folder)
    self.assertEqual(one.filesystemCanonicalPath(), Path(self.folder, 'sub'))
    self.assertEqual(one.filesystemPath(), Path(one.path()))
    self.assertEqual(
        one.filesystemAbsolutePath(), Path(one.absolutePath()))
    self.assertTrue(one.exists())
    self.assertTrue(one.exists('deep'))
    self.assertTrue(one.isReadable())
    self.assertFalse(one.isRoot())
    self.assertTrue(one.isRelative())
    self.assertFalse(one.isAbsolute())
    self.assertTrue(one.makeAbsolute())
    self.assertTrue(one.isAbsolute())
    one.setPath(Path(self.folder))
    self.assertEqual(one.filePath('a'), '%s/a' % self.folder)
    self.assertEqual(one.absoluteFilePath('a'), '%s/a' % self.folder)
    self.assertEqual(
        one.relativeFilePath('%s/x/y' % self.folder), 'x/y')
    self.assertTrue(one.cd('sub/deep'))
    self.assertFalse(one.cd('none'))
    self.assertTrue(one.cdUp())
    self.assertEqual(one.absolutePath(), '%s/sub' % self.folder)
    other = QDir('none')
    self.assertFalse(other.exists())
    self.assertNotEqual(one, other)
    self.assertEqual(QDir(one), one)
    one.swap(other)
    self.assertEqual(one.path(), 'none')

  def test_search_paths(self) -> None:
    """A word before a colon stands for folders."""
    self.fill()
    QDir.setSearchPaths('charon', QStringList(['%s/sub' % self.folder]))
    self.addCleanup(QDir.setSearchPaths, 'charon', QStringList())
    QDir.addSearchPath('charon', Path(self.folder))
    self.assertEqual([*QDir.searchPaths('charon')],
                     ['%s/sub' % self.folder, self.folder])
    self.assertTrue(QFileInfo.exists('charon:a.md'))
    self.assertTrue(QFileInfo.exists('charon:deep/d.txt'))
    self.assertFalse(QFileInfo.exists('charon:none'))

  def test_walked(self) -> None:
    """Through all that lies below, as 'os.walk' finds it."""
    self.fill()
    wanted = sorted(os.path.join(at, name).replace(os.sep, '/')
                    for at, _, names in os.walk('.') for name in names)
    flags = QDirIterator.IteratorFlag.Subdirectories
    walk, found = QDirIterator('.', FILTER.Files, flags), []
    self.assertEqual(walk.path(), '.')
    while walk.hasNext():
      name = walk.next()
      self.assertEqual(walk.filePath(), name)
      self.assertEqual(walk.fileName(), name.rpartition('/')[2])
      self.assertEqual(walk.fileInfo().size(), os.path.getsize(name))
      found.append(name)
    self.assertEqual(sorted(found), wanted)
    walk = QDirIterator('.', QStringList(['d*']), FILTER.Files, flags)
    self.assertEqual(walk.nextFileInfo().filePath(), './sub/deep/d.txt')
    self.assertFalse(walk.hasNext())
    kind = QDirListing.IteratorFlag
    for listing, names in (
        (QDirListing('.', kind.FilesOnly | kind.Recursive), wanted),
        (QDirListing('.', QStringList(['*.md']), kind.FilesOnly),
         ['./a.md']),
        (QDirListing('none', kind.FilesOnly), [])):
      self.assertEqual(sorted(each.filePath() for each in listing), names)
    listing = QDirListing('.', QStringList(['*.md']), kind.FilesOnly)
    self.assertEqual(listing.iteratorPath(), '.')
    self.assertEqual([*listing.nameFilters()], ['*.md'])
    self.assertEqual(listing.iteratorFlags(), kind.FilesOnly)

  def test_storage(self) -> None:
    """How large the disk is, as 'shutil' has it."""
    one = QStorageInfo(self.folder)
    self.assertTrue(one.isValid())
    self.assertTrue(one.isReady())
    self.assertFalse(one.isReadOnly())
    self.assertEqual(one.bytesTotal(), shutil.disk_usage('.').total)
    self.assertGreaterEqual(one.bytesTotal(), one.bytesFree())
    self.assertGreaterEqual(one.bytesFree(), one.bytesAvailable())
    self.assertGreater(one.blockSize(), 0)
    self.assertTrue(self.folder.startswith(one.rootPath()))
    self.assertNotEqual(one.displayName(), '')
    self.assertNotEqual(bytes(one.fileSystemType()), b'')
    self.assertNotEqual(bytes(one.device()), b'')
    self.assertIsInstance(one.name(), str)
    self.assertIsInstance(bytes(one.subvolume()), bytes)
    self.assertEqual(one, QStorageInfo(QDir(self.folder)))
    self.assertEqual(one, QStorageInfo(one))
    root = QStorageInfo.root()
    self.assertTrue(root.isRoot())
    self.assertIn(root, [*QStorageInfo.mountedVolumes()])
    empty = QStorageInfo()
    self.assertFalse(empty.isValid())
    self.assertNotEqual(empty, one)
    empty.setPath(self.folder)
    empty.refresh()
    self.assertEqual(empty, one)
    other = QStorageInfo()
    other.swap(empty)
    self.assertFalse(empty.isValid())
    self.assertTrue(other.isValid())

  def test_watched(self) -> None:
    """Both signals say which path it was."""
    self.write('a', b'abc')
    os.mkdir('sub')
    app = QCoreApplication.instance() or QCoreApplication([])
    self.assertIsNotNone(app)
    watcher = QFileSystemWatcher(QStringList(['a']))
    self.assertTrue(watcher.addPath('sub'))
    self.assertEqual([*watcher.addPaths(QStringList(['none']))], ['none'])
    self.assertEqual([*watcher.files()], ['a'])
    self.assertEqual([*watcher.directories()], ['sub'])
    files, folders, loop = [], [], QEventLoop()
    watcher.fileChanged.connect(files.append)
    watcher.directoryChanged.connect(folders.append)
    for signal in (watcher.fileChanged, watcher.directoryChanged):
      signal.connect(loop.quit)
    QTimer.singleShot(20000, loop.quit)
    self.write('a', b'abcdef')
    loop.exec()
    self.assertEqual({*files}, {'a'})
    self.write('sub/b', b'')
    while not folders:
      loop.exec()
    self.assertEqual({*folders}, {'sub'})
    self.assertTrue(watcher.removePath('sub'))
    self.assertEqual(
        [*watcher.removePaths(QStringList(['a', 'none']))], ['none'])
    self.assertEqual([*watcher.files()], [])
