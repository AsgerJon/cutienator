"""
TestAccessible asks widgets what they say to a helper for people who do not
see, and works them as such a helper does. By hand: Qt alone makes these
objects.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import sys
from typing import Any, List, Optional

from cutienator.QtCore import QLocale, QObject, QPoint, QRect, QSize, Qt
from cutienator.QtCore import QStringList, QVariant
from cutienator.QtGui import QAccessible, QAccessibleActionInterface
from cutienator.QtGui import QAccessibleEvent, QAccessibleInterface
from cutienator.QtGui import QAccessibleObject, QColor, QPalette, QPixmap
from cutienator.QtWidgets import QAccessibleWidget, QAccessibleWidgetV2
from cutienator.QtWidgets import QApplication, QCheckBox, QDialog, QLabel
from cutienator.QtWidgets import QLineEdit, QPushButton, QSlider
from cutienator.QtWidgets import QTableWidget, QTableWidgetItem, QTextEdit
from cutienator.QtWidgets import QVBoxLayout, QWidget

from tests.kept_test import KeptTest

ROLE, TEXT, UPTO = (QAccessible.Role, QAccessible.Text,
                    QAccessible.TextBoundaryType)


class Spoken(QAccessibleObject):
  """What a program says itself of an object that is no widget."""

  def __init__(self, one: QObject) -> None:
    """Has one child: none."""
    super().__init__(one)
    self.name = 'spoken'

  def parent(self) -> Optional[QAccessibleInterface]:
    """It stands alone."""
    return None

  def child(self, index: int) -> Optional[QAccessibleInterface]:
    """There is none."""
    return None

  def childCount(self) -> int:
    """There is none."""
    return 0

  def indexOfChild(self, child: QAccessibleInterface) -> int:
    """It has none, so it is none of them."""
    return -1

  def text(self, kind: QAccessible.Text) -> str:
    """Its name."""
    return self.name if kind == TEXT.Name else ''

  def role(self) -> QAccessible.Role:
    """A clock."""
    return ROLE.Clock

  def state(self) -> QAccessible.State:
    """As any other."""
    return QAccessible.State()


class Observer(QAccessible.ActivationObserver):
  """Notes whether somebody listens."""

  def __init__(self) -> None:
    """Nobody said anything yet."""
    super().__init__()
    self.seen = []  # type: List[bool]

  def accessibilityActiveChanged(self, active: bool) -> None:
    """Notes it."""
    self.seen.append(active)


class TestAccessible(KeptTest):
  """QAccessible, and the interfaces a widget has."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    super().setUpClass()
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def ask(self, one: Any) -> QAccessibleInterface:
    """Gives what stands for an object."""
    given = QAccessible.queryAccessibleInterface(one)
    self.assertIsNotNone(given)
    self.assertTrue(given.isValid())
    self.assertIs(given.object(), one)
    return given

  def test_any_widget(self) -> None:
    """What it is, where, and what is in it."""
    top = QDialog()
    top.setWindowTitle('Hay')
    row = QVBoxLayout(top)
    button, box = QPushButton('&Press me'), QCheckBox('take it')
    button.setAccessibleDescription('it is a button')
    row.addWidget(button)
    row.addWidget(box)
    colors = QPalette(button.palette())
    colors.setColor(QPalette.ColorRole.ButtonText, QColor(200, 0, 0))
    button.setPalette(colors)
    top.show()
    whole, one, other = self.ask(top), self.ask(button), self.ask(box)
    self.assertEqual(
        [each.role() for each in (whole, one, other)],
        [ROLE.Dialog, ROLE.Button, ROLE.CheckBox])
    self.assertEqual(whole.text(TEXT.Name), 'Hay')
    self.assertEqual(one.text(TEXT.Name), 'Press me')
    self.assertEqual(one.text(TEXT.Description), 'it is a button')
    self.assertEqual(whole.childCount(), 2)
    self.assertIs(whole.child(0).object(), button)
    self.assertIs(whole.child(1).object(), box)
    self.assertIsNone(whole.child(2))
    self.assertEqual(whole.indexOfChild(other), 1)
    self.assertEqual(one.indexOfChild(other), -1)
    self.assertIs(one.parent().object(), top)
    self.assertEqual(whole.parent().role(), ROLE.Application)
    self.assertIs(one.window(), top.windowHandle())
    place = QRect(button.mapToGlobal(QPoint(0, 0)), button.size())
    self.assertEqual(one.rect(), place)
    middle = place.center()
    self.assertIs(
        whole.childAt(middle.x(), middle.y()).object(), button)
    self.assertIsNone(whole.childAt(-500, -500))
    self.assertEqual(one.foregroundColor().alpha(), 255)
    self.assertEqual(one.backgroundColor().alpha(), 255)
    self.assertFalse(other.state().checked)
    self.assertTrue(other.state().checkable)
    box.setChecked(True)
    self.assertTrue(other.state().checked)
    self.assertFalse(one.state().disabled)
    button.setEnabled(False)
    self.assertTrue(one.state().disabled)
    self.assertEqual(one.relations(), [])
    box.setFocus()
    label = QLabel('&Name', top)
    label.setBuddy(box)
    self.assertEqual(
        [(each.object(), kind) for each, kind in other.relations()],
        [(label, QAccessible.RelationFlag.Label)])
    if box.hasFocus():
      self.assertIs(whole.focusChild().object(), box)
      self.assertIsNone(one.focusChild())
    top.close()

  def test_numbers_of_them(self) -> None:
    """Each has a number, and is found by it again."""
    button = QPushButton('hay')
    one = self.ask(button)
    number = QAccessible.uniqueId(one)
    self.assertIs(QAccessible.accessibleInterface(number).object(), button)
    self.assertIsNone(QAccessible.accessibleInterface(0))
    clock = QObject()
    own = Spoken(clock)
    number = QAccessible.registerAccessibleInterface(own)
    self.assertNotEqual(number, 0)
    self.assertIs(QAccessible.accessibleInterface(number), own)
    self.assertEqual(own.text(TEXT.Name), 'spoken')
    self.assertTrue(own.isValid())
    self.assertIs(own.object(), clock)
    self.assertEqual(own.rect(), QRect())
    self.assertIsNone(own.childAt(1, 1))
    own.setText(TEXT.Name, 'nothing changes')
    self.assertEqual(own.text(TEXT.Name), 'spoken')
    QAccessible.deleteAccessibleInterface(number)
    self.assertIsNone(QAccessible.accessibleInterface(number))

  def test_actions(self) -> None:
    """A helper presses a button, and moves a slider."""
    button, pressed = QPushButton('&Hay'), []
    button.clicked.connect(lambda *_: pressed.append(1))
    button.show()
    one = self.ask(button).actionInterface()
    press, focus = one.pressAction(), one.setFocusAction()
    self.assertEqual([*one.actionNames()], [press, focus])
    self.assertEqual(one.localizedActionName(press), 'Press')
    self.assertEqual(
        one.localizedActionDescription(press), 'Triggers the action')
    self.assertEqual([*one.keyBindingsForAction(press)], ['Alt+H'])
    self.assertEqual([*one.keyBindingsForAction(focus)], [])
    one.doAction(press)
    self.until(lambda: pressed)
    self.assertEqual(pressed, [1])
    box = QCheckBox('take it')
    ask = self.ask(box).actionInterface()
    self.assertIn(ask.toggleAction(), [*ask.actionNames()])
    ask.doAction(ask.toggleAction())
    self.assertTrue(box.isChecked())
    names = {getattr(QAccessibleActionInterface, '%sAction' % name)()
             for name in (
                 'press', 'increase', 'decrease', 'showMenu', 'setFocus',
                 'showOnScreen', 'toggle', 'scrollLeft', 'scrollRight',
                 'scrollUp', 'scrollDown', 'nextPage', 'previousPage')}
    self.assertEqual(len(names), 13)
    for name in names:
      self.assertNotEqual(one.localizedActionDescription(name), '', name)

  def test_values(self) -> None:
    """Of a slider."""
    slider = QSlider(Qt.Orientation.Horizontal)
    slider.setRange(-5, 50)
    slider.setSingleStep(3)
    slider.setValue(7)
    one = self.ask(slider).valueInterface()
    self.assertEqual([each.value() for each in (
        one.minimumValue(), one.maximumValue(), one.currentValue(),
        one.minimumStepSize())], [-5, 50, 7, 3])
    one.setCurrentValue(QVariant(20))
    self.assertEqual(slider.value(), 20)
    self.assertIsNone(self.ask(slider).textInterface())

  def test_text(self) -> None:
    """Read by its letters and words, chosen and changed."""
    line = QLineEdit('some more words')
    line.show()
    one = self.ask(line).textInterface()
    self.assertEqual(one.characterCount(), 15)
    self.assertEqual(one.text(5, 9), 'more')
    self.assertEqual(one.textAtOffset(6, UPTO.WordBoundary), ('more', 5, 9))
    self.assertEqual(one.textAtOffset(6, UPTO.CharBoundary), ('o', 6, 7))
    self.assertEqual(one.textAfterOffset(6, UPTO.CharBoundary), ('r', 7, 8))
    self.assertEqual(one.textBeforeOffset(6, UPTO.CharBoundary), ('m', 5, 6))
    one.setCursorPosition(4)
    self.assertEqual(line.cursorPosition(), 4)
    self.assertEqual(one.cursorPosition(), 4)
    self.assertEqual(one.selectionCount(), 0)
    one.addSelection(0, 4)
    self.assertEqual(line.selectedText(), 'some')
    self.assertEqual(one.selectionCount(), 1)
    self.assertEqual(one.selection(0), (0, 4))
    one.setSelection(0, 5, 9)
    self.assertEqual(line.selectedText(), 'more')
    one.removeSelection(0)
    self.assertEqual(line.selectedText(), '')
    place = one.characterRect(2)
    self.assertEqual(one.offsetAtPoint(place.center()), 2)
    self.assertEqual(one.attributes(0)[0], '')
    one.scrollToSubstring(0, 3)
    change = self.ask(line).editableTextInterface()
    change.insertText(4, 'what')
    self.assertEqual(line.text(), 'somewhat more words')
    change.deleteText(8, 13)
    self.assertEqual(line.text(), 'somewhat words')
    change.replaceText(0, 8, 'few')
    self.assertEqual(line.text(), 'few words')
    whole = QTextEdit()
    whole.setPlainText('one two\nthree')
    several = self.ask(whole).textInterface()
    self.assertEqual(
        several.textAtOffset(5, UPTO.LineBoundary), ('one two', 0, 7))
    said, start, end = several.attributes(0)
    self.assertIn('text-align:left', said)
    self.assertEqual((start, end), (0, 7))

  def table(self) -> QTableWidget:
    """Gives one of three rows and two columns."""
    one = QTableWidget(3, 2)
    one.setHorizontalHeaderLabels(QStringList(['first', 'second']))
    for row in range(3):
      for column in range(2):
        one.setItem(row, column, QTableWidgetItem('%d%d' % (row, column)))
    one.show()
    return one

  def test_table(self) -> None:
    """Its cells, by their rows and columns."""
    table = self.table()
    one = self.ask(table).tableInterface()
    self.assertEqual((one.rowCount(), one.columnCount()), (3, 2))
    self.assertEqual(one.columnDescription(1), 'second')
    self.assertEqual(one.rowDescription(1), '2')
    self.assertIsNone(one.caption())
    self.assertIsNone(one.summary())
    cell = one.cellAt(1, 0)
    self.assertEqual(cell.text(TEXT.Name), '10')
    self.assertEqual(cell.role(), ROLE.Cell)
    self.assertTrue(cell.isValid())
    place = cell.tableCellInterface()
    self.assertEqual(
        (place.rowIndex(), place.columnIndex(), place.rowExtent(),
         place.columnExtent()), (1, 0, 1, 1))
    self.assertFalse(place.isSelected())
    self.assertEqual(place.table().role(), ROLE.Table)
    self.assertEqual([each.text(TEXT.Name)
                      for each in place.columnHeaderCells()], ['first'])
    self.assertEqual([each.text(TEXT.Name)
                      for each in place.rowHeaderCells()], ['2'])
    self.assertTrue(one.selectRow(1))
    self.assertTrue(place.isSelected())
    self.assertTrue(one.isRowSelected(1))
    self.assertFalse(one.isRowSelected(0))
    self.assertEqual([*one.selectedRows()], [1])
    self.assertEqual(one.selectedRowCount(), 1)
    self.assertEqual(one.selectedCellCount(), 2)
    self.assertEqual([each.text(TEXT.Name) for each in one.selectedCells()],
                     ['10', '11'])
    self.assertTrue(one.unselectRow(1))
    self.assertEqual(one.selectedRowCount(), 0)
    self.assertTrue(one.selectColumn(1))
    self.assertTrue(one.isColumnSelected(1))
    self.assertEqual([*one.selectedColumns()], [1])
    self.assertEqual(one.selectedColumnCount(), 1)
    self.assertTrue(one.unselectColumn(1))
    self.assertFalse(one.isColumnSelected(1))

  def test_chosen(self) -> None:
    """The cells that are chosen, one by one and all."""
    table = self.table()
    one = self.ask(table).selectionInterface()
    cell = self.ask(table).tableInterface().cellAt(1, 0)
    self.assertEqual(one.selectedItemCount(), 0)
    self.assertTrue(one.select(cell))
    self.assertTrue(one.isSelected(cell))
    self.assertEqual(
        [each.text(TEXT.Name) for each in one.selectedItems()], ['10'])
    self.assertEqual(one.selectedItem(0).text(TEXT.Name), '10')
    self.assertTrue(one.unselect(cell))
    self.assertFalse(one.isSelected(cell))
    self.assertTrue(one.selectAll())
    self.assertEqual(one.selectedItemCount(), 6)
    self.assertTrue(one.clear())
    self.assertEqual(one.selectedItemCount(), 0)

  def test_picture_and_language(self) -> None:
    """Of a label with a picture, and of any widget."""
    label, dots = QLabel(), QPixmap(4, 6)
    dots.fill(QColor(1, 2, 3))
    label.setPixmap(dots)
    label.setToolTip('dots')
    one = self.ask(label).imageInterface()
    self.assertEqual(one.imageDescription(), 'dots')
    self.assertEqual(one.imageSize(), QSize(4, 6))
    self.assertEqual(
        one.imagePosition(), label.mapToGlobal(label.pos()))
    label.setLocale(QLocale(
        QLocale.Language.Danish, QLocale.Country.Denmark))
    more = self.ask(label).attributesInterface()
    kind = QAccessible.Attribute.Locale
    self.assertIn(kind, [*more.attributeKeys()])
    self.assertEqual(
        more.attributeValue(kind).value().language(),
        QLocale.Language.Danish)

  def test_made_by_a_program(self) -> None:
    """One for a widget, with a role and a name of its own."""
    top = QWidget()
    widget, inner = QPushButton('hay', top), None
    inner = QLabel('in it', widget)
    top.resize(100, 50)
    top.show()
    kind = QAccessible.InterfaceType
    for make in (QAccessibleWidget, QAccessibleWidgetV2):
      with self.subTest(make=make.__name__):
        one = make(widget, ROLE.Clock, 'other')
        self.assertTrue(one.isValid())
        self.assertIs(QAccessibleWidget.widget(one), widget)
        self.assertIs(QAccessibleWidget.parentObject(one), top)
        self.assertEqual(one.role(), ROLE.Clock)
        self.assertEqual(one.text(TEXT.Name), 'other')
        self.assertEqual(one.childCount(), 1)
        self.assertIs(one.child(0).object(), inner)
        self.assertEqual(one.indexOfChild(self.ask(inner)), 0)
        self.assertIs(one.parent().object(), top)
        self.assertIs(one.window(), top.windowHandle())
        self.assertEqual(one.rect().size(), widget.size())
        self.assertFalse(one.state().disabled)
        self.assertEqual(
            one.foregroundColor(), widget.palette().color(
                widget.foregroundRole()))
        self.assertEqual(
            one.backgroundColor(), widget.palette().color(
                widget.backgroundRole()))
        names = [*QAccessibleWidget.actionNames(one)]
        self.assertEqual(
            names, [QAccessibleActionInterface.setFocusAction()])
        self.assertEqual(
            [*QAccessibleWidget.keyBindingsForAction(one, names[0])], [])
        QAccessibleWidget.doAction(one, names[0])
        one.addControllingSignal('clicked(bool)')
        self.assertIsNotNone(one.interface_cast(kind.ActionInterface))
        self.assertIsNone(one.interface_cast(kind.TableInterface))
        plain = make(widget)
        self.assertEqual(plain.role(), ROLE.Client)
        self.assertEqual(plain.text(TEXT.Name), '')
    again = QAccessibleWidgetV2(widget)
    locale = QAccessible.Attribute.Locale
    self.assertEqual([*again.attributeKeys()], [locale])
    self.assertEqual(
        again.attributeValue(locale).value(), widget.locale())

  def test_told(self) -> None:
    """Somebody listens, and is told what happens."""
    before = QAccessible.isActive()
    observer, heard = Observer(), []
    QAccessible.installActivationObserver(observer)
    take = ctypes.CFUNCTYPE(None, ctypes.c_void_p)(heard.append)
    where = ctypes.cast(take, ctypes.c_void_p).value
    was = QAccessible.installUpdateHandler(where)
    try:
      QAccessible.setActive(True)
      self.assertTrue(QAccessible.isActive())
      self.assertEqual(observer.seen[-1:], [] if before else [True])
      widget = QPushButton('hay')
      del heard[:]
      QAccessible.updateAccessibility(QAccessibleEvent(
          widget, QAccessible.Event.NameChanged))
      self.assertGreaterEqual(len(heard), 1)
      QAccessible.setActive(False)
      self.assertFalse(QAccessible.isActive())
      self.assertIs(observer.seen[-1], False)
      count = len(observer.seen)
      QAccessible.removeActivationObserver(observer)
      QAccessible.setActive(before)
      self.assertEqual(len(observer.seen), count)
    finally:
      self.assertEqual(QAccessible.installUpdateHandler(was), where)
