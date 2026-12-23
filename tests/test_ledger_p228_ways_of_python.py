"""
The ledger's P228: what everyday programs do with Python's own means and Qt
did not see: the name of a class in a style sheet, a slot found by its name,
an object of Python looked for by its value, and a bit compared.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import enum
import os
import unittest
import warnings
from typing import Any, List

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.cute import Signal, Slot  # NOQA
from cutienator.QtCore import QBitArray, QMetaObject, QObject  # NOQA
from cutienator.QtCore import QPoint, Qt, QVariant  # NOQA
from cutienator.QtCore import qInstallMessageHandler  # NOQA
from cutienator.QtGui import QStandardItem, QStandardItemModel  # NOQA
from cutienator.QtQml import QQmlPropertyMap  # NOQA
from cutienator.QtWidgets import QApplication, QComboBox  # NOQA
from cutienator.QtWidgets import QDoubleSpinBox, QFrame  # NOQA
from cutienator.QtWidgets import QLineEdit, QPushButton  # NOQA
from cutienator.QtWidgets import QSpinBox, QTableWidget, QWidget  # NOQA

RED, BLUE = '#ff0000', '#0000ff'


def colorOf(widget: QWidget) -> str:
  """Gives the color in the middle of a widget, as it is drawn."""
  image = widget.grab().toImage()
  return image.pixelColor(image.width() // 2, image.height() // 2).name()


class _Tests(unittest.TestCase):
  """What the tests below share."""

  @classmethod
  def setUpClass(cls) -> None:
    """Widgets need an application."""
    cls.app = QApplication.instance() or QApplication(['p228'])


class TestNames(_Tests):
  """Qt knows a class of a program by its name, whatever is in it."""

  def test_a_style_sheet_names_the_class(self) -> None:
    """'Card { ... }' is for a Card and what is built on it, no other."""
    class Card(QFrame):
      """Has nothing of its own."""

    class Wide(Card):
      """Built on it."""

    class Told(Card):
      """Has a signal."""
      told = Signal()

    for made, wanted in (
        (Card, RED), (Wide, RED), (Told, RED), (QFrame, BLUE)):
      with self.subTest(made=made.__name__):
        window = QWidget()
        window.resize(20, 20)
        one = made(window)
        one.resize(20, 20)
        window.setStyleSheet(
            'QFrame { background: %s; } Card { background: %s; }' % (
                BLUE, RED))
        window.show()
        self.assertEqual(colorOf(window), wanted)
        self.assertEqual(one.metaObject().className(), made.__name__)

  def test_the_background_of_a_plain_widget(self) -> None:
    """A QWidget of a class with nothing of its own draws the background its
    style sheet gives it, as before Qt was told the name."""
    class Panel(QWidget):
      """Has nothing of its own."""

    for text in ('background: %s' % RED, 'Panel { background: %s }' % RED):
      with self.subTest(text=text):
        window = QWidget()
        window.resize(20, 20)
        panel = Panel(window)
        panel.resize(20, 20)
        panel.setStyleSheet(text)
        window.show()
        self.assertEqual(colorOf(window), RED)
    plain = Panel()
    plain.resize(20, 20)
    self.assertEqual(colorOf(plain), colorOf(self._plainWindow()))

  @staticmethod
  def _plainWindow() -> QWidget:
    """Gives a window of Qt's own class."""
    window = QWidget()
    window.resize(20, 20)
    return window

  def test_inherits(self) -> None:
    """By the names of the program and of Qt."""
    class Card(QFrame):
      """Has nothing of its own."""

    class Wide(Card):
      """Built on it."""

    wide = Wide()
    for name in ('Wide', 'Card', 'QFrame', 'QWidget', 'QObject'):
      self.assertTrue(wide.inherits(name), name)
    for name in ('Narrow', 'QLabel', '', 'object'):
      self.assertFalse(wide.inherits(name), name)
    self.assertFalse(Card().inherits('Wide'))

  def test_the_lists_are_built_on_each_other(self) -> None:
    """As moc builds them, also with a class of Python between."""
    class Plain:
      """No class of Qt."""

    class First(QObject):
      """Has nothing."""

    class Second(Plain, First):
      """Has a slot."""

      @Slot()
      def go(self) -> None:
        """Does nothing."""

    class Third(Second):
      """Has nothing."""

    meta, names = Third().metaObject(), []
    while meta is not None and meta.className() != 'QObject':
      names.append(meta.className())
      meta = meta.superClass()
    self.assertEqual(names, ['Third', 'Second', 'First'])
    self.assertEqual(QMetaObject.staticMetaObject(First).className(),
                     'First')
    self.assertGreaterEqual(Third().metaObject().indexOfSlot('go()'), 0)

  def test_a_map_for_qml(self) -> None:
    """One of a class with nothing of its own takes what is put in."""
    class Notes(QQmlPropertyMap):
      """Has nothing."""

    notes = Notes()
    notes.insert('who', 'you')
    self.assertEqual(notes.value('who').value(), 'you')
    self.assertEqual(notes.property('who').value(), 'you')


