"""
TestQFileDialog asks each function of QFileDialog what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDir, QIdentityProxyModel, QList, QStringList
from cutienator.QtCore import QUrl, Qt
from cutienator.QtWidgets import QApplication, QFileDialog
from cutienator.QtWidgets import QStyledItemDelegate, QWidget

from tests.charon_test import CharonTest


class TestQFileDialog(CharonTest):
  """The functions of QFileDialog."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFileDialog()
    self.other = QFileDialog()

  def test_directory(self) -> None:
    """What 'directory' answers."""
    one, other = self.one, self.other
    #  QDir QFileDialog::directory() const
    given = one.directory()
    self.assertIs(type(given), QDir)
    self.assertAnswer(given.isRelative(), False)
    self.assertAnswer(given.isAbsolute(), True)
    given = other.directory()
    self.assertIs(type(given), QDir)
    self.assertAnswer(given.isRelative(), False)
    self.assertAnswer(given.isAbsolute(), True)

  def test_name_filters(self) -> None:
    """What 'nameFilters' answers."""
    one, other = self.one, self.other
    #  QStringList QFileDialog::nameFilters() const
    self.assertAnswer(one.nameFilters(), QStringList(['All Files (*)']))
    self.assertAnswer(other.nameFilters(), QStringList(['All Files (*)']))

  def test_mime_type_filters(self) -> None:
    """What 'mimeTypeFilters' answers."""
    one, other = self.one, self.other
    #  QStringList QFileDialog::mimeTypeFilters() const
    self.assertAnswer(one.mimeTypeFilters(), QStringList([]))
    self.assertAnswer(other.mimeTypeFilters(), QStringList([]))

  def test_filter(self) -> None:
    """What 'filter' answers."""
    one, other = self.one, self.other
    #  QDir::Filters QFileDialog::filter() const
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

  def test_file_mode(self) -> None:
    """What 'fileMode' answers."""
    one, other = self.one, self.other
    #  FileMode QFileDialog::fileMode() const
    self.assertAnswer(one.fileMode(), QFileDialog.FileMode.AnyFile)
    self.assertAnswer(other.fileMode(), QFileDialog.FileMode.AnyFile)

  def test_accept_mode(self) -> None:
    """What 'acceptMode' answers."""
    one, other = self.one, self.other
    #  AcceptMode QFileDialog::acceptMode() const
    self.assertAnswer(one.acceptMode(), QFileDialog.AcceptMode.AcceptOpen)
    self.assertAnswer(other.acceptMode(), QFileDialog.AcceptMode.AcceptOpen)

  def test_default_suffix(self) -> None:
    """What 'defaultSuffix' answers."""
    one, other = self.one, self.other
    #  QString QFileDialog::defaultSuffix() const
    self.assertAnswer(one.defaultSuffix(), '')
    self.assertAnswer(other.defaultSuffix(), '')

  def test_item_delegate(self) -> None:
    """What 'itemDelegate' answers."""
    one, other = self.one, self.other
    #  QAbstractItemDelegate *QFileDialog::itemDelegate() const
    self.assertIs(type(one.itemDelegate()), QStyledItemDelegate)
    self.assertIs(type(other.itemDelegate()), QStyledItemDelegate)

  def test_icon_provider(self) -> None:
    """What 'iconProvider' answers."""
    one, other = self.one, self.other
    #  QAbstractFileIconProvider *QFileDialog::iconProvider() const
    self.assertIsNotNone(one.iconProvider())
    self.assertIsNotNone(other.iconProvider())

  def test_supported_schemes(self) -> None:
    """What 'supportedSchemes' answers."""
    one, other = self.one, self.other
    #  QStringList QFileDialog::supportedSchemes() const
    self.assertAnswer(one.supportedSchemes(), QStringList([]))
    self.assertAnswer(other.supportedSchemes(), QStringList([]))

  def test_proxy_model(self) -> None:
    """What 'proxyModel' answers."""
    one, other = self.one, self.other
    #  QAbstractProxyModel *QFileDialog::proxyModel() const
    self.assertIsNone(one.proxyModel())
    self.assertIsNone(other.proxyModel())

  def test_options(self) -> None:
    """What 'options' answers."""
    one, other = self.one, self.other
    #  Options QFileDialog::options() const
    self.assertAnswer(one.options(), QFileDialog.Options(0))
    self.assertAnswer(other.options(), QFileDialog.Options(0))

  def test_set_directory(self) -> None:
    """What 'setDirectory' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setDirectory(const QString &directory)
    one.setDirectory('Hello World')
    other.setDirectory('abcdefgh')
    #  void QFileDialog::setDirectory(const QDir &directory)
    one.setDirectory(QDir('a/b'))
    other.setDirectory(QDir('c'))

  def test_set_directory_url(self) -> None:
    """What 'setDirectoryUrl' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setDirectoryUrl(const QUrl &directory)
    one.setDirectoryUrl(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setDirectoryUrl(QUrl('file:///home/me/notes.txt'))

  def test_set_name_filters(self) -> None:
    """What 'setNameFilters' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setNameFilters(const QStringList &filters)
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

  def test_set_mime_type_filters(self) -> None:
    """What 'setMimeTypeFilters' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setMimeTypeFilters(const QStringList &filters)
    one.setMimeTypeFilters(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(one.nameFilters(), QStringList([]))
    self.assertAnswer(
        one.mimeTypeFilters(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setMimeTypeFilters(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(other.nameFilters(), QStringList([]))
    self.assertAnswer(
        other.mimeTypeFilters(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_filter(self) -> None:
    """What 'setFilter' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setFilter(QDir::Filters filters)
    one.setFilter(QDir.Filters.Dirs)
    self.assertAnswer(one.filter(), QDir.Filters.Dirs)
    other.setFilter(QDir.Filters.NoFilter)
    self.assertAnswer(other.filter(), QDir.Filters.NoFilter)

  def test_set_view_mode(self) -> None:
    """What 'setViewMode' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setViewMode(ViewMode mode)
    one.setViewMode(QFileDialog.ViewMode.List)
    other.setViewMode(QFileDialog.ViewMode.List)

  def test_set_file_mode(self) -> None:
    """What 'setFileMode' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setFileMode(FileMode mode)
    one.setFileMode(QFileDialog.FileMode.ExistingFile)
    self.assertAnswer(one.fileMode(), QFileDialog.FileMode.ExistingFile)
    other.setFileMode(QFileDialog.FileMode.ExistingFiles)
    self.assertAnswer(other.fileMode(), QFileDialog.FileMode.ExistingFiles)

  def test_set_accept_mode(self) -> None:
    """What 'setAcceptMode' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setAcceptMode(AcceptMode mode)
    one.setAcceptMode(QFileDialog.AcceptMode.AcceptSave)
    self.assertAnswer(one.acceptMode(), QFileDialog.AcceptMode.AcceptSave)
    other.setAcceptMode(QFileDialog.AcceptMode.AcceptSave)
    self.assertAnswer(other.acceptMode(), QFileDialog.AcceptMode.AcceptSave)

  def test_set_sidebar_urls(self) -> None:
    """What 'setSidebarUrls' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setSidebarUrls(const QList<QUrl> &urls)
    one.setSidebarUrls(
        QList[QUrl](
            [
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
                QUrl('file:///home/me/notes.txt'),
                QUrl('http://example.com/')]))
    self.assertAnswer(
        one.sidebarUrls(), QList[QUrl]([QUrl('file:///home/me/notes.txt')]))
    other.setSidebarUrls(
        QList[QUrl](
            [
                QUrl('file:///home/me/notes.txt'),
                QUrl('http://example.com/'),
                QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')]))
    self.assertAnswer(
        other.sidebarUrls(),
        QList[QUrl]([QUrl('file:///home/me/notes.txt')]))

  def test_set_default_suffix(self) -> None:
    """What 'setDefaultSuffix' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setDefaultSuffix(const QString &suffix)
    one.setDefaultSuffix('Hello World')
    self.assertAnswer(one.defaultSuffix(), 'Hello World')
    other.setDefaultSuffix('abcdefgh')
    self.assertAnswer(other.defaultSuffix(), 'abcdefgh')

  def test_set_history(self) -> None:
    """What 'setHistory' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setHistory(const QStringList &paths)
    one.setHistory(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setHistory(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_item_delegate(self) -> None:
    """What 'setItemDelegate' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setItemDelegate(QAbstractItemDelegate *delegate)
    delegate = QStyledItemDelegate()
    one.setItemDelegate(delegate)
    delegate2 = QStyledItemDelegate()
    other.setItemDelegate(delegate2)

  def test_set_supported_schemes(self) -> None:
    """What 'setSupportedSchemes' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setSupportedSchemes(const QStringList &schemes)
    one.setSupportedSchemes(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.supportedSchemes(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setSupportedSchemes(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.supportedSchemes(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_proxy_model(self) -> None:
    """What 'setProxyModel' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setProxyModel(QAbstractProxyModel *model)
    model = QIdentityProxyModel()
    one.setProxyModel(model)
    model2 = QIdentityProxyModel()
    other.setProxyModel(model2)

  def test_set_options(self) -> None:
    """What 'setOptions' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::setOptions(Options options)
    one.setOptions(QFileDialog.Options.ShowDirsOnly)
    self.assertAnswer(
        one.filter(),
        QDir.Filters.Dirs |
        QDir.Filters.Drives |
        QDir.Filters.AllDirs |
        QDir.Filters.NoDot |
        QDir.Filters.NoDotDot)
    self.assertAnswer(one.options(), QFileDialog.Options.ShowDirsOnly)
    other.setOptions(QFileDialog.Options.DontUseCustomDirectoryIcons)
    self.assertAnswer(
        other.options(), QFileDialog.Options.DontUseCustomDirectoryIcons)

  def test_made(self) -> None:
    """What a new QFileDialog answers."""
    #  QFileDialog::QFileDialog(QWidget *parent, Qt::WindowFlags f)
    parent3 = QWidget()
    made = QFileDialog(parent3, Qt.WindowFlags.Window)
    parent4 = QWidget()
    made = QFileDialog(parent4, Qt.WindowFlags.WindowFullscreenButtonHint)
    #  QFileDialog::QFileDialog(QWidget *parent, const QString &caption,
    #      const QString &directory, const QString &filter)
    parent5 = QWidget()
    made = QFileDialog(parent5, 'Hello World', 'abcdefgh', 'x=1; y=2')
    self.assertAnswer(made.nameFilters(), QStringList(['x=1; y=2']))
    parent6 = QWidget()
    made = QFileDialog(parent6, 'abcdefgh', 'x=1; y=2', 'Hello World')
    self.assertAnswer(made.nameFilters(), QStringList(['Hello World']))
    made = QFileDialog()
    parent7 = QWidget()
    made = QFileDialog(parent7)
    parent8 = QWidget()
    made = QFileDialog(parent8, 'Hello World')
    parent9 = QWidget()
    made = QFileDialog(parent9, 'Hello World', 'abcdefgh')

  def test_file_selected(self) -> None:
    """What 'fileSelected' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::fileSelected(const QString &file)
    self.assertEmits(one.fileSelected, ('Hello World',), ('Hello World',))
    self.assertEmits(other.fileSelected, ('abcdefgh',), ('abcdefgh',))

  def test_files_selected(self) -> None:
    """What 'filesSelected' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::filesSelected(const QStringList &files)
    self.assertEmits(
        one.filesSelected,
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),),
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),))
    self.assertEmits(
        other.filesSelected,
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),),
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),))

  def test_current_changed(self) -> None:
    """What 'currentChanged' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::currentChanged(const QString &path)
    self.assertEmits(one.currentChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.currentChanged, ('abcdefgh',), ('abcdefgh',))

  def test_directory_entered(self) -> None:
    """What 'directoryEntered' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::directoryEntered(const QString &directory)
    self.assertEmits(
        one.directoryEntered, ('Hello World',), ('Hello World',))
    self.assertEmits(other.directoryEntered, ('abcdefgh',), ('abcdefgh',))

  def test_url_selected(self) -> None:
    """What 'urlSelected' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::urlSelected(const QUrl &url)
    self.assertEmits(
        one.urlSelected,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.urlSelected,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_urls_selected(self) -> None:
    """What 'urlsSelected' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::urlsSelected(const QList<QUrl> &urls)
    self.assertEmits(
        one.urlsSelected,
        (
            QList[QUrl](
                [
                    QUrl(
                        'https://me:pw@example.org:8080/a/b.txt?x=1&y=2#to'
                        'p'),
                    QUrl('file:///home/me/notes.txt'),
                    QUrl('http://example.com/')]),),
        (
            QList[QUrl](
                [
                    QUrl(
                        'https://me:pw@example.org:8080/a/b.txt?x=1&y=2#to'
                        'p'),
                    QUrl('file:///home/me/notes.txt'),
                    QUrl('http://example.com/')]),))
    self.assertEmits(
        other.urlsSelected,
        (
            QList[QUrl](
                [
                    QUrl('file:///home/me/notes.txt'),
                    QUrl('http://example.com/'),
                    QUrl(
                        'https://me:pw@example.org:8080/a/b.txt?x=1&y='
                        '2#top')]),),
        (
            QList[QUrl](
                [
                    QUrl('file:///home/me/notes.txt'),
                    QUrl('http://example.com/'),
                    QUrl(
                        'https://me:pw@example.org:8080/a/b.txt?x=1&y='
                        '2#top')]),))

  def test_current_url_changed(self) -> None:
    """What 'currentUrlChanged' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::currentUrlChanged(const QUrl &url)
    self.assertEmits(
        one.currentUrlChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.currentUrlChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_directory_url_entered(self) -> None:
    """What 'directoryUrlEntered' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::directoryUrlEntered(const QUrl &directory)
    self.assertEmits(
        one.directoryUrlEntered,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.directoryUrlEntered,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_filter_selected(self) -> None:
    """What 'filterSelected' answers."""
    one, other = self.one, self.other
    #  void QFileDialog::filterSelected(const QString &filter)
    self.assertEmits(one.filterSelected, ('Hello World',), ('Hello World',))
    self.assertEmits(other.filterSelected, ('abcdefgh',), ('abcdefgh',))

class TestQFileDialogOfQt(TestQFileDialog):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
