"""
TestFilesAsAModel has a program take what is asked of the model of the files
and hand it on, and asks the model what it knows of a file beyond its name.
By hand: Charon leaves what works on files to it, and makes no class of a
program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import Any, List

from cutienator.QtCore import QCoreApplication, QDateTime, QEvent, QFile
from cutienator.QtCore import QIODevice, QMimeData, QTimerEvent
from cutienator.QtCore import QTimeZone, QUrl, Qt
from cutienator.QtGui import QAbstractFileIconProvider, QColor
from cutienator.QtGui import QFileOpenEvent, QFileSystemModel
from cutienator.QtGui import QGuiApplication, QIcon, QPixmap

from tests.handed_on import HandedOn
from tests.in_folder import InFolder

ROLE = Qt.ItemDataRole
NAMES = (
    'index', 'parent', 'sibling', 'hasChildren', 'canFetchMore', 'fetchMore',
    'rowCount', 'columnCount', 'data', 'setData', 'headerData', 'flags',
    'sort', 'mimeTypes', 'mimeData', 'dropMimeData', 'supportedDropActions',
    'roleNames', 'timerEvent', 'event')


class OneIcon(QAbstractFileIconProvider):
  """Gives a green icon for each file, and says what kind it is."""

  def __init__(self) -> None:
    """Nothing is asked yet."""
    super().__init__()
    self.asked = []  # type: List[str]

  def icon(self, what: Any) -> QIcon:
    """Notes which file."""
    self.asked.append(what.fileName())
    picture = QPixmap(8, 8)
    picture.fill(QColor(0, 255, 0))
    return QIcon(picture)

  def type(self, info: Any) -> str:
    """Says how long its name is."""
    return 'kind %d' % len(info.fileName())


class TestFilesAsAModel(HandedOn, InFolder):
  """QFileSystemModel and QFileOpenEvent."""

  @classmethod
  def setUpClass(cls) -> None:
    """Icons need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def settle(self, model: QFileSystemModel, count: int) -> Any:
    """Gives the folder of the test once the model has read it."""
    root = model.setRootPath(self.folder)
    self.until(lambda: model.rowCount(root) == count)
    return root

  def answers(self, one: QFileSystemModel) -> List[Any]:
    """Asks a model all there is, and gives what it said."""
    root, orders = self.settle(one, 3), []
    for way in (Qt.SortOrder.DescendingOrder, Qt.SortOrder.AscendingOrder):
      one.sort(0, way)
      orders.append([one.data(one.index(row, 0, root)).value()
                     for row in range(3)])
    text = one.index('%s/a.txt' % self.folder)
    inner = one.index('%s/sub' % self.folder)
    said = [
        one.fileName(one.parent(text)) == os.path.basename(self.folder),
        one.index(text.row(), 0, root) == text,
        one.sibling(text.row(), 1, text).column(),
        one.hasChildren(inner), one.hasChildren(text),
        one.canFetchMore(inner), one.rowCount(root), one.columnCount(root),
        one.data(text, ROLE.DisplayRole.value).value(),
        one.headerData(1, Qt.Orientation.Horizontal,
                       ROLE.DisplayRole.value).value(), orders,
        one.flags(text), [*one.mimeTypes()], one.supportedDropActions(),
        len(one.roleNames()),
        [url.toLocalFile() for url in one.mimeData([text]).urls()]]
    one.fetchMore(inner)
    self.until(lambda: one.rowCount(inner) == 1)
    one.setReadOnly(False)
    said.append(one.setData(text, 'n.txt', ROLE.EditRole.value))
    said.append(sorted(os.listdir(self.folder)))
    data = QMimeData()
    data.setUrls([QUrl.fromLocalFile('%s/n.txt' % self.folder)])
    said.append(one.dropMimeData(
        data, Qt.DropAction.CopyAction, -1, -1, inner))
    said.append(sorted(os.listdir('%s/sub' % self.folder)))
    said.append(one.setData(text, 'a.txt', ROLE.EditRole.value))
    os.remove('%s/sub/n.txt' % self.folder)
    QCoreApplication.sendEvent(one, QEvent(QEvent.Type.User))
    QCoreApplication.sendEvent(one, QTimerEvent(12345))
    return said

  def test_handed_on(self) -> None:
    """A model of a program that hands all on says what Qt's own does."""
    self.write('a.txt', b'abc')
    self.write('b.dat', b'needle')
    self.write('sub/c.txt', b'')
    own = self.handingOn(QFileSystemModel, *NAMES)
    wanted = self.answers(QFileSystemModel())
    del own.taken[:]
    self.assertEqual(self.answers(own()), wanted)
    self.assertEqual({*NAMES} - {*own.taken}, set())
    self.assertEqual(wanted[:9], [
        True, True, 1, True, False, True, 3, 4, 'a.txt'])
    self.assertEqual(wanted[9], QFileSystemModel().tr('Size'))
    self.assertEqual(
        [[name for name in names if name != 'sub'] for names in wanted[10]],
        [['b.dat', 'a.txt'], ['a.txt', 'b.dat']])
    drop = Qt.DropAction
    self.assertEqual(wanted[12:14], [['text/uri-list'], (
        drop.CopyAction | drop.MoveAction | drop.LinkAction)])
    self.assertEqual(wanted[-6:], [
        ['%s/a.txt' % self.folder], True, ['b.dat', 'n.txt', 'sub'], True,
        ['c.txt', 'n.txt'], True])

  def test_known(self) -> None:
    """What kind a file is, when it was written, and its icon."""
    self.write('a.txt', b'abc')
    self.write('sub/c.txt', b'')
    os.utime('a.txt', (1000000000, 1000000000))
    one, icons = QFileSystemModel(), OneIcon()
    one.setIconProvider(icons)
    root = self.settle(one, 2)
    self.assertEqual(one.rootDirectory().path(), self.folder)
    text = one.index('%s/a.txt' % self.folder)
    self.assertEqual(one.type(text), 'kind 5')
    self.assertEqual(one.type(one.index('%s/sub' % self.folder)), 'kind 3')
    found = one.lastModified(text)
    self.assertEqual(found.toSecsSinceEpoch(), 1000000000)
    self.assertEqual(
        found, QDateTime.fromSecsSinceEpoch(1000000000))
    far = one.lastModified(text, QTimeZone(3600 * 5))
    self.assertEqual(far.toSecsSinceEpoch(), 1000000000)
    self.assertEqual(far.offsetFromUtc(), 3600 * 5)
    #  A thousand million seconds: 1:46:40 on the ninth of September 2001.
    self.assertEqual(far.toString('yyyy-MM-dd hh:mm:ss'),
                     '2001-09-09 06:46:40')
    icon = one.fileIcon(text)
    self.assertEqual(icon.pixmap(8, 8).toImage().pixelColor(3, 3),
                     QColor(0, 255, 0))
    self.assertIn('a.txt', icons.asked)
    self.assertEqual(one.rowCount(root), 2)

  def test_options(self) -> None:
    """What a model is told to leave out."""
    one, option = QFileSystemModel(), QFileSystemModel.Option
    for each in (option.DontWatchForChanges,
                 option.DontUseCustomDirectoryIcons):
      before = one.testOption(each)
      one.setOption(each, not before)
      self.assertIs(one.testOption(each), not before)
      self.assertEqual(bool(one.options() & each), not before)
      one.setOption(each, before)
      self.assertIs(one.testOption(each), before)
    one.setOption(option.DontWatchForChanges)
    self.assertTrue(one.testOption(option.DontWatchForChanges))
    #  Such a model does not hear of a file that comes later, and another
    #  does.
    self.write('a.txt', b'')
    other = QFileSystemModel()
    root, there = self.settle(one, 1), self.settle(other, 1)
    self.write('b.txt', b'')
    self.until(lambda: other.rowCount(there) == 2)
    self.assertEqual(one.rowCount(root), 1)

  def test_told_to_open(self) -> None:
    """A desktop that has a program open a file sends an event, and the
    program opens the file by it."""
    self.write('a.txt', b'needle')
    event, file = QFileOpenEvent('%s/a.txt' % self.folder), QFile()
    self.assertTrue(event.openFile(file, QIODevice.OpenModeFlag.ReadOnly))
    self.assertEqual(bytes(file.readAll()), b'needle')
    self.assertEqual(file.fileName(), '%s/a.txt' % self.folder)
    file.close()
    none, file = QFileOpenEvent('%s/none.txt' % self.folder), QFile()
    self.assertFalse(none.openFile(file, QIODevice.OpenModeFlag.ReadOnly))
    self.assertFalse(file.isOpen())