class TestSlotsByName(_Tests):
  """'on_<object>_<signal>', as Qt Designer has them connected."""

  def test_the_types_of_python(self) -> None:
    """An int, a float, a str, fewer than the signal has, and none."""
    got = []  # type: List[Any]

    class Form(QWidget):
      """Has a few fields."""

      def __init__(self) -> None:
        super().__init__()
        for made, name in ((QSpinBox, 'count'), (QDoubleSpinBox, 'size'),
                           (QLineEdit, 'text'), (QPushButton, 'go'),
                           (QTableWidget, 'table')):
          made(self).setObjectName(name)
        QMetaObject.connectSlotsByName(self)

      @Slot(int)
      def on_count_valueChanged(self, value) -> None:
        """Of an 'int' of C++."""
        got.append(value)

      @Slot(float)
      def on_size_valueChanged(self, value) -> None:
        """Of a 'double'."""
        got.append(value)

      @Slot(str)
      def on_text_textChanged(self, text) -> None:
        """Of a 'QString'."""
        got.append(text)

      @Slot()
      def on_go_clicked(self) -> None:
        """Of 'clicked(bool)', whose bool it does without."""
        got.append('go')

      @Slot(int)
      def on_table_cellClicked(self, row: int) -> None:
        """Of 'cellClicked(int, int)', the first alone."""
        got.append(('row', row))

    form = Form()
    form.findChild(QSpinBox, 'count').setValue(3)
    form.findChild(QDoubleSpinBox, 'size').setValue(1.5)
    form.findChild(QLineEdit, 'text').setText('ab')
    form.findChild(QPushButton, 'go').click()
    form.findChild(QTableWidget, 'table').cellClicked.emit(4, 5)
    self.assertEqual(got, [3, 1.5, 'ab', 'go', ('row', 4)])

  def test_own_signals_and_a_class_built_on_it(self) -> None:
    """The object itself is asked too, and the function written last is
    called."""
    got = []  # type: List[Any]

    class First(QObject):
      """Tells of a number and a point."""
      turned = Signal(int, QPoint)

      @Slot(int, QPoint)
      def on_me_turned(self, number, point) -> None:
        """Not called in a Second."""
        got.append('first')

    class Second(First):
      """Writes it again."""

      def on_me_turned(self, number, point) -> None:
        """Called."""
        got.append((number, point))

    second = Second()
    second.setObjectName('me')
    QMetaObject.connectSlotsByName(second)
    second.turned.emit(1, QPoint(2, 3))
    self.assertEqual(got, [(1, QPoint(2, 3))])

  def test_what_is_not_there_is_warned_of(self) -> None:
    """In Qt's words, and nothing is raised."""
    said = []  # type: List[str]

    class Form(QWidget):
      """Has a slot for nothing, and one of a wrong type."""

      @Slot()
      def on_nobody_clicked(self) -> None:
        """There is no such child."""

      @Slot(QPoint)
      def on_go_clicked(self, point) -> None:
        """The signal hands over a bool."""

    form = Form()
    button = QPushButton(form)
    button.setObjectName('go')
    before = qInstallMessageHandler(
        lambda kind, context, text: said.append(text))
    try:
      QMetaObject.connectSlotsByName(form)
    finally:
      qInstallMessageHandler(before)
    button.click()
    self.assertEqual(sorted(said), [
        'QMetaObject::connectSlotsByName: No matching signal for %s' % name
        for name in ('on_go_clicked(QPoint)', 'on_nobody_clicked()')])


