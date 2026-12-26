"""
TestQFileSystemModel asks each function of QFileSystemModel what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDir, QObject, QStringList
from cutienator.QtGui import QFileSystemModel, QGuiApplication

from tests.charon_test import CharonTest


class TestQFileSystemModel(CharonTest):
  """The functions of QFileSystemModel."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFileSystemModel()
    self.other = QFileSystemModel()

  def test_root_path(self) -> None:
    """What 'rootPath' answers."""
    one, other = self.one, self.other
    #  QString QFileSystemModel::rootPath() const
    self.assertAnswer(one.rootPath(), '.')
    self.assertAnswer(other.rootPath(), '.')

  def test_icon_provider(self) -> None:
    """What 'iconProvider' answers."""
    one, other = self.one, self.other
    #  QAbstractFileIconProvider *QFileSystemModel::iconProvider() const
    self.assertIsNotNone(one.iconProvider())
    self.assertIsNotNone(other.iconProvider())

  def test_filter(self) -> None:
    """What 'filter' answers."""
    one, other = self.one, self.other
    #  QDir::Filters QFileSystemModel::filter() const
    self.assertAnswer(
        one.filter(),
        QDir.Filters.Dirs |
        QDir.Filters.Files |
        QDir.Filters.Drives |
        QDir.Filters.AllDirs |
        QDir.Filters.NoDot |
        QDir.Filters.NoDotDot)
    self.assertAnswer(
        other.filter(),
        QDir.Filters.Dirs |
        QDir.Filters.Files |
        QDir.Filters.Drives |
        QDir.Filters.AllDirs |
        QDir.Filters.NoDot |
        QDir.Filters.NoDotDot)

  def test_resolve_symlinks(self) -> None:
    """What 'resolveSymlinks' answers."""
    one, other = self.one, self.other
    #  bool QFileSystemModel::resolveSymlinks() const
    self.assertAnswer(one.resolveSymlinks(), False)
    self.assertAnswer(other.resolveSymlinks(), False)

  def test_is_read_only(self) -> None:
    """What 'isReadOnly' answers."""
    one, other = self.one, self.other
    #  bool QFileSystemModel::isReadOnly() const
    self.assertAnswer(one.isReadOnly(), True)
    self.assertAnswer(other.isReadOnly(), True)

  def test_name_filter_disables(self) -> None:
    """What 'nameFilterDisables' answers."""
    one, other = self.one, self.other
    #  bool QFileSystemModel::nameFilterDisables() const
    self.assertAnswer(one.nameFilterDisables(), True)
    self.assertAnswer(other.nameFilterDisables(), True)

  def test_name_filters(self) -> None:
    """What 'nameFilters' answers."""
    one, other = self.one, self.other
    #  QStringList QFileSystemModel::nameFilters() const
    self.assertAnswer(one.nameFilters(), QStringList([]))
    self.assertAnswer(other.nameFilters(), QStringList([]))

  def test_options(self) -> None:
    """What 'options' answers."""
    one, other = self.one, self.other
    #  Options QFileSystemModel::options() const
    self.assertAnswer(
        one.options(), QFileSystemModel.Options.DontResolveSymlinks)
    self.assertAnswer(
        other.options(), QFileSystemModel.Options.DontResolveSymlinks)

  def test_set_root_path(self) -> None:
    """What 'setRootPath' answers."""
    one, other = self.one, self.other
    #  QModelIndex QFileSystemModel::setRootPath(const QString &path)
    one.setRootPath('Hello World')
    other.setRootPath('abcdefgh')

  def test_set_filter(self) -> None:
    """What 'setFilter' answers."""
    one, other = self.one, self.other
    #  void QFileSystemModel::setFilter(QDir::Filters filters)
    one.setFilter(QDir.Filters.Dirs)
    self.assertAnswer(one.filter(), QDir.Filters.Dirs)
    other.setFilter(QDir.Filters.NoFilter)
    self.assertAnswer(other.filter(), QDir.Filters.NoFilter)

  def test_set_resolve_symlinks(self) -> None:
    """What 'setResolveSymlinks' answers."""
    one, other = self.one, self.other
    #  void QFileSystemModel::setResolveSymlinks(bool enable)
    one.setResolveSymlinks(True)
    other.setResolveSymlinks(False)

  def test_set_read_only(self) -> None:
    """What 'setReadOnly' answers."""
    one, other = self.one, self.other
    #  void QFileSystemModel::setReadOnly(bool enable)
    one.setReadOnly(True)
    other.setReadOnly(False)
    self.assertAnswer(other.isReadOnly(), False)

  def test_set_name_filter_disables(self) -> None:
    """What 'setNameFilterDisables' answers."""
    one, other = self.one, self.other
    #  void QFileSystemModel::setNameFilterDisables(bool enable)
    one.setNameFilterDisables(True)
    other.setNameFilterDisables(False)
    self.assertAnswer(other.nameFilterDisables(), False)

  def test_set_name_filters(self) -> None:
    """What 'setNameFilters' answers."""
    one, other = self.one, self.other
    #  void QFileSystemModel::setNameFilters(const QStringList &filters)
    one.setNameFilters(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.nameFilters(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setNameFilters(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.nameFilters(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_options(self) -> None:
    """What 'setOptions' answers."""
    one, other = self.one, self.other
    #  void QFileSystemModel::setOptions(Options options)
    one.setOptions(QFileSystemModel.Options.DontWatchForChanges)
    self.assertAnswer(
        one.options(),
        QFileSystemModel.Options.DontWatchForChanges |
        QFileSystemModel.Options.DontResolveSymlinks)
    other.setOptions(QFileSystemModel.Options.DontUseCustomDirectoryIcons)
    self.assertAnswer(
        other.options(),
        QFileSystemModel.Options.DontResolveSymlinks |
        QFileSystemModel.Options.DontUseCustomDirectoryIcons)

  def test_made(self) -> None:
    """What a new QFileSystemModel answers."""
    #  QFileSystemModel::QFileSystemModel(QObject *parent)
    parent = QObject()
    made = QFileSystemModel(parent)
    parent2 = QObject()
    made = QFileSystemModel(parent2)
    made = QFileSystemModel()

  def test_root_path_changed(self) -> None:
    """What 'rootPathChanged' answers."""
    one, other = self.one, self.other
    #  void QFileSystemModel::rootPathChanged(const QString &newPath)
    self.assertEmits(one.rootPathChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.rootPathChanged, ('abcdefgh',), ('abcdefgh',))

  def test_file_renamed(self) -> None:
    """What 'fileRenamed' answers."""
    one, other = self.one, self.other
    #  void QFileSystemModel::fileRenamed(const QString &path, const QString
    #      &oldName, const QString &newName)
    self.assertEmits(
        one.fileRenamed,
        ('Hello World', 'abcdefgh', 'x=1; y=2'),
        ('Hello World', 'abcdefgh', 'x=1; y=2'))
    self.assertEmits(
        other.fileRenamed,
        ('abcdefgh', 'x=1; y=2', 'Hello World'),
        ('abcdefgh', 'x=1; y=2', 'Hello World'))

  def test_directory_loaded(self) -> None:
    """What 'directoryLoaded' answers."""
    one, other = self.one, self.other
    #  void QFileSystemModel::directoryLoaded(const QString &path)
    self.assertEmits(one.directoryLoaded, ('Hello World',), ('Hello World',))
    self.assertEmits(other.directoryLoaded, ('abcdefgh',), ('abcdefgh',))

class TestQFileSystemModelOfQt(TestQFileSystemModel):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
