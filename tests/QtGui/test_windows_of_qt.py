"""
TestWindowsOfQt asks the objects of QtGui that Qt itself makes behind
widgets: the window under a widget, the model of the files a dialog shows,
and the picture that is dragged. By hand: a program makes none of them, and
Charon knows no way to them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import Any, List

from cutienator.occult import Rituals
from cutienator.QtCore import QEvent, QMimeData, QObject, QPoint, QPointF
from cutienator.QtCore import QTimer, QTimerEvent, QUrl, Qt
from cutienator.QtGui import QCloseEvent, QColor, QDrag, QExposeEvent
from cutienator.QtGui import QFileSystemModel, QGuiApplication
from cutienator.QtGui import QPaintDevice, QPaintDeviceWindow, QPaintEvent
from cutienator.QtGui import QPixmap, QRasterWindow, QRegion
from cutienator.QtGui import QResizeEvent, QStandardItemModel, QSurface
from cutienator.QtGui import QWindow

from tests.handed_on import HandedOn
from tests.in_folder import InFolder

METRIC = QPaintDevice.PaintDeviceMetric
ROLE = Qt.ItemDataRole
#  Each function of a window that Qt calls with an event, and which of them
#  leave it as it came.
TAKEN = ('closeEvent',)
EVENTS = (
    'exposeEvent', 'resizeEvent', 'paintEvent', 'moveEvent', 'focusInEvent',
    'focusOutEvent', 'showEvent', 'hideEvent', 'keyPressEvent',
    'keyReleaseEvent', 'mousePressEvent', 'mouseReleaseEvent',
    'mouseDoubleClickEvent', 'mouseMoveEvent', 'wheelEvent', 'touchEvent',
    'tabletEvent', 'closeEvent')


class TestWindowsOfQt(HandedOn, InFolder):
  """QWindow, QSurface, QRasterWindow, QPaintDeviceWindow and
  QFileSystemModel."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application of theirs."""
    super().setUpClass()
    if 'QtWidgets' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('there is no QtWidgets here')
    from cutienator.QtWidgets import QApplication
    cls.app = QGuiApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise unittest.SkipTest('an application without widgets runs already')

  def widget(self) -> Any:
    """Gives a widget that is shown, with a line to write in."""
    from cutienator.QtWidgets import QLineEdit, QWidget
    one = QWidget()
    one.line = QLineEdit('hay', one)
    one.resize(150, 90)
    one.show()
    self.addCleanup(one.hide)
    return one

  def test_asked(self) -> None:
    """The window under a widget knows the widget."""
    widget = self.widget()
    one = widget.windowHandle()
    self.assertIs(type(one), QWindow)
    self.assertEqual(one.size(), widget.size())
    self.assertIs(one.accessibleRoot().object(), widget)
    self.assertIs(one.focusObject(), widget)
    widget.line.setFocus()
    self.assertIs(one.focusObject(), widget.line)
    self.assertEqual(one.surfaceClass(), QSurface.SurfaceClass.Window)
    self.assertEqual(QSurface.size(one), widget.size())
    self.assertEqual(QSurface.surfaceType(one), one.surfaceType())
    self.assertEqual(QSurface.format(one).depthBufferSize(),
                     one.format().depthBufferSize())

  def test_events(self) -> None:
    """What a window has no use for it leaves to others: each event says that
    nobody took it, but the one that asks whether it may close."""
    one, held = self.widget().windowHandle(), []  # type: Any
    events = self.events(QPointF(20.0, 15.0), held)
    for name in EVENTS:
      with self.subTest(name=name):
        event = events[name][0]()
        event.setAccepted(True)
        getattr(one, name)(event)
        self.assertIs(event.isAccepted(), name in TAKEN)

  def test_event(self) -> None:
    """An event that is to close the window closes the widget."""
    widget = self.widget()
    one = widget.windowHandle()
    #  An event of a program is taken, one that means nothing here is not.
    self.assertTrue(one.event(QEvent(QEvent.Type.User)))
    self.assertFalse(one.event(QEvent(QEvent.Type.Style)))
    self.assertTrue(widget.isVisible())
    self.assertTrue(one.event(QCloseEvent()))
    self.assertFalse(widget.isVisible())

  def test_window_of_another(self) -> None:
    """A window by its number at the window system, as one of another
    program."""
    one = QWindow()
    one.setGeometry(30, 40, 70, 50)
    one.show()
    if QGuiApplication.platformName() == 'offscreen':
      self.assertIsNone(QWindow.fromWinId(one.winId()))
    elif QGuiApplication.platformName() == 'xcb':
      self.until(one.isExposed)
      other = QWindow.fromWinId(one.winId())
      self.assertIsNot(other, one)
      self.assertEqual(other.winId(), one.winId())
      self.assertEqual(other.size(), one.size())
      self.assertTrue(one.resolveInterface('QXcbWindow', 1))
    self.assertIsNone(one.resolveInterface('QNoSuchWindow', 1))
    one.hide()

  def test_dragged_picture(self) -> None:
    """While something is dragged, Qt shows its picture in a window of its
    own."""
    if QGuiApplication.platformName() != 'xcb':
      self.skipTest('only there Qt shows it in a window')
    source, data, seen = QObject(), QMimeData(), []  # type: Any
    data.setText('needle')
    drag, picture = QDrag(source), QPixmap(21, 13)
    picture.fill(QColor(255, 0, 0))
    drag.setMimeData(data)
    drag.setPixmap(picture)

    def look() -> None:
      """Finds the window, and asks it."""
      for one in QGuiApplication.allWindows():
        if one.metaObject().className() == 'QShapedPixmapWindow':
          seen.append(self.asked(one))
      QDrag.cancel()

    QTimer.singleShot(50, look)
    drag.exec(Qt.DropActions(Qt.DropAction.CopyAction))
    self.assertEqual(len(seen), 1)
    for name, found, wanted in seen[0]:
      self.assertEqual(found, wanted, name)

  @staticmethod
  def asked(one: QRasterWindow) -> List[Any]:
    """Asks a window that is painted what it is, and gives what it says with
    what it should."""
    base, plain, offset = QPaintDeviceWindow, QRasterWindow, QPoint()
    expose = QExposeEvent(QRegion(0, 0, 5, 5))
    paint, resize = QPaintEvent(QRegion(0, 0, 5, 5)), QResizeEvent(
        one.size(), one.size())
    paint.setAccepted(True)
    base.exposeEvent(one, expose)
    base.paintEvent(one, paint)
    plain.resizeEvent(one, resize)
    return [
        ('kind', type(one), QRasterWindow),
        ('width', plain.metric(one, METRIC.PdmWidth), one.width()),
        ('height', base.metric(one, METRIC.PdmHeight), one.height()),
        #  Qt's own paints nothing, and leaves the event as it came.
        ('taken', paint.isAccepted(), True),
        #  It is painted through what it is redirected to.
        ('engine', base.paintEngine(one), None),
        ('redirected', isinstance(plain.redirected(
            one, offset), QPaintDevice), True),
        ('event', [base.event(one, QEvent(each)) for each in (
            QEvent.Type.User, QEvent.Type.Style)], [True, False]),
        ('large', one.width() >= 21 and one.height() >= 13, True)]

  def test_model_of_a_box(self) -> None:
    """The model a box to choose from has made itself loses rows and
    columns, and the box with it."""
    from cutienator.QtWidgets import QComboBox
    box = QComboBox()
    box.addItems(['a', 'b', 'c', 'd'])
    one = box.model()
    self.assertIsInstance(one, QStandardItemModel)
    self.assertTrue(one.removeRows(1, 2))
    self.assertEqual([box.itemText(at) for at in range(box.count())],
                     ['a', 'd'])
    self.assertFalse(one.removeRows(1, 5))
    self.assertEqual(one.columnCount(), 1)
    self.assertTrue(one.removeColumns(0, 1))
    self.assertEqual(one.columnCount(), 0)

  def test_files_of_a_dialog(self) -> None:
    """The model a dialog shows files with, asked as the dialog asks it."""
    from cutienator.QtWidgets import QFileDialog
    self.write('a.txt', b'abc')
    self.write('b.dat', b'needle')
    self.write('sub/c.txt', b'needle')
    dialog = QFileDialog(None, 'hay', self.folder)
    dialog.setOption(QFileDialog.Option.DontUseNativeDialog, True)
    one = dialog.findChildren(QFileSystemModel)[0]
    root = one.index(self.folder)
    self.until(lambda: one.rowCount(root) == 3)
    #  Where folders come among them differs by the system.
    way = Qt.SortOrder
    for order, wanted in ((way.AscendingOrder, ['a.txt', 'b.dat']),
                          (way.DescendingOrder, ['b.dat', 'a.txt'])):
      one.sort(0, order)
      names = [one.data(one.index(row, 0, root)).value()
               for row in range(3)]
      self.assertEqual([name for name in names if name != 'sub'], wanted)
    text = one.index('%s/a.txt' % self.folder)
    inner = one.index('%s/sub' % self.folder)
    self.assertEqual(one.parent(text), root)
    self.assertEqual(one.columnCount(root), 4)
    size = one.sibling(text.row(), 1, text)
    self.assertEqual((size.row(), size.column()), (text.row(), 1))
    self.assertTrue(one.hasChildren(inner))
    self.assertFalse(one.hasChildren(text))
    self.assertTrue(one.canFetchMore(inner))
    one.fetchMore(inner)
    self.until(lambda: one.rowCount(inner) == 1)
    self.assertFalse(one.canFetchMore(inner))
    self.assertEqual(one.type(text), one.data(
        one.sibling(text.row(), 2, text)).value())
    heads = [one.headerData(
        at, Qt.Orientation.Horizontal, ROLE.DisplayRole.value).value()
        for at in range(4)]
    self.assertEqual(len({*heads}), 4)
    self.assertEqual(heads[:2], [one.tr('Name'), one.tr('Size')])
    self.assertTrue(one.flags(text) & Qt.ItemFlag.ItemIsSelectable)
    self.assertFalse(one.flags(text) & Qt.ItemFlag.ItemIsDropEnabled)
    self.assertEqual([*one.mimeTypes()], ['text/uri-list'])
    data = one.mimeData([text])
    self.assertEqual([url.toLocalFile() for url in data.urls()],
                     ['%s/a.txt' % self.folder])
    self.assertTrue(one.supportedDropActions() & Qt.DropAction.LinkAction)
    path = QFileSystemModel.Roles.FilePathRole.value
    self.assertEqual(bytes(one.roleNames()[path]), b'filePath')
    #  A dialog lets nobody write until it is told to.
    before = one.isReadOnly()
    self.addCleanup(one.setReadOnly, before)
    one.setReadOnly(True)
    self.assertFalse(one.setData(text, 'z.txt', ROLE.EditRole.value))
    one.setReadOnly(False)
    self.assertTrue(one.setData(text, 'z.txt', ROLE.EditRole.value))
    self.assertEqual(self.read('z.txt'), b'abc')
    more = QMimeData()
    more.setUrls([QUrl.fromLocalFile('%s/z.txt' % self.folder)])
    self.assertTrue(one.dropMimeData(
        more, Qt.DropAction.CopyAction, -1, -1, inner))
    self.assertEqual(self.read('sub/z.txt'), b'abc')
    self.assertTrue(one.event(QEvent(QEvent.Type.User)))
    self.assertFalse(one.event(QEvent(QEvent.Type.Style)))
    one.timerEvent(QTimerEvent(12345))
    self.assertEqual(one.rowCount(root), 3)
