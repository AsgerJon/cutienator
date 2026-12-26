"""
TestFilesChosen works with the dialog that asks for files, in a folder of its
own: what it stands at, and the ready-made questions, which a timer answers.
By hand: Charon leaves what works on files to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, Callable, List

from cutienator.QtCore import QByteArray, QEvent, QFileInfo, QMimeDatabase
from cutienator.QtCore import QSize, QString, QStringList, Qt, QTimer
from cutienator.QtCore import QUrl
from cutienator.QtGui import QAction
from cutienator.QtWidgets import QApplication, QDialog, QFileDialog
from cutienator.QtWidgets import QFileIconProvider, QLineEdit

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

OPTION = QFileDialog.Option.DontUseNativeDialog
OWN = Qt.ApplicationAttribute.AA_DontUseNativeDialogs


class Noting(QFileDialog):
  """A dialog of a program that notes what Qt has it do."""

  def __init__(self, folder: str) -> None:
    """It has noted nothing."""
    self.notes = []  # type: List[Any]
    super().__init__(None, 'Files', folder)
    self.setOption(OPTION)

  def setVisible(self, isShown: bool) -> None:
    """Notes it, and hands it on."""
    self.notes.append(('setVisible', isShown))
    super().setVisible(isShown)

  def done(self, result: int) -> None:
    """Notes it, and hands it on."""
    self.notes.append(('done', result))
    super().done(result)

  def changeEvent(self, event: QEvent) -> None:
    """Notes it, and hands it on."""
    self.notes.append(('changeEvent', event.type()))
    super().changeEvent(event)


class TestFilesChosen(InFolder, KeptTest):
  """QFileDialog."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application; the dialogs are those of Qt."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    cls.before = cls.app.testAttribute(OWN)
    cls.app.setAttribute(OWN)

  @classmethod
  def tearDownClass(cls) -> None:
    """As it was."""
    cls.app.setAttribute(OWN, cls.before)
    super().tearDownClass()

  def setUp(self) -> None:
    """Two files and a folder."""
    super().setUp()
    self.write('a.txt', b'abc')
    self.write('b.png', b'abc')
    self.write('inner/c.txt', b'abc')
    self.url = QUrl.fromLocalFile(self.folder)

  def answer(self, act: Callable[[QFileDialog], Any]) -> None:
    """Has a timer hand the dialog that is open then to a function."""

    def run() -> None:
      """Finds it, and does it."""
      one = QApplication.activeModalWidget()
      self.assertIsInstance(one, QFileDialog)
      self.seen.append((one.windowTitle(), one.acceptMode(),
                        one.directory().absolutePath()))
      act(one)

    self.seen = []  # type: List[Any]
    QTimer.singleShot(0, run)

  @staticmethod
  def take(name: str) -> Callable[[QFileDialog], None]:
    """Gives what chooses a file and presses 'Open' or 'Save'."""

    def act(one: QFileDialog) -> None:
      """Does it."""
      one.selectFile(name)
      one.accept()

    return act

  def test_where_it_stands(self) -> None:
    """The folder, the file, the filters and where it has been."""
    one = QFileDialog(None, 'Files', self.folder)
    one.setOption(OPTION)
    self.assertEqual(one.directoryUrl().toLocalFile(), self.folder)
    #  The pictures of the files come from an object the dialog made.
    given, plain = one.iconProvider(), QFileIconProvider()
    kind, size = QFileIconProvider.IconType.Folder, QSize(16, 16)
    self.assertFalse(given.uglySide.isOurs())
    for what in (kind, QFileInfo(self.folder), QFileInfo('a.txt')):
      looks = [each.icon(what).pixmap(size).toImage()
               for each in (given, plain)]
      self.assertFalse(looks[0].isNull())
      self.assertTrue(looks[0] == looks[1])
    inner = QUrl.fromLocalFile('%s/inner' % self.folder)
    one.setDirectoryUrl(inner)
    self.assertEqual(one.directoryUrl(), inner)
    one.setDirectory(self.folder)
    path = '%s/a.txt' % self.folder
    one.selectUrl(QUrl.fromLocalFile(path))
    self.assertEqual([*one.selectedFiles()], [path])
    one.setNameFilter('Text (*.txt);;Pictures (*.png)')
    self.assertEqual(
        [*one.nameFilters()], ['Text (*.txt)', 'Pictures (*.png)'])
    self.assertEqual(one.selectedNameFilter(), 'Text (*.txt)')
    one.setMimeTypeFilters(QStringList(['text/plain', 'image/png']))
    self.assertEqual(one.selectedMimeTypeFilter(), 'text/plain')
    one.selectMimeTypeFilter('image/png')
    self.assertEqual(one.selectedMimeTypeFilter(), 'image/png')
    self.assertIn('*.png', one.selectedNameFilter())
    self.assertEqual(QMimeDatabase().mimeTypeForName(
        'image/png').filterString(), one.selectedNameFilter())
    one.setHistory(QStringList([self.folder, inner.toLocalFile()]))
    held = [os.path.realpath(each).replace(os.sep, '/')
            for each in one.history()]
    self.assertLessEqual({self.folder, inner.toLocalFile()}, {*held})

  def test_where_to_save(self) -> None:
    """The name of a file that need not be there, as a path or a URL."""
    path, chosen = '%s/new.txt' % self.folder, QString()
    save = QFileDialog.AcceptMode.AcceptSave
    self.answer(self.take('new.txt'))
    self.assertEqual(QFileDialog.getSaveFileName(
        None, 'Save', self.folder, 'Text (*.txt);;All (*)', chosen), path)
    self.assertEqual(self.seen, [('Save', save, self.folder)])
    self.assertEqual(str(chosen), 'Text (*.txt)')
    self.answer(self.take('new.txt'))
    self.assertEqual(QFileDialog.getSaveFileUrl(
        None, 'Save', self.url, 'Text (*.txt)').toLocalFile(), path)
    self.assertEqual(self.seen, [('Save', save, self.folder)])
    self.assertFalse(os.path.exists('new.txt'))
    self.answer(lambda one: one.reject())
    self.assertEqual(
        QFileDialog.getSaveFileName(None, 'Save', self.folder), '')
    self.answer(lambda one: one.reject())
    self.assertTrue(
        QFileDialog.getSaveFileUrl(None, 'Save', self.url).isEmpty())

  def test_what_to_open(self) -> None:
    """Several files, and a folder, as URLs."""
    both = QFileDialog.FileMode.ExistingFiles
    modes = []  # type: List[Any]

    def act(one: QFileDialog) -> None:
      """Writes the names of the two, as a person can."""
      modes.append(one.fileMode())
      one.findChildren(QLineEdit)[0].setText('"a.txt" "b.png"')
      one.accept()

    self.answer(act)
    given = QFileDialog.getOpenFileUrls(None, 'Open', self.url)
    self.assertEqual(modes, [both])
    self.assertEqual(sorted(QFileInfo(each.toLocalFile()).fileName()
                            for each in given), ['a.txt', 'b.png'])
    self.answer(lambda one: one.reject())
    self.assertEqual(
        len(QFileDialog.getOpenFileUrls(None, 'Open', self.url)), 0)
    self.answer(self.take('inner'))
    self.assertEqual(QFileDialog.getExistingDirectoryUrl(
        None, 'Folder', self.url).toLocalFile(), '%s/inner' % self.folder)
    self.assertEqual(self.seen[0][0], 'Folder')
    self.answer(lambda one: one.reject())
    self.assertTrue(QFileDialog.getExistingDirectoryUrl(
        None, 'Folder', self.url).isEmpty())

  def test_saved_at_once(self) -> None:
    """What is handed over is in the file that is chosen."""
    QFileDialog.saveFileContent(QByteArray(b'needle'), 'd.txt')
    self.until(QApplication.activeModalWidget)
    one = QApplication.activeModalWidget()
    self.assertIsInstance(one, QFileDialog)
    self.assertEqual(
        [os.path.basename(each) for each in one.selectedFiles()], ['d.txt'])
    one.setDirectory(self.folder)
    self.take('d.txt')(one)
    self.until(lambda: os.path.exists('d.txt') and self.read('d.txt'))
    self.assertEqual(self.read('d.txt'), b'needle')

  def test_handed_on(self) -> None:
    """A dialog of a program hears that it is shown, changed and done."""
    one, ends = Noting(self.folder), []
    one.finished.connect(ends.append)
    self.answer(self.take('a.txt'))
    self.assertEqual(one.exec(), QDialog.DialogCode.Accepted.value)
    self.assertEqual(ends, [1])
    self.assertEqual([*one.selectedFiles()], ['%s/a.txt' % self.folder])
    self.assertIn(('setVisible', True), one.notes)
    self.assertIn(('done', 1), one.notes)
    self.assertFalse(one.isVisible())
    del one.notes[:]
    word = self.renamed(one)
    self.app.sendEvent(one, QEvent(QEvent.Type.LanguageChange))
    self.assertIn(
        ('changeEvent', QEvent.Type.LanguageChange), one.notes)
    self.assertEqual(self.action(one).text(), word)

  @staticmethod
  def action(one: QFileDialog) -> QAction:
    """Gives what renames a file, out of the menu over the files."""
    return one.findChild(QAction, 'qt_rename_action')

  def renamed(self, one: QFileDialog) -> str:
    """Has it say something else, and gives what it said: with a new
    language Qt writes all of its words anew."""
    word = self.action(one).text()
    self.action(one).setText('hay')
    self.assertNotEqual(word, 'hay')
    return word

  def test_asked_of_one_qt_made(self) -> None:
    """The one of a ready-made question is changed, hidden and ended by the
    functions of its class."""

    def act(one: QFileDialog) -> None:
      """Hides it, shows it, and ends it."""
      self.assertFalse(one.uglySide.isOurs())
      told.append(one.isVisible())
      one.setVisible(False)
      told.append(one.isVisible())
      one.setVisible(True)
      told.append(one.isVisible())
      event = QEvent(QEvent.Type.LanguageChange)
      word = self.renamed(one)
      one.changeEvent(event)
      told.append(self.action(one).text() == word)
      one.selectFile('a.txt')
      one.done(1)

    told = []  # type: List[bool]
    self.answer(act)
    given = QFileDialog.getOpenFileName(None, 'Open', self.folder)
    self.assertEqual(given, '%s/a.txt' % self.folder)
    self.assertEqual(told, [True, False, True, True])
