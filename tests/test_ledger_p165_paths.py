"""
TestLedgerP165Paths tests that a path of Python is taken where Qt takes a
'std::filesystem::path', and given where Qt gives one (the ledger's P165):
'QFile(Path("a"))' raised until 2026-12-17, and 'filesystemFilePath()' gave
a str. Every file is in a folder of the test's own.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import shutil
import tempfile
from pathlib import Path, PurePath, PureWindowsPath
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.QtCore import QDir, QFile, QFileDevice, QFileInfo
from cutienator.QtCore import QIODeviceBase, QObject, QSaveFile
from cutienator.QtCore import QTemporaryFile, QUrl

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

READ = QIODeviceBase.OpenModeFlag.ReadOnly
OWN = QFileDevice.Permission.ReadOwner | QFileDevice.Permission.WriteOwner


class Own:
  """A class of a program that stands for a path."""

  def __init__(self, path: Any) -> None:
    """Notes what it stands for."""
    self.path = path

  def __fspath__(self) -> Any:
    """What 'os.fspath' asks for."""
    return self.path


class TestLedgerP165Paths(BaseTest):
  """
  TestLedgerP165Paths tests the paths of Python in the classes of files.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETUP  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setUp(self) -> None:
    """A folder for the test, with one file in it."""
    self.home = Path(os.path.realpath(tempfile.mkdtemp(prefix='cute_')))
    self.addCleanup(shutil.rmtree, str(self.home), True)
    self.file = self.make('a')

  def make(self, name: str, text: str = 'one') -> Path:
    """A new file in the folder of the test."""
    path = self.home / name
    path.write_text(text)
    return path

  def names(self) -> List[str]:
    """What lies in the folder of the test."""
    return sorted(os.listdir(str(self.home)))

  def assertPath(self, text: str, path: Path) -> None:
    """The name Qt has is that of a path, which Qt writes with '/'."""
    self.assertEqual(Path(text), path)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TESTS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_file_is_made_of_a_path(self) -> None:
    """'QFile(path)', with a parent, by 'setFileName', and it opens."""
    file = QFile(self.file)
    self.assertPath(file.fileName(), self.file)
    self.assertTrue(file.open(READ))
    self.assertEqual(bytes(file.readAll()), b'one')
    file.close()
    parent = QObject()
    self.assertIs(QFile(self.file, parent).parent(), parent)
    self.assertIsNone(QFile(self.file, None).parent())
    file.setFileName(self.home / 'b')
    self.assertPath(file.fileName(), self.home / 'b')

  def test_a_text_is_taken_as_before(self) -> None:
    """A str, and bytes for it, mean what they meant."""
    for name in ('x/y', b'x/y'):
      with self.subTest(name=name):
        self.assertEqual(QFile(name).fileName(), 'x/y')

  def test_the_functions_of_the_class_take_paths(self) -> None:
    """'QFile.exists(path)' and its like, of the class and of an object."""
    self.assertTrue(QFile.exists(self.file))
    self.assertTrue(QFile().exists(self.file))
    self.assertFalse(QFile.exists(self.home / 'none'))
    self.assertTrue(QFile.setPermissions(self.file, OWN))
    self.assertIn(QFileDevice.Permission.ReadOwner,
                  QFile.permissions(self.file))
    self.assertFalse(QFile.moveToTrash(self.home / 'none'))
    self.assertFalse(QFile().moveToTrash(self.home / 'none', None))
    self.assertTrue(QFile.remove(self.file))
    self.assertEqual(self.names(), [])

  def test_two_paths_or_a_path_and_a_text(self) -> None:
    """'copy', 'rename' and 'link' take each of the two as either."""
    text = str(self.file)
    self.assertTrue(QFile.copy(self.file, self.home / 'b'))
    self.assertTrue(QFile.copy(text, self.home / 'c'))
    self.assertTrue(QFile.copy(self.file, str(self.home / 'd')))
    self.assertTrue(QFile.copy(self.file, self.home / 'e', OWN))
    self.assertTrue(QFile(self.file).copy(self.home / 'f'))
    self.assertTrue(QFile(self.file).copy(self.home / 'g', OWN))
    self.assertFalse(QFile.copy(self.file, self.home / 'b'))
    self.assertEqual(self.names(), [*'abcdefg'])
    self.assertTrue(QFile.rename(self.home / 'b', self.home / 'h'))
    self.assertTrue(QFile.rename(str(self.home / 'c'), self.home / 'i'))
    self.assertTrue(QFile(self.home / 'd').rename(self.home / 'j'))
    self.assertEqual(self.names(), [*'aefghij'])

  def test_a_link_and_where_it_leads(self) -> None:
    """'link' takes paths; the target of a link is a path, and None of what
    is no link."""
    link = self.home / 'link'
    try:
      os.symlink(str(self.file), str(link))
    except (OSError, NotImplementedError):
      raise SkipTest('no links on this system')
    for found in (
        QFile.filesystemSymLinkTarget(link),
        QFile.filesystemSymLinkTarget(str(link)),
        QFile().filesystemSymLinkTarget(link),
        QFile(link).filesystemSymLinkTarget(),
        QFileInfo(link).filesystemSymLinkTarget()):
      self.assertIsInstance(found, Path)
      self.assertEqual(found, self.file)
    self.assertIsNone(QFile.filesystemSymLinkTarget(self.file))
    self.assertIsNone(QFile(self.file).filesystemSymLinkTarget())
    self.assertIsNone(QFileInfo(self.file).filesystemReadSymLink())
    if os.name != 'nt':
      self.assertTrue(QFile.link(self.file, self.home / 'other'))
      self.assertTrue(QFile(self.file).link(self.home / 'third'))
      self.assertEqual(os.readlink(str(self.home / 'third')),
                       str(self.file))

  def test_what_is_known_of_a_file(self) -> None:
    """QFileInfo takes a path, alone and in a folder, and gives paths."""
    info = QFileInfo(self.file)
    self.assertTrue(info.exists())
    self.assertEqual(info.size(), 3)
    folder = QDir(self.home)
    self.assertEqual(
        QFileInfo(folder, Path('a')).filesystemFilePath(), self.file)
    info.setFile(folder, Path('b'))
    self.assertEqual(info.filesystemFilePath(), self.home / 'b')
    info.setFile(self.file)
    for name, want in (
        ('filesystemFilePath', self.file),
        ('filesystemAbsoluteFilePath', self.file),
        ('filesystemCanonicalFilePath', self.file),
        ('filesystemPath', self.home),
        ('filesystemAbsolutePath', self.home),
        ('filesystemCanonicalPath', self.home),
        ('filesystemJunctionTarget', None)):
      with self.subTest(name=name):
        self.assertEqual(getattr(info, name)(), want)
        self.assertIsNone(getattr(QFileInfo(), name)())
    with open(info.filesystemFilePath()) as file:
      self.assertEqual(file.read(), 'one')

  def test_a_folder(self) -> None:
    """QDir takes a path in each of its ways and gives paths."""
    self.make('b')
    folder = QDir(self.home)
    for name in ('filesystemPath', 'filesystemAbsolutePath',
                 'filesystemCanonicalPath'):
      with self.subTest(name=name):
        self.assertEqual(getattr(folder, name)(), self.home)
    self.assertEqual(QDir().filesystemPath(), Path('.'))
    self.assertIsNone(
        QDir(self.home / 'none').filesystemCanonicalPath())
    self.assertEqual([*QDir(self.home, 'b*').entryList()], ['b'])
    flags = QDir.SortFlag.Name | QDir.SortFlag.Reversed
    self.assertEqual(
        [*QDir(self.home, '*', flags).entryList(QDir.Filter.Files)],
        ['b', 'a'])
    other = QDir()
    other.setPath(self.home)
    self.assertEqual(other, folder)
    QDir.addSearchPath('cutePaths', self.home)
    self.addCleanup(QDir.setSearchPaths, 'cutePaths', [])
    self.assertTrue(QFile.exists('cutePaths:b'))

  def test_a_file_saved_whole(self) -> None:
    """QSaveFile is made of a path, and its name is one."""
    path = self.home / 'saved'
    for file in (QSaveFile(path), QSaveFile(path, None)):
      self.assertEqual(file.filesystemFileName(), path)
    file = QSaveFile()
    self.assertIsNone(file.filesystemFileName())
    file.setFileName(path)
    self.assertTrue(file.open(QIODeviceBase.OpenModeFlag.WriteOnly))
    file.write(b'two')
    self.assertTrue(file.commit())
    self.assertEqual(path.read_text(), 'two')

  def test_a_file_for_a_while(self) -> None:
    """QTemporaryFile: its template and its new name are paths."""
    template = self.home / 't_XXXXXX'
    for file in (QTemporaryFile(template), QTemporaryFile(template, None)):
      self.assertPath(file.fileTemplate(), template)
    file = QTemporaryFile()
    file.setFileTemplate(template)
    self.assertTrue(file.open())
    self.assertEqual(Path(file.fileName()).parent, self.home)
    self.assertTrue(file.rename(self.home / 'b'))
    self.assertEqual(file.filesystemFileName(), self.home / 'b')
    self.assertIn('b', self.names())
    other = QTemporaryFile(template)
    self.assertTrue(other.open())
    self.assertFalse(other.rename(self.file))
    other = QTemporaryFile(template)
    self.assertTrue(other.open())
    self.assertTrue(other.renameOverwrite(self.file))
    self.assertEqual(other.filesystemFileName(), self.file)
    self.assertIsNone(QTemporaryFile.createNativeFile(self.file))

  def test_an_empty_path_is_none(self) -> None:
    """A path of Python is never empty, so there is None for Qt's."""
    self.assertIsNone(QFile().filesystemFileName())
    self.assertEqual(QFile(Path('')).fileName(), '.')

  def test_whatever_stands_for_a_path(self) -> None:
    """A path of another system, an entry of 'os.scandir' and an object of a
    class with '__fspath__' are paths too."""
    self.assertEqual(QFile(PurePath('x')).fileName(), 'x')
    self.assertEqual(QFile(PureWindowsPath('x/y')).fileName(), 'x\\y')
    self.assertPath(QFile(Own(str(self.file))).fileName(), self.file)
    self.assertEqual(QFile(Own(b'x')).fileName(), 'x')
    for folder in (str(self.home), os.fsencode(str(self.home))):
      with os.scandir(folder) as entries:
        for entry in entries:
          self.assertPath(QFileInfo(entry).filePath(), self.file)

  def test_the_path_is_asked_for_at_once(self) -> None:
    """A QFileInfo makes its C++ object at the first use, and is of the path
    it was given all the same."""
    moving = Own('before')
    info = QFileInfo(moving)
    moving.path = 'after'
    self.assertEqual(info.filePath(), 'before')

  def test_what_is_no_path_is_refused(self) -> None:
    """As before, and a path is no text elsewhere, as in C++."""
    for call in (
        lambda: QFile.exists(None), lambda: QFile.exists(3),
        lambda: QFile.copy(self.file, None), lambda: QDir(self.home, 3),
        lambda: QFile.symLinkTarget(self.file),
        lambda: QObject().setObjectName(self.file)):
      with self.assertRaises(DispatchException):
        call()
    with self.assertRaises(TypeError):
      QFile(Own(3))

  def test_a_class_of_a_program(self) -> None:
    """A class built on QFile hands its path on."""

    class Log(QFile):
      """A file that knows its path."""

      def __init__(self, path: Path) -> None:
        """Hands the path on to QFile."""
        super().__init__(path)
        self.path = path

    log = Log(self.file)
    self.assertTrue(log.open(READ))
    self.assertEqual(log.filesystemFileName(), log.path)
    log.close()

  def test_where_qt_has_text_alone(self) -> None:
    """The address of a file, a picture and a file of QML are read of a path
    as well, where Qt has a form with text alone."""
    self.assertEqual(
        QUrl.fromLocalFile(self.file), QUrl.fromLocalFile(str(self.file)))
    from cutienator.QtGui import QGuiApplication, QImage, QPixmap
    from cutienator.QtQml import QQmlApplicationEngine
    app = QGuiApplication.instance() or QGuiApplication([])
    picture = self.home / 'picture.png'
    image = QImage(3, 2, QImage.Format.Format_RGB32)
    image.fill(0)
    self.assertTrue(image.save(str(picture)))
    for made in (QImage(picture), QImage(picture, 'PNG'),
                 QImage(picture, None), QPixmap(picture),
                 QPixmap(picture, 'PNG')):
      self.assertEqual((made.width(), made.height()), (3, 2))
    engine = QQmlApplicationEngine()
    engine.addImportPath(self.home)
    engine.addPluginPath(self.home)
    for held in (engine.importPathList(), engine.pluginPathList()):
      self.assertIn(self.home, [Path(each) for each in held])
    engine.load(self.make(
        'own.qml', 'import QtQml\nQtObject { objectName: "here" }'))
    self.assertEqual(
        [each.objectName() for each in engine.rootObjects()], ['here'])
    del engine, app
