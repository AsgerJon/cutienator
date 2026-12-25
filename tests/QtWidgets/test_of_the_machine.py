"""
TestOfTheMachine uses the widgets that show files, pictures and hints of the
machine. By hand: Charon leaves what works on files and on the desktop to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any

from cutienator.QtCore import QDir, QEventLoop, QFileInfo, QPoint, QSize
from cutienator.QtCore import QStringList, Qt, QTimer, QUrl
from cutienator.QtGui import QColor, QPixmap
from cutienator.QtWidgets import QApplication, QDialog, QFileDialog
from cutienator.QtWidgets import QFileIconProvider, QLabel, QMenu
from cutienator.QtWidgets import QSplashScreen, QStyle, QStyleFactory
from cutienator.QtWidgets import QSystemTrayIcon, QToolTip, QWhatsThis

from tests.in_folder import InFolder

OPTION = QFileDialog.Option.DontUseNativeDialog


class TestOfTheMachine(InFolder):
  """QFileDialog, QFileIconProvider, QSplashScreen, QToolTip, QWhatsThis,
  QStyleFactory and QSystemTrayIcon."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def dialog(self) -> QFileDialog:
    """Gives a dialog of Qt's own on the folder of the test."""
    one = QFileDialog(None, 'Files', self.folder)
    one.setOption(OPTION)
    self.assertTrue(one.testOption(OPTION))
    return one

  def test_what_a_dialog_is_told(self) -> None:
    """Each is read back."""
    one = self.dialog()
    self.assertEqual(one.windowTitle(), 'Files')
    self.assertEqual(one.directory().absolutePath(), self.folder)
    for name, value in (
        ('fileMode', QFileDialog.FileMode.ExistingFiles),
        ('acceptMode', QFileDialog.AcceptMode.AcceptSave),
        ('viewMode', QFileDialog.ViewMode.List),
        ('defaultSuffix', 'txt'),
        ('filter', QDir.Filter.Files | QDir.Filter.AllDirs)):
      with self.subTest(name=name):
        getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))(value)
        self.assertEqual(getattr(one, name)(), value)
    one.setNameFilters(QStringList(['Text (*.txt)', 'All (*)']))
    self.assertEqual([*one.nameFilters()], ['Text (*.txt)', 'All (*)'])
    one.selectNameFilter('All (*)')
    self.assertEqual(one.selectedNameFilter(), 'All (*)')
    label = QFileDialog.DialogLabel.Accept
    one.setLabelText(label, 'Take')
    self.assertEqual(one.labelText(label), 'Take')
    one.setSidebarUrls([QUrl.fromLocalFile(self.folder)])
    self.assertEqual(
        [each.toLocalFile() for each in one.sidebarUrls()], [self.folder])
    other = self.dialog()
    self.assertTrue(other.restoreState(one.saveState()))
    self.assertEqual(other.viewMode(), QFileDialog.ViewMode.List)

  def test_a_file_is_chosen(self) -> None:
    """By the program, as by a person who presses 'Open'."""
    self.write('a.txt', b'abc')
    one, told = self.dialog(), []
    one.setFileMode(QFileDialog.FileMode.ExistingFile)
    one.fileSelected.connect(told.append)
    one.selectFile('a.txt')
    path = '%s/a.txt' % self.folder
    self.assertEqual([*one.selectedFiles()], [path])
    self.assertEqual(
        [each.toLocalFile() for each in one.selectedUrls()], [path])
    QTimer.singleShot(0, one.accept)
    self.assertEqual(one.exec(), QDialog.DialogCode.Accepted.value)
    self.assertEqual(told, [path])

  def test_the_ready_made_questions(self) -> None:
    """Each gives the file, or nothing where it is left."""
    self.write('a.txt', b'abc')
    path = '%s/a.txt' % self.folder

    def end(isTaken: bool) -> Any:
      """Gives what ends the dialog that is open then."""

      def act() -> None:
        """Takes the file, or leaves."""
        held = QApplication.activeModalWidget()
        self.assertIsInstance(held, QFileDialog)
        if isTaken:
          held.selectFile('a.txt')
        (held.accept if isTaken else held.reject)()

      return act

    for isTaken in (True, False):
      wanted = path if isTaken else ''
      with self.subTest(isTaken=isTaken):
        QTimer.singleShot(0, end(isTaken))
        self.assertEqual(QFileDialog.getOpenFileName(
            None, 'Open', self.folder, 'Text (*.txt)', None, OPTION), wanted)
        QTimer.singleShot(0, end(isTaken))
        self.assertEqual([*QFileDialog.getOpenFileNames(
            None, 'Open', self.folder, 'Text (*.txt)', None, OPTION)],
            [path] if isTaken else [])
        QTimer.singleShot(0, end(isTaken))
        self.assertEqual(QFileDialog.getOpenFileUrl(
            None, 'Open', QUrl.fromLocalFile(self.folder), '', None,
            OPTION).toLocalFile(), wanted)
    QTimer.singleShot(0, end(False))
    self.assertEqual(QFileDialog.getExistingDirectory(
        None, 'Folder', self.folder,
        OPTION | QFileDialog.Option.ShowDirsOnly), '')

  def test_pictures_of_files(self) -> None:
    """A folder and a file, by what they are and by themselves."""
    one = QFileIconProvider()
    kind = QFileIconProvider.IconType
    self.assertFalse(one.icon(kind.Folder).isNull())
    self.assertFalse(one.icon(kind.File).isNull())
    self.assertFalse(one.icon(QFileInfo(self.folder)).isNull())
    self.assertNotEqual(one.type(QFileInfo(self.folder)), '')

  def test_shown_at_the_start(self) -> None:
    """A picture with a word on it, until the window is there."""
    picture, told = QPixmap(40, 30), []
    picture.fill(QColor(1, 2, 3))
    one = QSplashScreen(picture)
    one.messageChanged.connect(told.append)
    self.assertEqual(one.pixmap().size(), QSize(40, 30))
    one.show()
    one.showMessage('Loading', Qt.AlignmentFlag.AlignCenter, QColor('red'))
    self.assertEqual(one.message(), 'Loading')
    one.clearMessage()
    self.assertEqual(one.message(), '')
    self.assertEqual(told, ['Loading', ''])
    window = QLabel('window')
    window.show()
    one.finish(window)
    self.assertFalse(one.isVisible())

  def test_hints(self) -> None:
    """A hint is shown, and gone again."""
    window = QLabel('window')
    window.show()
    QToolTip.showText(QPoint(5, 5), 'a hint', window)
    self.assertTrue(QToolTip.isVisible())
    self.assertEqual(QToolTip.text(), 'a hint')
    QToolTip.hideText()
    loop = QEventLoop()
    QTimer.singleShot(500, loop.quit)
    loop.exec()
    self.assertFalse(QToolTip.isVisible())
    self.assertFalse(QWhatsThis.inWhatsThisMode())
    QWhatsThis.enterWhatsThisMode()
    self.assertTrue(QWhatsThis.inWhatsThisMode())
    QWhatsThis.leaveWhatsThisMode()
    self.assertFalse(QWhatsThis.inWhatsThisMode())
    self.assertTrue(QWhatsThis.createAction(window).isCheckable())

  def test_styles(self) -> None:
    """Every style there is can be made."""
    names = [*QStyleFactory.keys()]
    self.assertIn('Fusion', names)
    for name in names:
      self.assertIsInstance(QStyleFactory.create(name), QStyle)
    self.assertIsNone(QStyleFactory.create('no such style'))

  def test_in_the_tray(self) -> None:
    """What it is told; whether there is a tray is up to the desktop."""
    one, menu = QSystemTrayIcon(), QMenu()
    self.assertIsInstance(QSystemTrayIcon.isSystemTrayAvailable(), bool)
    one.setToolTip('hay')
    self.assertEqual(one.toolTip(), 'hay')
    one.setContextMenu(menu)
    self.assertIs(one.contextMenu(), menu)
    self.assertTrue(one.icon().isNull())
    self.assertFalse(one.isVisible())
