"""
Ledger P247: calls with plain arguments that ended the program, in QtWidgets,
QtGui, QtPrintSupport and QtSvg.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from typing import Any, Callable, List
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QEvent, QMimeData, QModelIndex  # NOQA
from cutienator.QtCore import QObject  # NOQA
from cutienator.QtCore import QPoint, QPointF, QRect, QRectF  # NOQA
from cutienator.QtCore import QSize, Qt  # NOQA
from cutienator.QtGui import QAbstractTextDocumentLayout  # NOQA
from cutienator.QtGui import QBitmap, QBrush, QColor, QColorSpace  # NOQA
from cutienator.QtGui import QColorTransform  # NOQA
from cutienator.QtGui import QFileSystemModel, QFont, QFontDatabase  # NOQA
from cutienator.QtGui import QEnterEvent, QEventPoint  # NOQA
from cutienator.QtGui import QGuiApplication  # NOQA
from cutienator.QtGui import QGlyphRun, QGradient, QHoverEvent  # NOQA
from cutienator.QtGui import QIcon, QImage, QMouseEvent  # NOQA
from cutienator.QtGui import QNativeGestureEvent, QPointingDevice  # NOQA
from cutienator.QtGui import QTouchEvent  # NOQA
from cutienator.QtGui import QImageIOHandler, QPainter, QPalette  # NOQA
from cutienator.QtGui import QPicture, QPixmap, QPolygon, QRawFont  # NOQA
from cutienator.QtGui import QStandardItem, QStandardItemModel  # NOQA
from cutienator.QtGui import QRegion  # NOQA
from cutienator.QtGui import QTextBlock, QTextCursor, QTextDocument  # NOQA
from cutienator.QtGui import QTextLayout  # NOQA
from cutienator.QtWidgets import QApplication, QCalendarWidget  # NOQA
from cutienator.QtWidgets import QColumnView, QComboBox  # NOQA
from cutienator.QtWidgets import QCommonStyle, QDataWidgetMapper  # NOQA
from cutienator.QtWidgets import QDialogButtonBox, QDockWidget  # NOQA
from cutienator.QtWidgets import QFontComboBox  # NOQA
from cutienator.QtWidgets import QGraphicsAnchorLayout  # NOQA
from cutienator.QtWidgets import QGraphicsLinearLayout  # NOQA
from cutienator.QtWidgets import QGraphicsProxyWidget  # NOQA
from cutienator.QtWidgets import QGraphicsRectItem  # NOQA
from cutienator.QtWidgets import QGraphicsScene, QGraphicsTextItem  # NOQA
from cutienator.QtWidgets import QGraphicsView, QGraphicsWidget  # NOQA
from cutienator.QtWidgets import QHeaderView, QItemDelegate  # NOQA
from cutienator.QtWidgets import QLabel, QLineEdit, QListView  # NOQA
from cutienator.QtWidgets import QMainWindow, QMenu, QMenuBar  # NOQA
from cutienator.QtWidgets import QProxyStyle, QPushButton, QSplitter  # NOQA
from cutienator.QtWidgets import QSplitterHandle, QStackedLayout  # NOQA
from cutienator.QtWidgets import QStatusBar, QStyle, QStyleOption  # NOQA
from cutienator.QtWidgets import QStyledItemDelegate  # NOQA
from cutienator.QtWidgets import QStyleOptionButton  # NOQA
from cutienator.QtWidgets import QStyleOptionComplex  # NOQA
from cutienator.QtWidgets import QStylePainter, QTabBar  # NOQA
from cutienator.QtWidgets import QStyleOptionGraphicsItem  # NOQA
from cutienator.QtWidgets import QStyleOptionViewItem, QTableView  # NOQA
from cutienator.QtWidgets import QTreeView, QTreeWidget  # NOQA
from cutienator.QtWidgets import QTreeWidgetItem, QVBoxLayout  # NOQA
from cutienator.QtWidgets import QWidget, QWizard, QWizardPage  # NOQA
from cutienator.QtWidgets import qDrawPlainRect, qDrawShadePanel  # NOQA
from cutienator.occult import Rituals  # NOQA


class TestPlainArguments(TestCase):
  """What each says now, or does, and that the good call beside it works."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def _part(self, name: str) -> Any:
    """A part of Qt; the test is over where it is not here."""
    if name not in Rituals.getInstalledParts():
      self.skipTest('%s is not here' % name)
    return __import__('cutienator.%s' % name, fromlist=['x'])

  def _refused(self, kind: type, *calls: Callable[[], Any]) -> None:
    """Each of the calls raises an exception of that kind."""
    for number, call in enumerate(calls):
      with self.subTest(number):
        with self.assertRaises(kind):
          call()

  def _runs(self, program: str) -> str:
    """Runs a program of its own in an empty folder; gives what it prints."""
    source = os.pathsep.join(os.path.abspath(p) for p in sys.path if p)
    with tempfile.TemporaryDirectory() as room:
      ran = subprocess.run(
          [sys.executable, '-B', '-c', program], timeout=120, cwd=room,
          env=dict(os.environ, PYTHONPATH=source, MALLOC_PERTURB_='165'),
          stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    self.assertEqual(ran.returncode, 0, ran.stderr.decode()[-600:])
    return ran.stdout.decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Members that say how many there are  # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_count_for_a_role_or_a_group(self) -> None:
    """Qt read and wrote past the brushes of a palette."""
    pal, red = QPalette(), QBrush(QColor('red'))
    role, group = QPalette.ColorRole, QPalette.ColorGroup
    widget, style = QWidget(), QCommonStyle()
    none, no = role.NColorRoles, group.NColorGroups
    self._refused(
        ValueError,
        lambda: pal.color(none),
        lambda: pal.brush(none),
        lambda: pal.color(group.Active, none),
        lambda: pal.brush(no, role.Text),
        lambda: pal.setColor(none, QColor('red')),
        lambda: pal.setBrush(none, red),
        lambda: pal.setBrush(group.Active, none, red),
        lambda: pal.setColor(no, role.Text, QColor('red')),
        lambda: pal.setColorGroup(no, *[red] * 9),
        lambda: widget.setBackgroundRole(none),
        lambda: widget.setForegroundRole(none),
        lambda: pal.setCurrentColorGroup(no),
        lambda: pal.setCurrentColorGroup(group.All),
        lambda: pal.setCurrentColorGroup(group.Current))
    image = QImage(20, 20, QImage.Format.Format_ARGB32)
    with QPainter(image) as painter:
      with self.assertRaises(ValueError):
        style.drawItemText(painter, QRect(0, 0, 9, 9), 0, pal, True, 'a',
                           none)
      style.drawItemText(painter, QRect(0, 0, 9, 9), 0, pal, True, 'a',
                         role.Text)
    pal.setBrush(group.All, role.Text, red)
    self.assertEqual(pal.color(group.Disabled, role.Text), QColor('red'))
    for one in (group.Disabled, group.Inactive, group.Normal):
      pal.setCurrentColorGroup(one)
      self.assertEqual(pal.currentColorGroup().value, one.value)
      self.assertEqual(pal.color(role.Text), QColor('red'))
    widget.setBackgroundRole(role.Base)
    self.assertIs(widget.backgroundRole(), role.Base)

  def test_a_count_for_an_icon_or_a_gradient(self) -> None:
    """Names and colors past the last one."""
    none, preset = QIcon.ThemeIcon.NThemeIcons, QGradient.Preset
    image = QImage(20, 20, QImage.Format.Format_ARGB32)
    image.fill(Qt.GlobalColor.white)
    with QPainter(image) as painter:
      self._refused(
          ValueError,
          lambda: QIcon.fromTheme(none),
          lambda: QIcon.fromTheme(none, QIcon()),
          lambda: QIcon.hasThemeIcon(none),
          lambda: QGradient(preset.NumPresets),
          lambda: painter.fillRect(0, 0, 9, 9, preset.NumPresets),
          lambda: painter.fillRect(QRect(0, 0, 9, 9), preset.NumPresets),
          lambda: painter.fillRect(QRectF(0, 0, 9, 9), preset.NumPresets))
      painter.fillRect(0, 0, 9, 9, preset.PerfectBlue)
    self.assertNotEqual(image.pixel(4, 4), 0xffffffff)
    self.assertIsInstance(
        QIcon.hasThemeIcon(QIcon.ThemeIcon.EditCopy), bool)
    self.assertGreater(len(QGradient(preset.WarmFlame).stops()), 1)

  def test_a_count_for_a_format(self) -> None:
    """Of an image; and a bitmap of a format that is none of its two."""
    none = QImage.Format.NImageFormats
    rgb = QImage.Format.Format_RGB32
    image = QImage(4, 4, QImage.Format.Format_ARGB32)
    image.setColorSpace(QColorSpace(QColorSpace.NamedColorSpace.SRgb))
    space = QColorSpace(QColorSpace.NamedColorSpace.DisplayP3)
    turn = image.colorSpace().transformationToColorSpace(space)
    self._refused(
        ValueError,
        lambda: QImage.toPixelFormat(none),
        lambda: image.convertedToColorSpace(space, none),
        lambda: image.convertToColorSpace(space, none),
        lambda: image.colorTransformed(turn, none),
        lambda: image.applyColorTransform(turn, none),
        lambda: image.convertToFormat_inplace(
            none, Qt.ImageConversionFlag.AutoColor),
        lambda: QBitmap.fromData(QSize(8, 1), b'a',
                                 QImage.Format.Format_Invalid),
        lambda: QBitmap.fromData(QSize(8, 1), b'a', none))
    self.assertEqual(QBitmap.fromData(QSize(8, 1), b'a').width(), 8)
    self.assertIs(image.convertedToColorSpace(space, rgb).format(), rgb)
    self.assertIs(
        image.colorTransformed(QColorTransform(), rgb).format(), rgb)
    self.assertEqual(QImage.toPixelFormat(rgb).bitsPerPixel(), 32)
    self.assertTrue(QImage(4, 4, none).isNull())
    with self.assertRaises(TypeError):
      QImageIOHandler.allocateImage(  # type: ignore
          QSize(4, 4), rgb, None)
    self.assertTrue(QImageIOHandler.allocateImage(QSize(2, 2), rgb, image))

  def test_a_count_for_a_writing_system(self) -> None:
    """Of the fonts there are."""
    systems = QFontDatabase.WritingSystem
    none = systems.WritingSystemsCount
    self._refused(
        ValueError,
        lambda: QFontDatabase.families(none),
        lambda: QRawFont.fromFont(QFont(), none),
        lambda: QFontComboBox().setWritingSystem(none))
    self.assertIsInstance(len(QFontDatabase.families(systems.Latin)), int)
    self.assertIsInstance(
        QRawFont.fromFont(QFont(), systems.Latin), QRawFont)

  def test_a_count_for_a_pixmap_of_a_wizard(self) -> None:
    """Of the wizard and of a page of it."""
    kinds = QWizard.WizardPixmap
    for one in (QWizard(), QWizardPage()):  # type: Any
      with self.subTest(type(one).__name__):
        pixmap = QPixmap(4, 4)
        self._refused(
            ValueError,
            lambda: one.pixmap(kinds.NPixmaps),
            lambda: one.setPixmap(kinds.NPixmaps, pixmap))
        one.setPixmap(kinds.LogoPixmap, pixmap)
        self.assertEqual(one.pixmap(kinds.LogoPixmap).width(), 4)

  def test_a_count_for_a_size_hint(self) -> None:
    """Qt keeps four, and three of them in an anchor layout."""
    hints = Qt.SizeHint
    widget, layout = QGraphicsWidget(), QGraphicsAnchorLayout()
    linear = QGraphicsLinearLayout()
    widget.setLayout(linear)
    self._refused(
        ValueError,
        lambda: widget.effectiveSizeHint(hints.NSizeHints),
        lambda: widget.sizeHint(hints.NSizeHints),
        lambda: linear.sizeHint(hints.NSizeHints),
        lambda: layout.sizeHint(hints.NSizeHints),
        lambda: QGraphicsProxyWidget().sizeHint(hints.NSizeHints))
    self.assertFalse(layout.sizeHint(hints.MinimumDescent).isValid())
    self.assertTrue(layout.sizeHint(hints.PreferredSize).isValid())
    self.assertTrue(widget.effectiveSizeHint(hints.PreferredSize).isValid())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  An index of another model   # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_file_of_another_model(self) -> None:
    """Qt read a file at what is inside of the index."""
    files, other = QFileSystemModel(), QStandardItemModel(2, 2)
    files.setRootPath(os.path.dirname(os.path.abspath(__file__)))
    wrong = other.index(0, 0)
    bare = files.createIndex(0, 0)
    calls = [
        files.rowCount, files.hasChildren, files.canFetchMore,
        files.fetchMore, files.flags, files.fileInfo, files.filePath,
        files.isDir, files.size, files.type, files.lastModified,
        files.permissions, files.remove, files.rmdir,
        lambda i: files.index(0, 0, i), lambda i: files.sibling(0, 0, i),
        lambda i: files.setData(i, 'a'), lambda i: files.mkdir(i, 'a'),
        lambda i: files.mimeData([i]), lambda i: files.dropMimeData(
            QMimeData(), Qt.DropAction.CopyAction, 0, 0, i)
    ]  # type: List[Callable[[QModelIndex], Any]]
    for number, call in enumerate(calls):
      with self.subTest(number):
        for index in (wrong, bare):
          with self.assertRaises(ValueError):
            call(index)
    with self.assertRaises(TypeError):
      files.dropMimeData(
          None, Qt.DropAction.CopyAction, 0, 0, files.index('/'))
    with self.assertRaises(ValueError):
      files.hasIndex(0, 0, wrong)
    #  By a function of Qt it is a file that is not there.
    self.assertFalse(files.parent(wrong).isValid())
    here = files.index(os.path.dirname(os.path.abspath(__file__)))
    self.assertTrue(files.isDir(here) and files.fileInfo(here).isDir())
    self.assertEqual(
        files.filePath(here), os.path.dirname(os.path.abspath(__file__)))
    self.assertTrue(files.hasIndex(0, 0))
    self.assertTrue(files.isDir(QModelIndex()))
    self.assertEqual(files.rowCount(), files.rowCount(QModelIndex()))
    self.assertTrue(files.sibling(here.row(), 1, here).isValid())

  def test_nothing_is_not_removed(self) -> None:
    """'remove' of an index of nothing removed the folder the program runs
    in, with all there is in it."""
    given = self._runs('''
import os
open('kept', 'w').close()
os.mkdir('folder')
assert os.path.realpath(os.getcwd()) != os.path.realpath('/')
from cutienator.QtCore import QModelIndex
from cutienator.QtGui import QFileSystemModel, QGuiApplication
app = QGuiApplication([])
model = QFileSystemModel()
print(model.remove(QModelIndex()), sorted(os.listdir('.')))
model.setRootPath(os.getcwd())
print(model.remove(model.index(os.path.abspath('kept'))),
      sorted(os.listdir('.')))
''')
    self.assertEqual(given.split('\n')[:2], [
        "False ['folder', 'kept']", "True ['folder']"])

  def test_a_view_of_another_model(self) -> None:
    """Most functions of a view look; these did not."""
    tree, other = QTreeWidget(), QStandardItemModel(2, 2)
    item = QTreeWidgetItem(tree, ['a'])
    QTreeWidgetItem(item, ['b'])
    wrong, good = other.index(0, 0), tree.indexFromItem(item)
    column = QColumnView()
    column.setModel(QStandardItemModel(2, 1))
    combo, mapper = QComboBox(), QDataWidgetMapper()
    mapper.setModel(QStandardItemModel(2, 1))
    self._refused(
        ValueError,
        lambda: tree.itemFromIndex(wrong),
        lambda: tree.setCurrentIndex(wrong),
        lambda: tree.expandRecursively(wrong),
        lambda: tree.isRowHidden(0, wrong),
        lambda: tree.setRowHidden(0, wrong, True),
        lambda: tree.isFirstColumnSpanned(0, wrong),
        lambda: tree.setFirstColumnSpanned(0, wrong, True),
        lambda: tree.rowsInserted(wrong, 0, 0),
        lambda: QListView().setCurrentIndex(wrong),
        lambda: column.setRootIndex(wrong),
        lambda: column.scrollTo(wrong),
        lambda: column.createColumn(wrong),
        lambda: column.currentChanged(wrong, QModelIndex()),
        lambda: QColumnView().currentChanged(wrong, wrong),
        lambda: combo.setRootModelIndex(wrong),
        lambda: mapper.setRootIndex(wrong))
    self.assertIs(tree.itemFromIndex(good), item)
    self.assertIsNone(tree.itemFromIndex(QModelIndex()))
    tree.setCurrentIndex(good)
    self.assertIs(tree.currentItem(), item)
    tree.expandRecursively(good)
    self.assertTrue(item.isExpanded())
    tree.setRowHidden(0, good, True)
    self.assertTrue(tree.isRowHidden(0, good))
    column.setCurrentIndex(column.model().index(1, 0))
    self.assertEqual(column.currentIndex().row(), 1)

  def test_a_delegate_of_another_model(self) -> None:
    """It hands the index on to the 'setData' of the model."""
    tree, editor = QTreeWidget(), QLineEdit('new')
    QTreeWidgetItem(tree, ['a'])
    model, other = tree.model(), QStandardItemModel(1, 1)
    for delegate in (QStyledItemDelegate(), QItemDelegate()):  # type: Any
      with self.subTest(type(delegate).__name__):
        tree.topLevelItem(0).setText(0, 'a')
        with self.assertRaises(ValueError):
          delegate.setModelData(editor, model, other.index(0, 0))
        delegate.setModelData(editor, model, model.index(0, 0))
        self.assertEqual(tree.topLevelItem(0).text(0), 'new')
        event, option = QEvent(QEvent.Type.User), QStyleOptionViewItem()
        with self.assertRaises(TypeError):
          delegate.editorEvent(event, None, option, model.index(0, 0))
        with self.assertRaises(ValueError):
          delegate.editorEvent(event, model, option, other.index(0, 0))
        self.assertFalse(
            delegate.editorEvent(event, model, option, model.index(0, 0)))

  def test_a_style_with_no_option(self) -> None:
    """Qt reads it for each element; two ask the widget as well."""
    pal, box = QCommonStyle(), QTabBar()
    option, image = QStyleOption(), QImage(9, 9, QImage.Format.Format_RGB32)
    option.rect = QRect(0, 0, 40, 10)
    elements, controls = QStyle.SubElement, QStyle.ComplexControl
    complex_ = QStyleOptionComplex()
    for style in (pal, QProxyStyle()):  # type: Any
      with QPainter(image) as painter:
        self._refused(
            TypeError,
            lambda: style.drawControl(
                QStyle.ControlElement.CE_MenuTearoff, None, painter, box),
            lambda: style.subElementRect(
                elements.SE_CheckBoxIndicator, None, box),
            lambda: style.subControlRect(
                controls.CC_MdiControls, None, QStyle.SubControl.SC_None,
                box),
            lambda: style.hitTestComplexControl(
                controls.CC_MdiControls, None, QPoint(1, 1), box),
            lambda: style.subElementRect(
                elements.SE_TabBarScrollLeftButton, option, None))
        style.drawControl(
            QStyle.ControlElement.CE_MenuTearoff, option, painter, box)
      self.assertTrue(style.subElementRect(
          elements.SE_TabBarScrollLeftButton, option, box).isValid())
      self.assertTrue(style.subElementRect(
          elements.SE_CheckBoxIndicator, option, None).isValid())
      self.assertIsInstance(style.hitTestComplexControl(
          controls.CC_MdiControls, complex_, QPoint(1, 1), box),
          QStyle.SubControl)
      self.assertGreater(style.pixelMetric(
          QStyle.PixelMetric.PM_IndicatorWidth, None, None), 0)

  def test_a_style_of_another_part(self) -> None:
    """The twin of these in QtLabsStyleKit."""
    style = self._part('QtLabsStyleKit').QStyleKitStyle()
    element = QStyle.SubElement.SE_CheckBoxIndicator
    with self.assertRaises(TypeError):
      style.subElementRect(element, None, None)
    self.assertIsInstance(
        style.subElementRect(element, QStyleOptionButton()), QRect)

  def test_a_row_of_a_tree(self) -> None:
    """'drawBranches' reads the row Qt is at, and there may be none."""
    image = QImage(80, 40, QImage.Format.Format_ARGB32)
    rect, option = QRect(0, 0, 20, 20), QStyleOptionViewItem()
    option.rect = QRect(0, 0, 80, 20)
    seen = []

    class Tree(QTreeWidget):
      """Writes both of its own, and has Qt's run."""

      def drawRow(self, p: Any, o: Any, i: QModelIndex) -> None:
        """Notes it."""
        seen.append('row')
        super().drawRow(p, o, i)

      def drawBranches(self, p: Any, r: QRect, i: QModelIndex) -> None:
        """Notes it."""
        seen.append('branches')
        super().drawBranches(p, r, i)

    view, tree = QTreeView(), Tree()
    model = QStandardItemModel(3, 1)
    with QPainter(image) as painter:
      self._refused(
          RuntimeError,
          lambda: view.drawBranches(painter, rect, QModelIndex()),
          lambda: view.drawRow(painter, option, QModelIndex()),
          lambda: tree.drawBranches(painter, rect, QModelIndex()))
      del seen[:]
      view.setModel(model)
      view.drawBranches(painter, rect, model.index(0, 0))
      view.drawRow(painter, option, model.index(0, 0))
      other = QStandardItemModel(1, 1)
      with self.assertRaises(ValueError):
        view.drawBranches(painter, rect, other.index(0, 0))
      view.show()
      self.app.processEvents()
      model.removeRows(1, 2)
      view.drawRow(painter, option, model.index(0, 0))
      model.clear()
      with self.assertRaises(RuntimeError):
        view.drawBranches(painter, rect, QModelIndex())
      tree.addTopLevelItem(QTreeWidgetItem(['a']))
      tree.show()
      self.app.processEvents()
      tree.grab()
      self.assertEqual(seen[:2], ['row', 'branches'])
      with self.assertRaises(ValueError):
        tree.setState(tree.State.AnimatingState)
      tree.setState(tree.State.NoState)

  def test_columns_go_with_the_viewport(self) -> None:
    """A QColumnView with columns takes no other viewport."""
    view, first = QColumnView(), QWidget()
    view.setViewport(first)
    self.assertIs(view.viewport(), first)
    view.setModel(QStandardItemModel(2, 1))
    self._refused(RuntimeError, lambda: view.setViewport(None),
                  lambda: view.setViewport(QWidget()))
    view.setViewport(first)
    self.assertTrue(view.sizeHint().isValid())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  None, and what is not ready   # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_no_event(self) -> None:
    """Each reads the event it is handed."""
    scene = QGraphicsScene()
    text, proxy = QGraphicsTextItem('a'), QGraphicsProxyWidget()
    editable = QComboBox()
    editable.setEditable(True)
    self._refused(
        TypeError,
        lambda: QLabel('a').focusInEvent(None),
        lambda: QLabel('a').focusOutEvent(None),
        lambda: QMenu('a').paintEvent(None),
        lambda: QMenuBar().paintEvent(None),
        lambda: QTableView().paintEvent(None),
        lambda: QStatusBar().paintEvent(None),
        lambda: QListView().resizeEvent(None),
        lambda: QCalendarWidget().resizeEvent(None),
        lambda: editable.focusInEvent(None),
        lambda: editable.focusOutEvent(None),
        lambda: QGraphicsView(scene).paintEvent(None),
        lambda: QGraphicsView(scene).focusInEvent(None),
        lambda: QGraphicsView(scene).focusOutEvent(None),
        lambda: text.focusOutEvent(None),
        lambda: proxy.resizeEvent(None),
        lambda: proxy.focusOutEvent(None))
    #  Those that do not read it take None as before.
    QWidget().resizeEvent(None)
    QLabel('a').paintEvent(None)

  def test_a_pointer_event_with_no_device(self) -> None:
    """Qt asks the device for the point, and for who has grabbed it."""
    at, left = QPointF(1, 1), Qt.MouseButton.LeftButton
    none = None  # type: Any
    plain, kinds = Qt.KeyboardModifier.NoModifier, QEvent.Type
    device = QPointingDevice.primaryPointingDevice()
    self._refused(
        TypeError,
        lambda: QMouseEvent(
            kinds.MouseButtonPress, at, left, left, plain, none),
        lambda: QMouseEvent(
            kinds.MouseButtonPress, at, at, left, left, plain, none),
        lambda: QHoverEvent(kinds.HoverMove, at, at, at, plain, none),
        lambda: QEnterEvent(at, at, at, none),
        lambda: QNativeGestureEvent(
            Qt.NativeGestureType.PanNativeGesture, none, 1, at, at, at, 0.,
            at))
    for event in (
        QMouseEvent(kinds.MouseButtonPress, at, left, left, plain),
        QMouseEvent(kinds.MouseButtonPress, at, left, left, plain, device)):
      self.assertIsNone(event.exclusivePointGrabber())
      self.assertIsNone(event.exclusiveGrabber(event.point(0)))
      self.assertFalse(event.allPointsGrabbed())
      event.setExclusivePointGrabber(None)
    point = QEventPoint(1, QEventPoint.State.Pressed, at, at)
    touch = QTouchEvent(kinds.TouchBegin, None, plain, [point])
    #  Nobody has grabbed it, and nobody can.
    self.assertFalse(touch.allPointsGrabbed())
    self.assertIsNone(touch.exclusiveGrabber(point))
    self.assertEqual(len(touch.passiveGrabbers(point)), 0)
    self._refused(
        RuntimeError,
        lambda: touch.setExclusiveGrabber(point, None),
        lambda: touch.addPassiveGrabber(point, self.app),
        lambda: touch.removePassiveGrabber(point, self.app),
        lambda: touch.clearPassiveGrabbers(point))
    self.assertTrue(
        QTouchEvent(kinds.TouchCancel, None, plain, []).allPointsGrabbed())

  def test_no_option_and_no_splitter(self) -> None:
    """None where Qt reads through it at once."""
    modes, pixmap = QIcon.Mode, QPixmap(4, 4)
    for style in (QCommonStyle(), QProxyStyle()):  # type: Any
      for mode in (modes.Disabled, modes.Selected):
        with self.assertRaises(TypeError):
          style.generatedIconPixmap(mode, pixmap, None)
        style.generatedIconPixmap(mode, pixmap, QStyleOption())
      self.assertEqual(style.generatedIconPixmap(
          modes.Normal, pixmap, None).width(), 4)
    kind, splitter = Qt.Orientation.Horizontal, QSplitter()  # type: Any
    with self.assertRaises(TypeError):
      QSplitterHandle(kind, None)
    self.assertIs(QSplitterHandle(kind, splitter).splitter(), splitter)
    with self.assertRaises(TypeError):
      QDialogButtonBox().addButton(  # type: ignore
          None, QDialogButtonBox.ButtonRole.AcceptRole)
    image = QImage(9, 9, QImage.Format.Format_ARGB32)
    proxy, option = QGraphicsProxyWidget(), QStyleOptionGraphicsItem()
    proxy.setWidget(QPushButton('a'))
    with QPainter(image) as painter:
      with self.assertRaises(TypeError):
        proxy.paint(painter, None, None)
      proxy.paint(painter, option, None)

  def test_no_printer(self) -> None:
    """A dialog and a preview read the printer they are made with."""
    part = self._part('QtPrintSupport')
    for kind in (part.QAbstractPrintDialog, part.QPrintPreviewWidget):
      with self.assertRaises(TypeError):
        kind(None, None)
      self.assertIsNotNone(kind(part.QPrinter()))
    self.assertIsNone(part.QPrintPreviewWidget(None).parent())
    self.assertIsNotNone(part.QPrintDialog(None))

  def test_a_painter_that_paints_on_nothing(self) -> None:
    """As one made on a widget outside of its 'paintEvent' does. No such
    one is handed to Qt; see 'QPainter._lookBeforeHanding'."""
    idle, rect, pal = QPainter(), QRect(0, 0, 20, 20), QPalette()
    scene, view = QGraphicsScene(), QTreeView()
    scene.addItem(QGraphicsRectItem(0, 0, 9, 9))
    option, button = QStyleOptionButton(), QPushButton('a')
    layout, picture = QTextLayout('abc'), QPicture()
    layout.beginLayout()
    line = layout.createLine()
    layout.endLayout()
    with QPainter(picture) as painter:
      painter.drawLine(0, 0, 9, 9)
    document, header = QTextDocument('a'), QHeaderView(
        Qt.Orientation.Horizontal)
    header.setModel(QStandardItemModel(1, 1))
    context = QAbstractTextDocumentLayout.PaintContext()
    element, control = QStyle.PrimitiveElement, QStyle.ControlElement
    for style in (QCommonStyle(), QProxyStyle(), button.style()):
      self._refused(
          RuntimeError,
          lambda: style.drawPrimitive(
              element.PE_FrameGroupBox, option, idle, button),
          lambda: style.drawControl(
              control.CE_PushButton, option, idle, button),
          lambda: style.drawItemPixmap(idle, rect, 0, QPixmap(4, 4)))
    self._refused(
        RuntimeError,
        lambda: button.initPainter(idle),
        lambda: scene.render(idle),
        lambda: QIcon(QPixmap(4, 4)).paint(idle, rect),
        lambda: document.drawContents(idle),
        lambda: document.documentLayout().draw(idle, context),
        lambda: layout.drawCursor(idle, QPointF(0, 0), 1),
        lambda: line.draw(idle, QPointF(0, 0)),
        lambda: picture.play(idle),
        lambda: header.paintSection(idle, rect, 0),
        lambda: view.drawTree(idle, QRegion(rect)),
        lambda: qDrawPlainRect(idle, rect, QColor('red')),
        lambda: qDrawShadePanel(idle, rect, pal))
    image = QImage(40, 40, QImage.Format.Format_ARGB32)
    image.fill(Qt.GlobalColor.white)
    with QPainter(image) as painter:
      button.initPainter(painter)
      self.assertTrue(picture.play(painter))
      scene.render(painter)
      button.style().drawPrimitive(
          element.PE_FrameGroupBox, option, painter, button)
      qDrawPlainRect(painter, rect, QColor('red'))
      document.drawContents(painter)
    self.assertEqual(image.pixel(0, 0), 0xffff0000)

  def test_a_style_painter_with_no_style(self) -> None:
    """It has that of its widget, and may be begun without one."""
    image = QImage(20, 20, QImage.Format.Format_ARGB32)
    option, element = QStyleOptionButton(), QStyle.PrimitiveElement
    option.rect = QRect(0, 0, 19, 19)
    never, bare, whole = QStylePainter(), QStylePainter(), QStylePainter()
    self.assertTrue(bare.begin(image))
    for painter in (never, bare):
      self._refused(
          RuntimeError,
          lambda: painter.drawPrimitive(element.PE_FrameGroupBox, option),
          lambda: painter.drawControl(
              QStyle.ControlElement.CE_PushButton, option),
          lambda: painter.drawItemPixmap(option.rect, 0, QPixmap(4, 4)),
          lambda: painter.drawItemText(
              option.rect, 0, QPalette(), True, 'a'))
      self.assertIsNone(painter.style())
    bare.end()
    button = QPushButton('a')
    self.assertTrue(whole.begin(image, button))
    whole.drawPrimitive(element.PE_FrameGroupBox, option)
    whole.end()
    with self.assertRaises(RuntimeError):
      whole.drawPrimitive(element.PE_FrameGroupBox, option)

  def test_the_svg_side_of_it(self) -> None:
    """A generator and a renderer are handed such a painter too."""
    part, idle = self._part('QtSvg'), QPainter()
    with self.assertRaises(RuntimeError):
      part.QSvgGenerator().initPainter(idle)
    renderer = part.QSvgRenderer()
    with self.assertRaises(RuntimeError):
      renderer.render(idle)
    renderer.load(b'<svg xmlns="http://www.w3.org/2000/svg" width="9" '
                  b'height="9"><rect width="9" height="9"/></svg>')
    image = QImage(9, 9, QImage.Format.Format_ARGB32)
    image.fill(Qt.GlobalColor.white)
    with QPainter(image) as painter:
      renderer.render(painter)
    self.assertEqual(image.pixel(4, 4), 0xff000000)

  def test_an_event_for_nobody(self) -> None:
    """Each of the three applications answers that it is dealt with."""
    event = QEvent(QEvent.Type.User)
    self.assertTrue(QGuiApplication.notify(self.app, None, event))
    self.assertTrue(QApplication.notify(self.app, None, event))

  def test_a_dock_in_no_main_window(self) -> None:
    """It has no areas to go to, and is in none."""
    areas, dock = Qt.DockWidgetArea, QDockWidget('a')
    with self.assertRaises(RuntimeError):
      dock.setDockLocation(areas.LeftDockWidgetArea)
    self.assertIs(dock.dockLocation(), areas.NoDockWidgetArea)
    held = QWidget()
    inside = QDockWidget('b', held)
    self.assertIs(inside.dockLocation(), areas.NoDockWidgetArea)
    window = QMainWindow()
    window.addDockWidget(areas.LeftDockWidgetArea, dock)
    dock.setDockLocation(areas.RightDockWidgetArea)
    self.assertIs(dock.dockLocation(), areas.RightDockWidgetArea)
    dock.setDockLocation(areas.NoDockWidgetArea)
    self.assertTrue(dock.isFloating())

  def test_a_combo_box_with_no_item(self) -> None:
    """Shown before it has any, where the delegate draws its label."""
    modes = QComboBox.LabelDrawingMode

    class Combo(QComboBox):
      """Writes what Qt asks of it."""

      def sizeHint(self) -> QSize:
        """Has Qt's run."""
        return super().sizeHint()

      def paintEvent(self, event: Any) -> None:
        """Has Qt's run."""
        super().paintEvent(event)

    for kind in (QComboBox, Combo):
      with self.subTest(kind.__name__):
        box = kind()
        box.setLabelDrawingMode(modes.UseDelegate)
        self.assertTrue(box.sizeHint().isValid())
        self.assertTrue(box.minimumSizeHint().isValid())
        box.show()
        self.app.processEvents()
        box.grab()
        box.addItems(['one', 'two'])
        box.setCurrentIndex(1)
        box.grab()
        box.setCurrentIndex(-1)
        box.grab()
        self.assertIs(box.labelDrawingMode(), modes.UseDelegate)
        self.assertTrue(box.updatesEnabled())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Wrong objects and memory  # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_parent_that_is_no_widget(self) -> None:
    """Qt removed the widget as it removed the object, and read on."""
    widget, thing, above = QWidget(), QObject(), QPushButton()
    with self.assertRaises(TypeError):
      widget.setParent(thing)  # type: ignore
    self.assertIsNone(widget.parent())
    widget.setParent(above)
    self.assertIs(widget.parent(), above)
    widget.setParent(None)
    self.assertIsNone(widget.parent())
    thing.setParent(above)
    self.assertIs(thing.parent(), above)

  def test_a_stack_in_a_stack(self) -> None:
    """Qt removed the layout as it was being made."""
    outer = QStackedLayout()
    with self.assertRaises(ValueError):
      QStackedLayout(outer)
    self.assertEqual(outer.count(), 0)
    box = QVBoxLayout()
    self.assertIs(QStackedLayout(box).parent(), box)

  def test_a_layout_item_in_no_widget(self) -> None:
    """Qt told the widget it is in of its size, and there was none."""
    above, below = QGraphicsWidget(), QGraphicsWidget()
    with self.assertRaises(ValueError):
      below.setParentLayoutItem(above)
    self.assertIsNone(below.parentLayoutItem())
    below.setParentItem(above)
    with self.assertRaises(ValueError):
      #  It asks 'above' for its layout as both go, once that has none.
      below.setParentLayoutItem(above)
    below.resize(5, 5)
    below.updateGeometry()
    self.assertIs(below.parentItem(), above)
    layout, other = QGraphicsLinearLayout(), QGraphicsWidget()
    with self.assertRaises(TypeError):
      layout.addChildLayoutItem(None)  # type: ignore
    layout.addItem(other)
    self.assertIs(other.parentLayoutItem(), layout)

  def test_a_bitmap_of_nothing(self) -> None:
    """Qt read it where two share it."""
    first = QBitmap()
    second, third = QBitmap(first), QPixmap(first)
    second.detach()
    third.detach()
    self.assertTrue(second.isNull() and third.isNull())
    for pixmap in (second, third):
      self.assertFalse(QPainter(pixmap).isActive())
      self.assertFalse(QPainter().begin(pixmap))
    for style in (QCommonStyle(), QProxyStyle()):  # type: Any
      self.assertTrue(style.generatedIconPixmap(
          QIcon.Mode.Selected, first, QStyleOption()).isNull())
    whole = QPixmap(4, 4)
    whole.detach()
    self.assertTrue(QPainter(whole).isActive())

  def test_items_with_nothing_in_them(self) -> None:
    """A text item with no text, a proxy with no widget."""
    given = self._runs('''
from cutienator.QtCore import QEvent, Qt, QCoreApplication
from cutienator.QtGui import QInputMethodEvent
from cutienator.QtWidgets import (
    QApplication, QGraphicsProxyWidget, QGraphicsScene,
    QGraphicsSceneMouseEvent, QGraphicsTextItem)
app = QApplication([])
scene, text, proxy = (
    QGraphicsScene(), QGraphicsTextItem(), QGraphicsProxyWidget())
print(text.boundingRect().isNull())
scene.addItem(text)
scene.addItem(proxy)
for kind in (QEvent.Type.GraphicsSceneMousePress,
             QEvent.Type.GraphicsSceneMouseRelease,
             QEvent.Type.GraphicsSceneMouseDoubleClick):
  scene.sendEvent(text, QGraphicsSceneMouseEvent(kind))
proxy.inputMethodEvent(QInputMethodEvent())
print('there')
''')
    self.assertEqual(given.split('\n')[:2], ['True', 'there'])

  def test_a_cursor_in_no_document(self) -> None:
    """A block of none, and an image for a cursor in none."""
    with self.assertRaises(ValueError):
      QTextCursor(QTextBlock())
    document = QTextDocument('abc\ndef')
    second = document.begin().next()
    self.assertEqual(QTextCursor(second).position(), 4)
    image = QImage(4, 4, QImage.Format.Format_ARGB32)
    QTextCursor().insertImage(image)
    QTextCursor().insertImage(image, 'a')
    cursor = QTextCursor(document)
    cursor.insertImage(image, 'a')
    self.assertEqual(cursor.position(), 1)

  def test_numbers_that_are_no_address(self) -> None:
    """'QPolygon(4, 4)' read four points at the address 4."""
    polygon = QPolygon()
    self._refused(
        ValueError,
        lambda: QPolygon(4, 4),
        lambda: QPolygon(1, None),
        lambda: QPolygon(-1, 70000),
        lambda: QPolygon(2, [1, 2, 3]),
        lambda: polygon.setPoints(2, 9),
        lambda: polygon.putPoints(0, 2, 9))
    self.assertEqual(QPolygon(2, [1, 2, 3, 4])[1].y(), 4)
    run = QGlyphRun()
    self._refused(
        ValueError,
        lambda: run.setRawData([1, 2, 3], QPointF(1, 1), 3),
        lambda: run.setRawData(None, None, 3),
        lambda: run.setRawData(9, QPointF(1, 1), 1),
        lambda: run.setRawData(None, None, -1))
    run.setRawData([7], QPointF(3, 4), 1)
    self.assertEqual(run.positions()[0], QPointF(3, 4))

  def test_a_standard_item_model_answers_as_before(self) -> None:
    """A model of Qt that looks itself goes on doing so."""
    model, item = QStandardItemModel(), QStandardItem('a')
    model.appendRow(item)
    wrong = QStandardItemModel(1, 1).index(0, 0)
    self.assertIsNone(model.itemFromIndex(wrong))
    self.assertIs(model.itemFromIndex(model.index(0, 0)), item)
