"""
TestWidgetsQtMade asks widgets Qt itself made how large they want to be, what
a text is worth and how a row is drawn, and holds that against what Qt does
with it. By hand: Charon asks the widgets of a program alone, and for those
Python goes another way.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import tempfile
from typing import Any, Callable, List

from cutienator.QtCore import QBuffer, QByteArray, QDataStream, QDateTime
from cutienator.QtCore import QEvent, QIODevice, QItemSelectionModel, QLocale
from cutienator.QtCore import QPoint, QPointF, QRect, QSize
from cutienator.QtCore import QStringList, Qt, QTimer, QUrl
from cutienator.QtGui import QAction, QColor, QContextMenuEvent, QImage
from cutienator.QtGui import QKeyEvent, QPainter
from cutienator.QtGui import QStandardItem, QStandardItemModel, QValidator
from cutienator.QtWidgets import QAbstractSpinBox, QApplication, QDial
from cutienator.QtWidgets import QDialog, QFontComboBox, QHeaderView
from cutienator.QtWidgets import QInputDialog, QLineEdit, QListWidget
from cutienator.QtWidgets import QMdiArea, QMenu, QProgressDialog
from cutienator.QtWidgets import QSizeGrip, QSizePolicy, QStyleOptionViewItem
from cutienator.QtWidgets import QTableWidget, QTreeView, QTreeWidgetItem
from cutienator.QtWidgets import QWidget, QWidgetItem

from tests.called_by_name import CalledByName

STATE = QValidator.State
#  The classes that say themselves how large they want to be, and what one is
#  told so that it is wider.
SIZED = (
    ('QAbstractSpinBox', None), ('QDateTimeEdit', None),
    ('QCalendarWidget', None), ('QCheckBox', 'setText'),
    ('QComboBox', 'addItem'), ('QFontComboBox', None),
    ('QGroupBox', 'setTitle'), ('QLineEdit', None), ('QMdiArea', None),
    ('QProgressBar', None), ('QPushButton', 'setText'),
    ('QRadioButton', 'setText'), ('QSlider', None),
    ('QToolButton', 'setText'), ('QAbstractScrollArea', None),
    ('QScrollArea', None), ('QScrollBar', None), ('QMenu', 'addAction'))
TREE = b"""<ui version="4.0"><class>Form</class>
<widget class="QTreeWidget" name="Form"><column><property name="text">
<string>one</string></property></column><item><property name="text">
<string>hay</string></property></item></widget></ui>"""


def rowsOf(count: int) -> QStandardItemModel:
  """Gives a model of rows, the first with two of its own."""
  model = QStandardItemModel()
  for at in range(count):
    item = QStandardItem('row %d' % at)
    if not at:
      item.appendRow(QStandardItem('inner 0'))
      item.appendRow(QStandardItem('inner 1'))
    model.appendRow(item)
  return model


class Stepping(QAbstractSpinBox):
  """A box of a program that can be stepped up, and notes it."""

  def __init__(self) -> None:
    """It has noted nothing."""
    super().__init__()
    self.steps = []  # type: List[Any]

  def stepEnabled(self) -> QAbstractSpinBox.StepEnabled:
    """Upwards alone."""
    return QAbstractSpinBox.StepEnabledFlag.StepUpEnabled

  def stepBy(self, steps: int) -> None:
    """Notes it."""
    self.steps.append(steps)

  def contextMenuEvent(self, event: QContextMenuEvent) -> None:
    """Notes it, and has Qt open the menu."""
    self.steps.append('menu')
    super().contextMenuEvent(event)


class TestWidgetsQtMade(CalledByName):
  """The widgets, the items and the dialogs Qt makes."""

  def sized(self, one: QWidget) -> None:
    """Asserts that a widget is as large as it says, where Qt asks it."""
    if one.isWindow():
      one.setWindowFlags(Qt.WindowType.Widget)
    one.show()
    preferred = QSizePolicy.Policy.Preferred
    one.setSizePolicy(QSizePolicy(preferred, preferred))
    one.setAttribute(Qt.WidgetAttribute.WA_LayoutUsesWidgetRect)
    hint, least = one.sizeHint(), one.minimumSizeHint()
    if hint.isValid():
      one.adjustSize()
      self.assertEqual(one.size(), hint)
    item = QWidgetItem(one)
    self.assertEqual(item.sizeHint(), hint.expandedTo(least).expandedTo(
        one.minimumSize()))
    #  A size the program fixed comes before the one the class wants.
    wanted = QSize(one.minimumWidth() or least.width(),
                   one.minimumHeight() or least.height())
    self.assertEqual(item.minimumSize(), wanted.expandedTo(QSize(0, 0)))

  def test_sizes(self) -> None:
    """Qt gives each the size it asks for, and more for a longer word."""
    for name, wider in SIZED:
      with self.subTest(name=name):
        window = QWidget()
        one = self.made(name, window)
        self.sized(one)
        if wider is not None:
          other = self.made(name, window)
          getattr(one, wider)('hay')
          getattr(other, wider)('a needle in all of the hay')
          ask = 'minimumSizeHint' if name == 'QGroupBox' else 'sizeHint'
          self.assertGreater(
              getattr(other, ask)().width(), getattr(one, ask)().width())
          self.sized(other)

  def test_sizes_of_others(self) -> None:
    """Of what Qt makes for itself: a corner to pull at, a menu."""
    window = QDialog()
    window.setSizeGripEnabled(True)
    grip = window.findChildren(QSizeGrip)[0]
    self.assertTrue(grip.sizeHint().isValid())
    self.sized(grip)
    line = QLineEdit('hay')
    menu = line.createStandardContextMenu()
    menu.ensurePolished()
    before = menu.sizeHint()
    self.assertEqual(menu.columnCount(), 1)
    menu.addAction('a needle in all of the hay, and a word more than that')
    self.assertGreater(menu.sizeHint().width(), before.width())
    self.assertGreater(menu.sizeHint().height(), before.height())
    for action in menu.actions():
      self.assertTrue(QRect(QPoint(0, 0), menu.sizeHint()).contains(
          menu.actionGeometry(action)))

  def test_sizes_handed_on(self) -> None:
    """A class of a program is asked, and hands it on."""
    for base, *args in ((QFontComboBox,), (QMdiArea,), (QMenu,),
                        (QProgressDialog, 'hay', 'stop', 0, 9),
                        (QInputDialog,), (QSizeGrip, None)):
      with self.subTest(base=base.__name__):
        sizes = []
        own = self.handingOn(base, 'sizeHint', 'minimumSizeHint')
        for kind in (base, own):
          window = QWidget()
          if base is QSizeGrip:
            one = kind(window)
          else:
            one = kind(*args)
            one.setParent(window)
          self.sized(one)
          sizes.append((one.sizeHint(), one.minimumSizeHint(), one.size()))
        self.assertEqual(sizes[0], sizes[1])
        self.assertEqual({*own.taken}, {'sizeHint', 'minimumSizeHint'})

  def test_dialog_of_a_question(self) -> None:
    """The dialog Qt makes for a question of one line."""
    sizes = []

    def look() -> None:
      """Asks the dialog that is open, and ends it."""
      one = QApplication.activeModalWidget()
      sizes.append((one.size(), one.sizeHint(), one.minimumSizeHint()))
      one.accept()

    for word in ('hay', 'a needle in all of the hay, and yet more ' * 2):
      QTimer.singleShot(0, look)
      self.assertEqual(
          QInputDialog.getText(None, 'Ask', word), ('', True))
    for size, hint, least in sizes:
      self.assertTrue(least.isValid())
      self.assertEqual(hint.expandedTo(least), hint)
      self.assertEqual(size.expandedTo(least), size)
    self.assertGreater(sizes[1][1].width(), sizes[0][1].width())
    self.assertGreater(sizes[1][2].width(), sizes[0][2].width())

  def test_numbers(self) -> None:
    """What a box takes for a number, and how it writes one."""
    one = self.made('QSpinBox')
    one.setLocale(QLocale(QLocale.Language.C))
    one.setRange(0, 5000)
    self.assertEqual(one.validate('77', 2), (STATE.Acceptable, '77', 2))
    self.assertEqual(one.validate('x7', 1)[0], STATE.Invalid)
    self.assertEqual(one.validate('7000', 1)[0], STATE.Invalid)
    self.assertEqual(one.textFromValue(1234), '1234')
    self.assertEqual(one.fixup('1,234'), '1234')
    one.setGroupSeparatorShown(True)
    self.assertEqual(one.textFromValue(1234), '1,234')
    self.assertEqual(one.fixup('1,234'), '1,234')
    two = self.made('QDoubleSpinBox')
    two.setLocale(QLocale(QLocale.Language.C))
    two.setDecimals(3)
    self.assertEqual(two.validate('7.25', 1), (STATE.Acceptable, '7.25', 1))
    self.assertEqual(two.validate('7.2.5', 1)[0], STATE.Invalid)
    self.assertEqual(two.textFromValue(2.5), '2.500')
    self.assertEqual(two.fixup('1,234.5'), '1234.5')
    #  The class both are built on takes everything, and mends nothing.
    three = self.made('QAbstractSpinBox')
    self.assertEqual(three.validate('x', 1), (STATE.Acceptable, 'x', 1))
    self.assertEqual(three.fixup('1,234'), '1,234')

  def test_dates(self) -> None:
    """What is a date, and how it is written."""
    one = self.made('QDateTimeEdit')
    one.setLocale(QLocale(QLocale.Language.C))
    one.setDisplayFormat('yyyy-MM-dd hh:mm')
    when = QDateTime.fromString('2024-02-29 13:45', 'yyyy-MM-dd hh:mm')
    self.assertEqual(one.textFromDateTime(when), '2024-02-29 13:45')
    self.assertEqual(
        one.validate('2024-02-29 13:45', 3)[0], STATE.Acceptable)
    self.assertEqual(one.validate('needle', 3)[0], STATE.Invalid)
    self.assertEqual(one.fixup('2024-02-29 13:45'), '2024-02-29 13:45')
    #  A number that is short gets its nought, a day there is not the next
    #  before it.
    self.assertEqual(one.validate('2024-02-29 13:4', 3)[0],
                     STATE.Intermediate)
    self.assertEqual(one.fixup('2024-02-29 13:4'), '2024-02-29 13:04')
    self.assertEqual(one.fixup('2024-02-31 13:45'), '2024-02-29 13:45')

  def test_menu_of_a_box(self) -> None:
    """The one that opens over a box steps it up."""
    seen = []

    def choose() -> None:
      """Takes the line that says so, with the keys."""
      menu = QApplication.activePopupWidget()
      for action in menu.actions():
        if action.text().replace('&', '') == 'Step up':
          menu.setActiveAction(action)
          seen.append(menu.activeAction() is action)
      for kind in (QEvent.Type.KeyPress, QEvent.Type.KeyRelease):
        self.app.sendEvent(menu, QKeyEvent(
            kind, Qt.Key.Key_Return.value,
            Qt.KeyboardModifier.NoModifier))
      menu.close()

    one, other = self.made('QSpinBox'), Stepping()
    for box in (one, other):
      with self.subTest(kind=type(box).__name__):
        box.show()
        event = QContextMenuEvent(
            QContextMenuEvent.Reason.Keyboard, QPoint(5, 5))
        event.ignore()
        QTimer.singleShot(0, choose)
        if box is one:
          QAbstractSpinBox.contextMenuEvent(box, event)
        else:
          self.app.sendEvent(box, event)
        self.assertTrue(event.isAccepted())
        box.close()
    self.assertEqual(seen, [True, True])
    self.assertEqual(one.value(), 1)
    self.assertEqual(other.steps, ['menu', 1])

  def test_files_in_a_text(self) -> None:
    """What a text shows out of files: only the browser reads any."""
    with tempfile.TemporaryDirectory() as folder:
      path = os.path.join(folder, 'a.txt')
      with open(path, 'wb') as file:
        file.write(b'needle')
      url = QUrl.fromLocalFile(path)
      one = self.made('QTextBrowser')
      self.assertEqual(
          bytes(one.loadResource(1, url).toByteArray()), b'needle')
      self.assertFalse(one.loadResource(
          1, QUrl.fromLocalFile(path + 'x')).isValid())
      for name in ('QTextEdit', 'QPlainTextEdit'):
        self.assertFalse(self.made(name).loadResource(1, url).isValid())

  def test_painted(self) -> None:
    """A dial and a group draw themselves as Qt has them do."""

    def dial() -> QDial:
      """Gives one that stands in the middle."""
      one = self.made('QDial')
      one.setValue(50)
      one.setNotchesVisible(True)
      return one

    def group() -> QWidget:
      """Gives one with a title."""
      one = self.made('QGroupBox')
      one.setTitle('needle')
      one.resize(90, 60)
      return one

    for make in (dial, group):
      with self.subTest(make=make.__name__):
        self.assertByName(make, ('paintEvent',), lambda one: one.size())
        plain = QWidget()
        plain.resize(make().size())
        self.assertFalse(
            make().grab().toImage() == plain.grab().toImage())

  def test_rows_of_a_tree(self) -> None:
    """Each is drawn by itself, and the branches before it."""
    model, looks = rowsOf(3), []
    for one in (QTreeView(), self.made('QTreeView')):
      one.setModel(model)
      one.resize(160, 120)
      one.expandAll()
      one.show()
      self.app.processEvents()
      index = model.index(1, 0, model.index(0, 0))
      option = QStyleOptionViewItem()
      option.initFrom(one)
      option.rect = QRect(0, 0, 160, one.visualRect(index).height())
      option.showDecorationSelected = True
      for draw in (
          lambda pen, view=one: view.drawRow(pen, option, index),
          lambda pen, view=one: view.drawBranches(
              pen, QRect(0, 0, 40, 20), index)):
        looks.append(self.drawn(draw))
      one.close()
    blank = self.drawn(lambda pen: None)
    self.assertFalse(looks[0] == blank)
    self.assertFalse(looks[1] == blank)
    self.assertTrue(looks[2] == looks[0], 'the row looks otherwise')
    self.assertTrue(looks[3] == looks[1], 'the branches look otherwise')

  @staticmethod
  def drawn(draw: Callable[[QPainter], None]) -> QImage:
    """Gives a picture of what something draws."""
    out = QImage(160, 40, QImage.Format.Format_RGB32)
    out.fill(QColor('white'))
    painter = QPainter(out)
    draw(painter)
    painter.end()
    return out

  def test_columns(self) -> None:
    """A view of columns makes one more for what lies inside a row."""
    one, model = self.made('QColumnView'), rowsOf(3)
    one.setModel(model)
    index = model.index(0, 0)
    column = one.createColumn(index)
    self.assertEqual(column.rootIndex(), index)
    self.assertIs(column.model(), model)

  def test_heads_and_tabs(self) -> None:
    """How much room the words over a column and on a tab want."""
    table = self.made('QTableWidget')
    table.setColumnCount(2)
    words = ['hay', 'a needle in all of the hay']
    table.setHorizontalHeaderLabels(QStringList(words))
    header = table.horizontalHeader()
    sizes = [header.sectionSizeFromContents(at) for at in range(2)]
    self.assertGreater(sizes[1].width(), sizes[0].width())
    self.assertEqual(sizes[1].height(), sizes[0].height())
    self.assertEqual(header.sectionSizeHint(1), sizes[1].width())
    book = self.made('QTabWidget')
    for word in words:
      book.addTab(QWidget(), word)
    bar = book.tabBar()
    bar.setElideMode(Qt.TextElideMode.ElideNone)
    for at in range(2):
      self.assertEqual(bar.minimumTabSizeHint(at), bar.tabSizeHint(at))
    bar.setElideMode(Qt.TextElideMode.ElideRight)
    self.assertLess(
        bar.minimumTabSizeHint(1).width(), bar.tabSizeHint(1).width())
    self.assertIsInstance(header, QHeaderView)

  def test_items(self) -> None:
    """An item Qt made is written into a stream, and read from it."""
    buffer = QBuffer()
    buffer.setData(QByteArray(TREE))
    buffer.open(QIODevice.OpenModeFlag.ReadOnly)
    tree = self.loader.load(buffer, None)
    rows, table = QListWidget(), QTableWidget(1, 1)
    rows.addItem('hay')
    table.model().setData(table.model().index(0, 0), 'hay')
    for item, more in ((tree.topLevelItem(0), (0,)), (rows.item(0), ()),
                       (table.item(0, 0), ())):
      with self.subTest(kind=type(item).__name__):
        self.assertFalse(item.uglySide.isOurs())
        self.assertEqual(item.text(*more), 'hay')
        kept = QByteArray()
        stream = QDataStream(kept, QIODevice.OpenModeFlag.WriteOnly)
        item.write(stream)
        item.setText(*more, 'needle')
        self.assertEqual(item.text(*more), 'needle')
        item.read(QDataStream(kept))
        self.assertEqual(item.text(*more), 'hay')

  def test_what_comes_from_outside(self) -> None:
    """A pen, which a plain widget leaves to the mouse, and a word of the
    system, of which it takes none."""
    self.assertByName(lambda: self.made('QWidget'), ('tabletEvent',),
                      lambda one: one.isVisible())
    one, held = self.made('QWidget'), []  # type: Any
    event = self.events(QPointF(5.0, 5.0), held)['tabletEvent'][0]()
    self.assertTrue(event.isAccepted())
    one.tabletEvent(event)
    self.assertFalse(event.isAccepted())
    self.assertEqual(one.nativeEvent(QByteArray(b'hay'), None), (False, 0))

  def test_found_among_the_children(self) -> None:
    """An action Qt made is one, whoever asks for it first."""
    menu = QMenu('hay')
    menu.addAction('needle')
    one = menu.children()[-1]
    self.assertIs(type(one), QAction)
    self.assertEqual(one.text(), 'needle')
    self.assertIn('needle', [
        each.text() for each in menu.findChildren(QAction)])

  def test_chosen_in_a_tree(self) -> None:
    """A tree takes another list of what is chosen in it."""
    one = self.made('QTreeWidget')
    chosen = QItemSelectionModel(one.model())
    one.setSelectionModel(chosen)
    self.assertIs(one.selectionModel(), chosen)
    one.addTopLevelItem(QTreeWidgetItem(['hay']))
    chosen.setCurrentIndex(
        one.model().index(0, 0), chosen.SelectionFlag.Select)
    self.assertEqual(one.currentItem().text(0), 'hay')