class TestObjects(_Tests):
  """An object of Python in a QVariant is compared as Python compares."""

  class Mode(enum.Enum):
    """No enumerating class of Qt."""
    FAST = 1
    SLOW = 2

  class Node:
    """Equal to none but itself."""

  class Place:
    """Equal to one of the same number."""

    def __init__(self, number: int) -> None:
      self.number = number

    def __eq__(self, other: Any) -> bool:
      return isinstance(other, type(self)) and self.number == other.number

  class Row:
    """Compared by each of its numbers, as an array of numpy is."""

    def __init__(self, *numbers: int) -> None:
      self.numbers = numbers

    def __eq__(self, other: Any) -> Any:
      if len(self.numbers) != len(other.numbers):
        raise ValueError('of other lengths')
      return type(self)(*(
          a == b for a, b in zip(self.numbers, other.numbers)))

    def __bool__(self) -> bool:
      raise ValueError('neither yes nor no')

  def test_found_in_a_combo_box(self) -> None:
    """By 'findData', and by 'match' of its model."""
    box, node = QComboBox(), self.Node()
    held = (self.Mode.FAST, node, self.Place(5), 'text', self.Mode.SLOW)
    for number, each in enumerate(held):
      box.addItem(str(number), each)
    self.assertEqual(
        [box.findData(each) for each in held], [0, 1, 2, 3, 4])
    self.assertEqual(box.findData(self.Place(5)), 2)
    self.assertEqual(box.findData(self.Node()), -1)
    model = box.model()
    found = model.match(model.index(0, 0), Qt.ItemDataRole.UserRole, node, 1,
                        Qt.MatchFlag.MatchExactly)
    self.assertEqual([index.row() for index in found], [1])

  def test_two_variants(self) -> None:
    """Of one object, of equal ones, and of others."""
    node = self.Node()
    self.assertEqual(QVariant(node), QVariant(node))
    self.assertNotEqual(QVariant(node), QVariant(self.Node()))
    self.assertEqual(QVariant(self.Place(1)), QVariant(self.Place(1)))
    self.assertNotEqual(QVariant(self.Place(1)), QVariant(self.Place(2)))
    self.assertNotEqual(QVariant(node), QVariant(1))

  def test_what_cannot_be_compared(self) -> None:
    """Is not equal, and a data is set anew: Python is warned where '=='
    itself raises."""
    item, held = QStandardItem('a'), self.Row(1, 2)
    with warnings.catch_warnings():
      warnings.simplefilter('error')
      for each in (held, held, self.Row(1, 2)):
        item.setData(each, Qt.ItemDataRole.UserRole)
        self.assertIs(item.data(Qt.ItemDataRole.UserRole).value(), each)
    longer = self.Row(1, 2, 3)
    with self.assertWarnsRegex(RuntimeWarning, 'of other lengths'):
      item.setData(longer, Qt.ItemDataRole.UserRole)
    self.assertIs(item.data(Qt.ItemDataRole.UserRole).value(), longer)

  def test_a_data_set_again(self) -> None:
    """The model tells of another object, and as with any value of none for
    the one it has."""
    model, node = QStandardItemModel(), self.Node()
    item, told = QStandardItem('a'), []  # type: Any, List[int]
    model.appendRow(item)
    model.itemChanged.connect(lambda each: told.append(1))
    for each, wanted in ((node, 1), (node, 1), (self.Node(), 2)):
      item.setData(each, Qt.ItemDataRole.UserRole)
      self.assertEqual(len(told), wanted)


class TestBits(unittest.TestCase):
  """'bits[2]' is a QBitRef, which C++ makes a bool of wherever one is."""

  def test_compared(self) -> None:
    """With a bool, a number and another bit."""
    bits = QBitArray(4)
    bits.setBit(2)
    self.assertTrue(bits[2] == True)  # NOQA
    self.assertTrue(bits[1] == False)  # NOQA
    self.assertTrue(bits[2] != bits[1])
    self.assertTrue(bits[2] == 1)
    self.assertFalse(bits[2] == 'on')
    self.assertEqual([bits[each] == 1 for each in range(4)],
                     [False, False, True, False])


if __name__ == '__main__':
  unittest.main()
