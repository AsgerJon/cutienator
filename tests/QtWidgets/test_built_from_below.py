"""
TestBuiltFromBelow has a program build a button, a thing in a layout and a
layout on the classes of Qt that leave all of it to be written, and asks the
same functions of the ones Qt has made for itself, whose classes are private
in C++. By hand: Charon can make none of them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, Callable, Dict, List, Optional

from cutienator.QtCore import QEvent, QPoint, QPointF, QRect, QSize, Qt
from cutienator.QtCore import QVariant
from cutienator.QtGui import QColor, QFocusEvent, QKeyEvent, QMouseEvent
from cutienator.QtGui import QPainter
from cutienator.QtWidgets import QAbstractButton, QDockWidget, QFormLayout
from cutienator.QtWidgets import QGridLayout, QLabel, QLayout, QLayoutItem
from cutienator.QtWidgets import QLineEdit, QMainWindow, QSizePolicy
from cutienator.QtWidgets import QSpacerItem, QTabBar, QVBoxLayout, QWidget

from tests.called_by_name import CalledByName, Handing

KIND, FREE = QEvent.Type, Qt.KeyboardModifier.NoModifier
LEFT, NONE = Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton
BOTH = Qt.Orientation.Horizontal | Qt.Orientation.Vertical


class Lamp(QAbstractButton):
  """A button of a program that can be hit on its right half alone."""

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """It has noted nothing."""
    super().__init__(parent)
    self.kinds = []  # type: List[Any]

  def paintEvent(self, event: Any) -> None:
    """Red as it is pressed, blue else."""
    painter = QPainter(self)
    painter.fillRect(
        self.rect(), QColor('red' if self.isDown() else 'blue'))
    painter.end()

  def hitButton(self, place: QPoint) -> bool:
    """On the right, and where Qt says so."""
    return place.x() >= self.width() // 2 and super().hitButton(place)

  def event(self, event: QEvent) -> bool:
    """Notes it, and hands it on."""
    self.kinds.append(event.type())
    return super().event(event)


class Gap(QLayoutItem):
  """A thing in a layout that is nothing but room."""

  def __init__(self, high: int) -> None:
    """It wants to be so high."""
    super().__init__(Qt.AlignmentFlag.AlignLeft)
    self.high, self.box = high, QRect()

  def sizeHint(self) -> QSize:
    """What it wants."""
    return QSize(30, self.high)

  def minimumSize(self) -> QSize:
    """What it needs."""
    return QSize(10, 5)

  def maximumSize(self) -> QSize:
    """What it takes at most."""
    return QSize(300, 200)

  def expandingDirections(self) -> Any:
    """It takes what room there is below."""
    return Qt.Orientation.Vertical

  def setGeometry(self, box: QRect) -> None:
    """Goes there."""
    self.box = QRect(box)

  def geometry(self) -> QRect:
    """Where it is."""
    return self.box

  def isEmpty(self) -> bool:
    """It never is."""
    return False


class Pile(QLayout):
  """A layout of a program: all of it lies on one another."""

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """It holds nothing yet."""
    self.items, self.taken = [], []  # type: Any
    super().__init__(parent)

  def addItem(self, item: Any) -> None:
    """Takes one more."""
    self.items.append(item)

  def count(self) -> int:
    """How many there are."""
    return len(self.items)

  def itemAt(self, at: int) -> Any:
    """Gives one."""
    return self.items[at] if 0 <= at < len(self.items) else None

  def takeAt(self, at: int) -> Any:
    """Gives one away."""
    return self.items.pop(at) if 0 <= at < len(self.items) else None

  def sizeHint(self) -> QSize:
    """As large as the largest."""
    out = QSize(0, 0)
    for item in self.items:
      out = out.expandedTo(item.sizeHint())
    return out

  def setGeometry(self, box: QRect) -> None:
    """Has each go there."""
    super().setGeometry(box)
    for item in self.items:
      item.setGeometry(box)

  def minimumSize(self) -> QSize:
    """Notes it, and hands it on."""
    self.taken.append('minimumSize')
    return super().minimumSize()

  def setSpacing(self, room: int) -> None:
    """Notes it, and hands it on."""
    self.taken.append('setSpacing')
    super().setSpacing(room)

  def invalidate(self) -> None:
    """Notes it, and hands it on."""
    self.taken.append('invalidate')
    super().invalidate()


class TestBuiltFromBelow(CalledByName):
  """QAbstractButton, QLayoutItem, QLayout, QGridLayout, QFormLayout."""

  @staticmethod
  def mouse(kind: QEvent.Type, x: float) -> QMouseEvent:
    """Gives an event of the left button."""
    place = QPointF(x, 8.0)
    return QMouseEvent(
        kind, place, place, NONE if kind == KIND.MouseMove else LEFT,
        NONE if kind == KIND.MouseButtonRelease else LEFT, FREE)

  def test_lamp(self) -> None:
    """A button of a program is pressed where it says it can be."""
    one, told = Lamp(), []
    one.setCheckable(True)
    one.clicked.connect(told.append)
    one.resize(80, 20)
    for x, isHit in ((10.0, False), (60.0, True), (95.0, False)):
      self.assertEqual(one.hitButton(QPoint(int(x), 8)), isHit)
      self.app.sendEvent(one, self.mouse(KIND.MouseButtonPress, x))
      self.assertEqual(one.isDown(), isHit)
      self.assertEqual(one.grab().toImage().pixelColor(3, 3),
                       QColor('red' if isHit else 'blue'))
      self.app.sendEvent(one, self.mouse(KIND.MouseButtonRelease, x))
      self.assertFalse(one.isDown())
    self.assertEqual(told, [True])
    self.assertIn(KIND.MouseButtonPress, one.kinds)
    self.assertIn(KIND.Paint, one.kinds)
    #  One that is switched off keeps the press to itself all the same.
    one.setEnabled(False)
    self.assertTrue(
        QAbstractButton.event(one, self.mouse(KIND.MouseButtonPress, 60.0)))
    self.assertFalse(one.isDown())

  def test_buttons_of_qt(self) -> None:
    """Those of a dock and of a tab, asked by their names."""

    def ofDock() -> QAbstractButton:
      """Gives what closes a dock."""
      dock = QDockWidget('dock')
      self.holders.append(dock)
      return dock.findChild(
          QAbstractButton, 'qt_dockwidget_closebutton')

    def ofTab() -> QAbstractButton:
      """Gives what closes a tab."""
      bar = QTabBar()
      bar.setTabsClosable(True)
      bar.addTab('one')
      self.holders.append(bar)
      return bar.tabButton(0, bar.ButtonPosition.RightSide) or (
          bar.tabButton(0, bar.ButtonPosition.LeftSide))

    def ready(make: Callable[[], QAbstractButton]) -> QAbstractButton:
      """Gives one that is large enough, and notes its signals."""
      one = make()
      one.resize(40, 20)
      notes = told[id(one)] = []
      one.pressed.connect(lambda: notes.append('pressed'))
      one.released.connect(lambda: notes.append('released'))
      return one

    def send(event: Callable[[], QEvent]) -> Callable:
      """Gives a step that sends an event."""
      return lambda one, target: self.app.sendEvent(target, event())

    self.holders = []  # type: List[QWidget]
    told = dict()  # type: Dict[int, List[str]]
    space = Qt.Key.Key_Space.value
    steps = [
        ('press', send(lambda: self.mouse(KIND.MouseButtonPress, 9.0))),
        ('out', send(lambda: self.mouse(KIND.MouseMove, 90.0))),
        ('back', send(lambda: self.mouse(KIND.MouseMove, 9.0))),
        ('left', send(lambda: QFocusEvent(
            KIND.FocusOut, Qt.FocusReason.OtherFocusReason))),
        ('key', send(lambda: QKeyEvent(KIND.KeyPress, space, FREE, ' '))),
        ('look', lambda one, _: one.grab().toImage())]
    for make in (ofDock, ofTab):
      with self.subTest(make=make.__name__):
        one = make()
        self.assertIs(type(one), QAbstractButton)
        one.resize(40, 20)
        self.assertTrue(one.hitButton(QPoint(9, 8)))
        self.assertFalse(one.hitButton(QPoint(90, 8)))
        stood = self.assertByName(
            lambda: ready(make),
            ('keyPressEvent', 'mouseMoveEvent', 'focusOutEvent',
             'paintEvent', 'event'),
            lambda one: (one.isDown(), [*told[id(one)]]), steps)
        down, up = 'pressed', 'released'
        self.assertEqual(stood, {
            'at first': (False, []), 'press': (True, [down]),
            'out': (False, [down, up]), 'back': (True, [down, up, down]),
            'left': (False, [down, up] * 2),
            'key': (True, [down, up] * 2 + [down]),
            'look': (True, [down, up] * 2 + [down])})

  def test_the_keys_come(self) -> None:
    """A button that gets the keys is painted again."""
    window, dock = QMainWindow(), QDockWidget('dock')
    window.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, dock)
    dock.setWidget(QLabel('hay'))
    window.show()
    one = dock.findChild(QAbstractButton, 'qt_dockwidget_closebutton')
    self.until(one.isVisible)
    hand = Handing(one, one, QAbstractButton, 'paintEvent')
    self.until(lambda: not self.work() and hand.isStill())
    one.focusInEvent(QFocusEvent(KIND.FocusIn))
    self.until(lambda: hand.taken, 10.0)

  def test_gap(self) -> None:
    """A thing of a program has its room between two widgets."""
    window = QWidget()
    layout, gap = QVBoxLayout(window), Gap(40)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(0)
    first, last = QLabel('first'), QLabel('last')
    high = first.sizeHint().height()
    for one in (first, last):
      one.setFixedHeight(high)
    layout.addWidget(first)
    layout.addItem(gap)
    layout.addWidget(last)
    self.assertEqual(layout.sizeHint().height(), 2 * high + 40)
    self.assertEqual(layout.minimumSize().height(), 2 * high + 5)
    self.assertEqual(layout.expandingDirections(), Qt.Orientation.Vertical)
    layout.setGeometry(QRect(0, 0, 100, 2 * high + 60))
    self.assertEqual(gap.box.top(), high)
    self.assertEqual(gap.box.height(), 60)
    self.assertEqual(last.y(), high + 60)
    self.assertEqual(gap.alignment(), Qt.AlignmentFlag.AlignLeft)
    #  What Qt knows of it is asked anew only after 'invalidate'.
    gap.high = 90
    self.assertEqual(layout.sizeHint().height(), 2 * high + 40)
    layout.invalidate()
    self.assertEqual(layout.sizeHint().height(), 2 * high + 90)
    self.work()

  def test_items_of_qt(self) -> None:
    """What stands for a widget in a layout answers for it."""
    window, line = QWidget(), QLineEdit('hay')
    layout = QVBoxLayout(window)
    line.setAttribute(Qt.WidgetAttribute.WA_LayoutUsesWidgetRect)
    line.setMaximumWidth(333)
    layout.addWidget(line)
    layout.addItem(QSpacerItem(7, 8))
    item, gap, base = layout.itemAt(0), layout.itemAt(1), QLayoutItem
    self.assertFalse(base.isEmpty(item))
    self.assertTrue(base.isEmpty(gap))
    self.assertEqual(base.sizeHint(item), line.sizeHint())
    self.assertEqual(base.sizeHint(gap), QSize(7, 8))
    self.assertEqual(
        base.minimumSize(item).width(), line.minimumSizeHint().width())
    self.assertEqual(base.maximumSize(item).width(), 333)
    self.assertEqual(
        base.expandingDirections(item), Qt.Orientation.Horizontal)
    policy = QSizePolicy.Policy
    line.setSizePolicy(QSizePolicy(policy.Expanding, policy.Expanding))
    self.assertEqual(base.expandingDirections(item), BOTH)
    for box in (QRect(5, 6, 70, 30), QRect(1, 2, 80, 40)):
      base.setGeometry(item, box)
      self.assertEqual(line.geometry(), box)
      self.assertEqual(base.geometry(item), box)
    line.hide()
    self.assertTrue(base.isEmpty(item))

  def test_pile(self) -> None:
    """A layout of a program lays its widgets, and Qt tells it of them."""
    window = QWidget()
    pile, parts = Pile(window), [QLabel('hay'), QLabel('a needle')]
    for one in parts:
      pile.addWidget(one)
    self.assertEqual(pile.count(), 2)
    self.assertIs(parts[1].parentWidget(), window)
    self.assertEqual(pile.indexOf(parts[1]), 1)
    del pile.taken[:]
    self.assertTrue(window.minimumSizeHint().isValid())
    self.assertEqual(pile.totalMinimumSize(), QSize(0, 0).grownBy(
        window.contentsMargins()))
    self.assertIn('minimumSize', pile.taken)
    self.assertTrue(pile.setProperty('spacing', QVariant(7)))
    self.assertEqual(pile.spacing(), 7)
    self.assertIn('setSpacing', pile.taken)
    pile.setGeometry(QRect(1, 2, 60, 30))
    self.assertEqual(pile.geometry(), QRect(1, 2, 60, 30))
    self.assertEqual(parts[0].geometry(), QRect(1, 2, 60, 30))
    del pile.taken[:]
    parts[0].show()
    parts[0].setText('a needle in all of the hay')
    self.assertIn('invalidate', pile.taken)
    #  Qt's own takes back where it lay.
    self.assertEqual(pile.geometry(), QRect())
    pile.removeWidget(parts[0])
    self.assertEqual(pile.count(), 1)
    self.work()

  def test_layouts_of_qt(self) -> None:
    """One Qt made, asked through the class below it."""
    base, window = QLayout, QWidget()
    one = self.loader.createLayout('QVBoxLayout', window, 'one')
    self.assertFalse(one.uglySide.isOurs())
    one.setContentsMargins(0, 0, 0, 0)
    for room in (0, 9):
      base.setSpacing(one, room)
      self.assertEqual(base.spacing(one), room)
    line = QLineEdit('hay')
    line.setAttribute(Qt.WidgetAttribute.WA_LayoutUsesWidgetRect)
    line.setFixedSize(70, 20)
    one.addWidget(line)
    base.addItem(one, QSpacerItem(
        10, 30, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed))
    self.assertEqual(one.count(), 2)
    #  Room with nothing in it has no spacing before it.
    self.assertEqual(base.minimumSize(one), QSize(70, 50))
    self.assertEqual(base.maximumSize(one).height(), 50)
    self.assertFalse(
        base.expandingDirections(one) & Qt.Orientation.Vertical)
    base.setGeometry(one, QRect(3, 4, 70, 50))
    self.assertEqual(one.geometry(), QRect(3, 4, 70, 50))
    self.assertEqual(line.geometry(), QRect(3, 4, 70, 20))
    #  What Qt knows of the room is asked anew only after 'invalidate'.
    one.itemAt(1).changeSize(10, 45)
    self.assertEqual(base.minimumSize(one).height(), 50)
    base.invalidate(one)
    self.assertEqual(base.minimumSize(one).height(), 65)
    gap = base.takeAt(one, 1)
    self.assertEqual(gap.sizeHint(), QSize(10, 45))
    self.assertEqual(one.count(), 1)
    self.assertEqual(base.minimumSize(one), QSize(70, 20))
    self.assertIsNone(base.takeAt(one, 5))

  def test_grids_and_forms(self) -> None:
    """What was set of a row and a column; a row taken out of a form."""
    grid = QGridLayout()
    grid.addWidget(QLabel('hay'), 2, 2)
    grid.setColumnStretch(1, 3)
    grid.setColumnMinimumWidth(2, 44)
    grid.setRowMinimumHeight(0, 55)
    self.assertEqual([grid.columnStretch(at) for at in range(3)], [0, 3, 0])
    self.assertEqual(
        [grid.columnMinimumWidth(at) for at in range(3)], [0, 0, 44])
    self.assertEqual(
        [grid.rowMinimumHeight(at) for at in range(3)], [55, 0, 0])
    window, field = QWidget(), QLineEdit()
    form = QFormLayout(window)
    form.addRow('hay', field)
    word = form.labelForField(field)
    nothing = QFormLayout.TakeRowResult()
    self.assertIsNone(nothing.labelItem)
    self.assertIsNone(nothing.fieldItem)
    row = form.takeRow(0)
    self.assertEqual(form.rowCount(), 0)
    for one in (row, QFormLayout.TakeRowResult(row)):
      self.assertIs(one.labelItem.widget(), word)
      self.assertIs(one.fieldItem.widget(), field)
