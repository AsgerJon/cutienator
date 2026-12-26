"""
TestEventsHandedOn has a program's class take every event and every question
Qt asks of a widget, and hand it on to Qt: it has to do and to look as Qt's
own class does, after each of the same presses, keys and drops. By hand.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, Callable, Dict, List, Set, Tuple

from worktoy.work_test import BaseTest

from cutienator.QtCore import QDate, QEvent, QItemSelection, QMimeData
from cutienator.QtCore import QModelIndex, QPoint, QPointF, QRect, QSize
from cutienator.QtCore import QStringList, QStringListModel, Qt
from cutienator.QtGui import QDragEnterEvent
from cutienator.QtGui import QDragLeaveEvent, QDragMoveEvent, QDropEvent
from cutienator.QtGui import QEnterEvent, QFocusEvent, QFont, QHoverEvent
from cutienator.QtGui import QInputMethodEvent, QKeyEvent, QMouseEvent
from cutienator.QtGui import QPaintEvent, QPainter, QRegion, QResizeEvent
from cutienator.QtGui import QStandardItem, QStandardItemModel, QWheelEvent
from cutienator.QtWidgets import QAbstractItemView, QAbstractScrollArea
from cutienator.QtWidgets import QApplication, QCalendarWidget, QCheckBox
from cutienator.QtWidgets import QComboBox, QDateEdit, QDial, QDockWidget
from cutienator.QtWidgets import QDoubleSpinBox, QFrame, QGraphicsScene
from cutienator.QtWidgets import QGraphicsView, QGroupBox, QHeaderView
from cutienator.QtWidgets import QKeySequenceEdit, QLCDNumber, QLabel
from cutienator.QtWidgets import QLineEdit, QListView, QListWidget
from cutienator.QtWidgets import QPlainTextEdit, QProgressBar, QPushButton
from cutienator.QtWidgets import QRadioButton, QScrollArea, QScrollBar
from cutienator.QtWidgets import QSlider, QSpinBox, QSplitter, QStackedWidget
from cutienator.QtWidgets import QStatusBar, QStyle, QStyleOptionViewItem
from cutienator.QtWidgets import QTabBar, QTabWidget, QTableView
from cutienator.QtWidgets import QTableWidget, QTableWidgetItem, QTextBrowser
from cutienator.QtWidgets import QTextEdit, QToolBox, QToolButton, QTreeView
from cutienator.QtWidgets import QTreeWidget, QTreeWidgetItem, QWidget

#  What a program may write itself in a widget; a class is asked which it
#  has. In some a name is that of a signal, which nobody writes.
TAKEN = (
    'event', 'eventFilter', 'mousePressEvent', 'mouseReleaseEvent',
    'mouseMoveEvent', 'mouseDoubleClickEvent', 'wheelEvent',
    'keyPressEvent', 'keyReleaseEvent', 'focusInEvent', 'focusOutEvent',
    'enterEvent', 'leaveEvent', 'paintEvent', 'moveEvent', 'resizeEvent',
    'closeEvent', 'contextMenuEvent', 'dragEnterEvent', 'dragMoveEvent',
    'dragLeaveEvent', 'dropEvent', 'showEvent', 'hideEvent', 'changeEvent',
    'inputMethodEvent', 'inputMethodQuery', 'timerEvent', 'childEvent',
    'focusNextPrevChild', 'sizeHint', 'minimumSizeHint', 'viewportEvent',
    'viewportSizeHint', 'scrollContentsBy', 'visualRect', 'scrollTo',
    'indexAt', 'moveCursor', 'horizontalOffset', 'verticalOffset',
    'isIndexHidden', 'setSelection', 'visualRegionForSelection',
    'selectedIndexes', 'updateGeometries', 'sizeHintForRow',
    'sizeHintForColumn', 'dataChanged', 'rowsInserted',
    'rowsAboutToBeRemoved', 'selectionChanged', 'currentChanged',
    'doItemsLayout', 'reset', 'setRootIndex', 'setModel',
    'setSelectionModel', 'selectAll', 'keyboardSearch',
    'initViewItemOption', 'selectionCommand', 'updateEditorData',
    'updateEditorGeometries', 'verticalScrollbarAction',
    'horizontalScrollbarAction', 'verticalScrollbarValueChanged',
    'horizontalScrollbarValueChanged', 'edit', 'closeEditor', 'commitData',
    'drawRow', 'drawBranches', 'drawBackground', 'drawForeground',
    'paintSection', 'sectionSizeFromContents', 'loadResource',
    'createMimeDataFromSelection', 'canInsertFromMimeData',
    'insertFromMimeData', 'doSetTextCursor', 'hitButton', 'checkStateSet',
    'nextCheckState', 'sliderChange', 'stepBy', 'validate',
    'textFromValue', 'valueFromText', 'fixup', 'stepEnabled', 'tabSizeHint',
    'minimumTabSizeHint', 'tabInserted', 'tabRemoved', 'tabLayoutChange',
    'showPopup', 'hidePopup', 'text', 'hasHeightForWidth',
    'heightForWidth', 'setVisible')
#  What is private in C++ no program writes.
PRIVATE = {name: ('setModel',) for name in (
    'QListWidget', 'QTreeWidget', 'QTableWidget')}
ROWS = ['%s %d' % (word, at) for at in range(12)
        for word in ('apple', 'pear')]


def handingOn(base: type) -> type:
  """Gives a class built on one of Qt's that takes all it can, notes the name
  and hands it on."""

  def write(name: str) -> Callable:
    """Gives the function for a name."""

    def own(self, *args: Any) -> Any:
      """Notes the call, and hands it on."""
      own.taken.add(name)
      return getattr(super(made, self), name)(*args)

    own.__name__, own.taken = name, taken
    return own

  taken = set()  # type: Set[str]
  signals = {name for each in base.__mro__
             for name in vars(each).get('__qt_signals__', ())}
  signals.update(PRIVATE.get(base.__name__, ()))
  space = {name: write(name) for name in TAKEN
           if hasattr(base, name) and name not in signals}
  space.update({'__module__': __name__, 'taken': taken,
                '__qualname__': 'Own%s' % base.__name__})
  made = type(base)('Own%s' % base.__name__, (base,), space)
  return made


def modelOf(columns: int) -> QStandardItemModel:
  """Gives a model of rows, the first with some of its own."""
  model = QStandardItemModel()
  for row, word in enumerate(ROWS):
    items = [QStandardItem('%s, %d' % (word, at)) for at in range(columns)]
    if not row:
      for at in range(3):
        items[0].appendRow([QStandardItem('inner %d' % at)
                            for _ in range(columns)])
    model.appendRow(items)
  model.setHorizontalHeaderLabels(QStringList(
      ['column %d' % at for at in range(columns)]))
  return model


class Plain(QAbstractItemView):
  """A view of a program, built on none of Qt's own: one row below the
  other, each as high as Qt says it wants to be."""

  def high(self) -> int:
    """Gives how high a row is."""
    return max(self.sizeHintForRow(0), 1)

  def visualRect(self, index: QModelIndex) -> QRect:
    """Where a row is."""
    if not index.isValid():
      return QRect()
    return QRect(0, index.row() * self.high() - self.verticalOffset(),
                 self.viewport().width(), self.high())

  def scrollTo(self, index: QModelIndex,
               hint: Any = QAbstractItemView.ScrollHint.EnsureVisible
               ) -> None:
    """Has a row come into sight."""
    self.verticalScrollBar().setValue(index.row() * self.high())

  def indexAt(self, point: QPoint) -> QModelIndex:
    """Which row is there."""
    row = (point.y() + self.verticalOffset()) // self.high()
    return self.model().index(row, 0, self.rootIndex())

  def moveCursor(self, action: Any, held: Any) -> QModelIndex:
    """One up or down, or to an end."""
    names, last = QAbstractItemView.CursorAction, len(ROWS) - 1
    row = self.currentIndex().row()
    row = {names.MoveUp: row - 1, names.MoveDown: row + 1,
           names.MoveHome: 0, names.MoveEnd: last}.get(action, row)
    return self.model().index(min(max(row, 0), last), 0, self.rootIndex())

  def horizontalOffset(self) -> int:
    """It does not move to the side."""
    return 0

  def verticalOffset(self) -> int:
    """How far it is moved up."""
    return self.verticalScrollBar().value()

  def isIndexHidden(self, index: QModelIndex) -> bool:
    """None is."""
    return False

  def setSelection(self, box: QRect, how: Any) -> None:
    """Chooses the rows a box touches."""
    first, last = (self.indexAt(each) for each in (
        box.topLeft(), box.bottomLeft()))
    self.selectionModel().select(QItemSelection(first, last), how)

  def visualRegionForSelection(self, chosen: QItemSelection) -> QRegion:
    """Where the chosen ones are."""
    out = QRegion()
    for index in chosen.indexes():
      out = out.united(self.visualRect(index))
    return out

  def paintEvent(self, event: QPaintEvent) -> None:
    """Has the delegate paint each row."""
    painter = QPainter(self.viewport())
    for row in range(len(ROWS)):
      index = self.model().index(row, 0, self.rootIndex())
      option = QStyleOptionViewItem()
      self.initViewItemOption(option)
      option.rect = self.visualRect(index)
      if self.selectionModel().isSelected(index):
        option.state |= QStyle.StateFlag.State_Selected
      self.itemDelegateForIndex(index).paint(painter, option, index)
    painter.end()


def ofView(one: QAbstractItemView) -> List[Any]:
  """What a view stands at."""
  current = one.currentIndex()
  return [current.row(), current.column(), sorted(
      (each.row(), each.column(), each.parent().row())
      for each in one.selectionModel().selectedIndexes()),
          one.verticalScrollBar().value(), one.horizontalScrollBar().value()]


def ofText(one: Any) -> List[Any]:
  """What a text holds, and where its cursor is."""
  cursor = one.textCursor()
  return [one.toPlainText(), cursor.position(), cursor.anchor(),
          one.verticalScrollBar().value()]


def filled(one: Any, columns: int) -> None:
  """Gives a view a model."""
  one.held = modelOf(columns)
  one.setModel(one.held)
  if isinstance(one, Plain):
    #  A view built on none has to say itself how far it can be moved.
    one.verticalScrollBar().setRange(0, 200)


def withScene(one: QGraphicsView) -> None:
  """Gives a view a scene with two boxes that can be moved."""
  one.held = QGraphicsScene(0., 0., 400., 400.)
  for at in (0., 60.):
    item = one.held.addRect(at, at, 50., 50.)
    item.setFlag(item.GraphicsItemFlag.ItemIsMovable)
    item.setFlag(item.GraphicsItemFlag.ItemIsSelectable)
  one.setScene(one.held)


def ofScene(one: QGraphicsView) -> List[Any]:
  """Where the boxes are, and which are chosen."""
  return [(each.pos().x(), each.pos().y(), each.isSelected())
          for each in one.scene().items()]


#  A class of Qt, what makes one ready, and what it is asked.
CASES = (
    (QTreeView, lambda one: filled(one, 3), ofView),
    (Plain, lambda one: filled(one, 1), ofView),
    (QListView, lambda one: filled(one, 1), ofView),
    (QTableView, lambda one: filled(one, 3), ofView),
    (QTextEdit, lambda one: one.setPlainText('\n'.join(ROWS)), ofText),
    (QPlainTextEdit, lambda one: one.setPlainText('\n'.join(ROWS)), ofText),
    (QGraphicsView, withScene, ofScene),
    (QLineEdit, lambda one: one.setText('some words'), lambda one: [
        one.text(), one.cursorPosition(), one.selectedText()]),
    (QSpinBox, lambda one: one.setRange(0, 50), lambda one: [one.value()]),
    (QComboBox, lambda one: one.addItems(QStringList(ROWS)), lambda one: [
        one.currentIndex(), one.currentText()]),
    (QSlider, lambda one: one.setRange(0, 50), lambda one: [one.value()]),
    (QDial, lambda one: one.setRange(0, 50), lambda one: [one.value()]),
    (QScrollBar, lambda one: one.setRange(0, 50),
     lambda one: [one.value()]),
    (QPushButton, lambda one: (one.setText('push'), one.setCheckable(True)),
     lambda one: [one.isChecked(), one.isDown()]),
    (QCheckBox, lambda one: one.setText('check'),
     lambda one: [one.isChecked(), one.isDown()]),
    (QTabBar, lambda one: [one.addTab(each) for each in ROWS[:3]],
     lambda one: [one.currentIndex()]),
    (QGroupBox, lambda one: (one.setTitle('box'), one.setCheckable(True)),
     lambda one: [one.isChecked()]),
    (QLabel, lambda one: one.setText('words'), lambda one: [one.text()]),
    (QProgressBar, lambda one: one.setValue(40),
     lambda one: [one.value(), one.text()]),
    (QWidget, lambda one: None, lambda one: [one.isEnabled()]))



def withWidget(one: Any) -> None:
  """Gives one that holds another a label."""
  one.held = QLabel('held')
  one.setWidget(one.held)


def withPages(one: Any) -> None:
  """Gives one that holds several two labels."""
  one.held = [QLabel('first'), QLabel('second')]
  for at, each in enumerate(one.held):
    if isinstance(one, (QTabWidget, QToolBox)):
      one.addTab(each, str(at)) if isinstance(
          one, QTabWidget) else one.addItem(each, str(at))
    else:
      one.addWidget(each)


def withRows(one: Any) -> None:
  """Gives a widget that has its own model some rows."""
  if isinstance(one, QListWidget):
    one.addItems(QStringList(ROWS))
    return
  one.setColumnCount(2)
  if isinstance(one, QTreeWidget):
    one.held = [QTreeWidgetItem(QStringList([each, 'b'])) for each in ROWS]
    one.addTopLevelItems(one.held)
    return
  one.setRowCount(len(ROWS))
  one.held = [QTableWidgetItem(each) for each in ROWS]
  for row, each in enumerate(one.held):
    one.setItem(row, 0, each)


MORE = (
    (QListWidget, withRows, ofView), (QTreeWidget, withRows, ofView),
    (QTableWidget, withRows, ofView),
    (QTextBrowser, lambda one: one.setPlainText('\n'.join(ROWS)), ofText),
    (QScrollArea, withWidget, lambda one: [
        one.verticalScrollBar().value()]),
    (QTabWidget, withPages, lambda one: [one.currentIndex(), one.count()]),
    (QStackedWidget, withPages, lambda one: [one.currentIndex()]),
    (QSplitter, withPages, lambda one: [[*one.sizes()]]),
    (QToolBox, withPages, lambda one: [one.currentIndex()]),
    (QDoubleSpinBox, lambda one: one.setRange(0., 50.),
     lambda one: [one.value(), one.text()]),
    (QDateEdit, lambda one: one.setDate(QDate(2024, 2, 29)),
     lambda one: [one.date(), one.text()]),
    (QCalendarWidget, lambda one: one.setSelectedDate(QDate(2024, 2, 29)),
     lambda one: [one.selectedDate(), one.monthShown()]),
    (QRadioButton, lambda one: one.setText('radio'),
     lambda one: [one.isChecked()]),
    (QToolButton, lambda one: one.setText('tool'),
     lambda one: [one.isDown()]),
    (QLCDNumber, lambda one: one.display(12), lambda one: [one.value()]),
    (QKeySequenceEdit, lambda one: None, lambda one: [one.isEnabled()]),
    (QDockWidget, withWidget, lambda one: [one.isFloating()]),
    (QStatusBar, lambda one: one.showMessage('said'),
     lambda one: [one.currentMessage()]),
    (QFrame, lambda one: one.setFrameShape(QFrame.Shape.Box),
     lambda one: [one.frameWidth()]))

LEFT, NONE = Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton
PLAIN = Qt.KeyboardModifier.NoModifier
KIND = QEvent.Type


class TestEventsHandedOn(BaseTest):
  """The same steps on Qt's class and on one that hands all on."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application; a cursor that blinks looks otherwise
    each time."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])
    cls.app.setCursorFlashTime(0)

  def send(self, target: QWidget, event: QEvent) -> None:
    """Hands an event to a widget as Qt does."""
    self.app.sendEvent(target, event)

  def mouse(self, kind: QEvent.Type, x: float, y: float,
            held: Qt.MouseButton = LEFT) -> Callable:
    """Gives a step: one event of the mouse."""

    def step(one: QWidget, target: QWidget) -> None:
      """Sends it."""
      place = QPointF(x, y)
      self.send(target, QMouseEvent(
          kind, place, target.mapToGlobal(place),
          NONE if kind == KIND.MouseMove else LEFT, held, PLAIN))

    return step

  def key(self, key: Qt.Key, text: str = '',
          held: Qt.KeyboardModifier = PLAIN) -> Callable:
    """Gives a step: a key pressed and let go."""

    def step(one: QWidget, target: QWidget) -> None:
      """Sends both."""
      for kind in (KIND.KeyPress, KIND.KeyRelease):
        self.send(one, QKeyEvent(kind, key, held, text))

    return step

  def steps(self) -> List[Tuple[str, Callable]]:
    """Gives what is done to each, with a word for it."""
    data = QMimeData()
    data.setText('dropped')
    copy, place = Qt.DropAction.CopyAction, QPoint(30, 30)
    wheel = QPoint(0, -120)
    return [
        ('focus', lambda one, target: self.send(
            one, QFocusEvent(KIND.FocusIn))),
        ('enter', lambda one, target: self.send(target, QEnterEvent(
            QPointF(20., 20.), QPointF(20., 20.), QPointF(20., 20.)))),
        ('hover', lambda one, target: self.send(target, QHoverEvent(
            KIND.HoverMove, QPointF(20., 20.), QPointF(20., 20.),
            QPointF(10., 10.)))),
        ('press', self.mouse(KIND.MouseButtonPress, 20., 12.)),
        ('move', self.mouse(KIND.MouseMove, 28., 50.)),
        ('release', self.mouse(KIND.MouseButtonRelease, 28., 50., NONE)),
        ('double', self.mouse(KIND.MouseButtonDblClick, 40., 12.)),
        ('release it', self.mouse(
            KIND.MouseButtonRelease, 40., 12., NONE)),
        ('escape', self.key(Qt.Key.Key_Escape)),
        ('down', self.key(Qt.Key.Key_Down)),
        ('page', self.key(Qt.Key.Key_PageDown)),
        ('right', self.key(Qt.Key.Key_Right)),
        ('end', self.key(Qt.Key.Key_End)),
        ('letter', self.key(Qt.Key.Key_P, 'p')),
        ('digit', self.key(Qt.Key.Key_7, '7')),
        ('back', self.key(Qt.Key.Key_Backspace)),
        ('space', self.key(Qt.Key.Key_Space, ' ')),
        ('all', self.key(Qt.Key.Key_A, '',
                         Qt.KeyboardModifier.ControlModifier)),
        ('home', self.key(Qt.Key.Key_Home)),
        ('wheel', lambda one, target: self.send(target, QWheelEvent(
            QPointF(20., 20.), target.mapToGlobal(QPointF(20., 20.)),
            QPoint(), wheel, NONE, PLAIN, Qt.ScrollPhase.NoScrollPhase,
            False))),
        ('written', lambda one, target: self.send(
            one, self.written('ø'))),
        ('drag in', lambda one, target: self.send(target, QDragEnterEvent(
            place, copy, data, LEFT, PLAIN))),
        ('drag on', lambda one, target: self.send(target, QDragMoveEvent(
            place, copy, data, LEFT, PLAIN))),
        ('drag out', lambda one, target: self.send(
            target, QDragLeaveEvent())),
        ('drag in again', lambda one, target: self.send(
            target, QDragEnterEvent(place, copy, data, LEFT, PLAIN))),
        ('drop', lambda one, target: self.send(target, QDropEvent(
            QPointF(place), copy, data, LEFT, PLAIN))),
        ('font', lambda one, target: one.setFont(self.larger(one.font()))),
        ('size', lambda one, target: one.resize(210, 140)),
        ('grey', lambda one, target: one.setEnabled(False)),
        ('not grey', lambda one, target: one.setEnabled(True)),
        ('leave', lambda one, target: self.send(
            target, QEvent(KIND.Leave))),
        ('no focus', lambda one, target: self.send(
            one, QFocusEvent(KIND.FocusOut))),
        ('gone', lambda one, target: one.hide()),
        ('back again', lambda one, target: one.show())]

  @staticmethod
  def written(text: str) -> QInputMethodEvent:
    """Gives what an input method sends for a letter made of two keys."""
    event = QInputMethodEvent()
    event.setCommitString(text)
    return event

  @staticmethod
  def larger(font: QFont) -> QFont:
    """Gives the font with larger letters."""
    out = QFont(font)
    out.setPointSize(font.pointSize() + 3)
    return out

  def follow(self, make: type, ready: Callable, ask: Callable,
             steps: List[Tuple[str, Callable]]) -> List[Tuple[str, Any]]:
    """Makes one, does all the steps, and gives what it says and how it
    looks after each."""
    one, out = make(), []
    ready(one)
    one.resize(180, 120)
    one.setAcceptDrops(True)
    one.show()
    self.app.processEvents()
    target = one.viewport() if isinstance(one, QAbstractScrollArea) else one
    out.append(('start', ask(one), one.grab().toImage()))
    for word, step in steps:
      step(one, target)
      self.app.processEvents()
      out.append((word, ask(one), one.grab().toImage()))
    out.append(('hints', [one.sizeHint(), one.minimumSizeHint()], None))
    one.close()
    return out

  def test_as_qt_does(self) -> None:
    """Every class, every step."""
    self.compare(CASES)

  def test_more_as_qt_does(self) -> None:
    """Those built on them, and those that hold others."""
    self.compare(MORE)

  def compare(self, cases: Tuple) -> None:
    """Follows Qt's class and the one that hands on, and compares."""
    counts = dict()  # type: Dict[str, int]
    for base, ready, ask in cases:
      with self.subTest(base=base.__name__):
        own = handingOn(base)
        wanted = self.follow(base, ready, ask, self.steps())
        given = self.follow(own, ready, ask, self.steps())
        for (word, told, look), (_, said, seen) in zip(wanted, given):
          self.assertEqual(said, told, word)
          self.assertTrue(look == seen, 'it looks otherwise: %s' % word)
        counts[base.__name__] = len(own.taken)
        for name in ('event', 'keyPressEvent', 'showEvent', 'hideEvent',
                     'resizeEvent'):
          self.assertIn(name, own.taken)
    self.assertEqual(len(counts), len(cases))

  def test_a_view_of_qts(self) -> None:
    """What a view built on none of Qt's own is asked, by the ritual for
    one Qt made and by that for one of a program. Only what the class does
    not write: one of Qt has nothing of a program in it."""
    answers = []
    for isQts in (False, True):
      one = Plain()
      filled(one, 1)
      one.resize(180, 120)
      one.show()
      one.setSelectionMode(one.SelectionMode.ExtendedSelection)
      index = one.model().index(1, 0)
      if isQts:
        one.uglySide.__is_ours__ = False
      base = QAbstractItemView
      base.setCurrentIndex(one, index)
      place = QPointF(20., 3.)
      press, release = (QMouseEvent(
          kind, place, place, LEFT, held, PLAIN) for kind, held in (
              (KIND.MouseButtonPress, LEFT),
              (KIND.MouseButtonRelease, NONE)))
      told = [
          base.sizeHintForRow(one, 0), base.sizeHintForColumn(one, 0),
          base.viewportSizeHint(one).isValid(),
          base.inputMethodQuery(one, Qt.InputMethodQuery.ImEnabled).value(),
          [each.row() for each in base.selectedIndexes(one)],
          base.selectionCommand(one, one.model().index(3, 0), press),
          type(base.itemDelegateForIndex(one, index)).__name__,
          base.focusNextPrevChild(one, True),
          base.edit(one, index, one.EditTrigger.AllEditTriggers, press)]
      option = QStyleOptionViewItem()
      base.initViewItemOption(one, option)
      told.append(option.decorationSize)
      base.mousePressEvent(one, press)
      base.mouseReleaseEvent(one, release)
      told.append(one.currentIndex().row())
      base.keyboardSearch(one, 'pear 2')
      told.append(one.currentIndex().row())
      base.selectAll(one)
      told.append(len(base.selectedIndexes(one)))
      base.keyPressEvent(one, QKeyEvent(
          KIND.KeyPress, Qt.Key.Key_Home, PLAIN))
      told.append(one.currentIndex().row())
      base.doItemsLayout(one)
      base.updateEditorData(one)
      base.updateEditorGeometries(one)
      base.updateGeometries(one)
      base.verticalScrollbarAction(one, 1)
      base.horizontalScrollbarAction(one, 1)
      base.verticalScrollbarValueChanged(one, 3)
      base.horizontalScrollbarValueChanged(one, 0)
      base.dataChanged(one, index, index)
      base.rowsInserted(one, QModelIndex(), 0, 0)
      base.rowsAboutToBeRemoved(one, QModelIndex(), 0, 0)
      told.append(one.currentIndex().row())
      base.focusInEvent(one, QFocusEvent(KIND.FocusIn))
      base.focusOutEvent(one, QFocusEvent(KIND.FocusOut))
      base.resizeEvent(one, QResizeEvent(QSize(90, 80), QSize(180, 120)))
      told.append(base.event(one, QEvent(KIND.Leave)))
      told.append(base.viewportEvent(one, QEvent(KIND.Leave)))
      base.reset(one)
      told.append(one.currentIndex().isValid())
      base.setRootIndex(one, index)
      told.append(one.rootIndex() == index)
      one.uglySide.__is_ours__ = True
      one.close()
      answers.append(told)
    self.assertEqual(answers[0], answers[1])
    self.assertEqual(answers[0][10:13], [1, 5, len(ROWS)])

  def test_headers(self) -> None:
    """The header of a view asks what its sections look like."""
    looks = []
    for make in (QHeaderView, handingOn(QHeaderView)):
      header, model = make(Qt.Orientation.Horizontal), modelOf(3)
      header.setModel(model)
      header.resize(300, 30)
      header.show()
      self.app.processEvents()
      header.resizeSection(1, 50)
      header.moveSection(0, 2)
      looks.append((header.grab().toImage(), header.sizeHint(), [
          header.visualIndex(at) for at in range(3)]))
      self.assertEqual(looks[-1][2], [2, 0, 1])
      header.close()
    self.assertEqual(looks[0][1:], looks[1][1:])
    self.assertTrue(looks[0][0] == looks[1][0])
    self.assertIn('paintSection', make.taken)

  def test_rows_that_come_and_go(self) -> None:
    """A view that hands all on hears of its model."""
    for base in (QListView, QTableView, QTreeView):
      with self.subTest(base=base.__name__):
        make = handingOn(base)
        one, model = make(), QStringListModel(QStringList(ROWS[:4]))
        one.setModel(model)
        one.setSelectionMode(one.SelectionMode.ExtendedSelection)
        one.show()
        one.setCurrentIndex(model.index(3, 0))
        self.app.processEvents()
        model.insertRows(0, 2)
        self.assertEqual(one.currentIndex().row(), 5)
        model.removeRows(0, 1)
        self.assertEqual(one.currentIndex().row(), 4)
        model.setData(model.index(0, 0), 'other')
        one.selectAll()
        self.assertEqual(len(one.selectionModel().selectedIndexes()), 5)
        one.scrollTo(model.index(0, 0))
        place = one.visualRect(model.index(1, 0)).center()
        self.assertEqual(one.indexAt(place).row(), 1)
        self.assertLessEqual({
            'rowsInserted', 'rowsAboutToBeRemoved', 'dataChanged',
            'currentChanged', 'selectionChanged'}, make.taken)
        one.close()
