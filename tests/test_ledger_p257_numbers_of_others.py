"""
Ledger P257: a number of numpy, a Decimal or a Fraction is taken where Qt
takes a number, an array or the keys of a dict where it takes a list, and a
QByteArray where it reads or writes memory.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import array
import collections
import itertools
import os
from decimal import Decimal
from fractions import Fraction
from typing import Any
from unittest import SkipTest, TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import (  # NOQA
    QByteArray, QKeyCombination, QList, QObject, QPoint, QPointF,
    QRangeModel, QRect, QSize, QTimer, QVariant, Qt)
from cutienator.QtGui import (  # NOQA
    QColor, QImage, QMatrix4x4, QPainter, QStandardItem, QVector3D)
from cutienator.QtWidgets import QApplication, QComboBox, QSpinBox  # NOQA
from cutienator.cute import PlainValue, Property, Signal, Slot  # NOQA


class Whole:
  """A whole number, as 'numpy.int64' is one: no int, but '__index__'."""

  def __init__(self, held: int) -> None:
    self.held = held

  def __index__(self) -> int:
    return self.held


class Real:
  """A number with a fraction, as 'numpy.float32' is one."""

  def __init__(self, held: float) -> None:
    self.held = held

  def __float__(self) -> float:
    return self.held


class One:
  """One number of an array, which says so by its shape, as 'numpy.bool_'."""

  shape = ()

  def __init__(self, held: Any) -> None:
    self.held = held

  def item(self) -> Any:
    """What Python makes of it."""
    return self.held


class Grid:
  """An array of a library, of any number of rows."""

  def __init__(self, *held: Any) -> None:
    self.held = held
    rows = held and isinstance(held[0], tuple)
    self.shape = (len(held), len(held[0])) if rows else (len(held),)

  def __len__(self) -> int:
    return len(self.held)

  def __float__(self) -> float:
    return float(self.held[0])

  def tolist(self) -> list:
    """The lists of Python."""
    return [[*one] if isinstance(one, tuple) else one for one in self.held]


class Teller(QObject):
  """Tells and hears."""

  whole = Signal(int)
  real = Signal(float)
  many = Signal(list)
  thing = Signal(object)

  def __init__(self) -> None:
    super().__init__()
    self.heard = []  # type: list
    self.count = 0
    for name in ('whole', 'real', 'many', 'thing'):
      getattr(self, name).connect(self.heard.append)

  @Property(int)
  def number(self) -> int:
    """A whole number."""
    return self.count

  @number.setter
  def number(self, value: int) -> None:
    self.count = value


class TestNumbers(TestCase):
  """What stands for a number."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication([])

  def test_arguments(self) -> None:
    """Every function takes them; the form is that of the plain number."""
    i, f = Whole(3), Real(1.5)
    self.assertEqual(QPoint(i, i), QPoint(3, 3))
    self.assertEqual(QPointF(f, i), QPointF(1.5, 3))
    self.assertEqual(QRect(i, 1, i, 2), QRect(3, 1, 3, 2))
    self.assertEqual(QColor(i, i, i), QColor(3, 3, 3))
    self.assertEqual(QVector3D(f, f, f), QVector3D(1.5, 1.5, 1.5))
    self.assertEqual(QPointF(Decimal('1.5'), 1), QPointF(1.5, 1))
    self.assertEqual(QPointF(Fraction(1, 2), 1), QPointF(.5, 1))
    self.assertEqual(QPointF(One(2.5), One(2)), QPointF(2.5, 2))
    spin = QSpinBox()
    spin.setRange(0, Whole(50))
    spin.setValue(Whole(40))
    self.assertEqual(spin.value(), 40)
    spin.setVisible(One(False))
    self.assertFalse(spin.isVisible())
    timer = QTimer()
    timer.setInterval(Whole(70))
    self.assertEqual(timer.interval(), 70)
    image = QImage(4, 4, QImage.Format.Format_ARGB32)
    image.fill(0)
    painter = QPainter(image)
    painter.setOpacity(Real(1.))
    painter.fillRect(Whole(1), Whole(1), Whole(2), Whole(2), QColor('red'))
    painter.end()
    self.assertEqual(image.pixelColor(One(1), One(2)), QColor('red'))

  def test_never_made_whole(self) -> None:
    """A fraction is refused where 1.5 is, and the refusal shows what was
    handed over."""
    with self.assertRaises(TypeError) as caught:
      QPoint(Real(1.5), 0)
    self.assertIn('Real', str(caught.exception))
    for wrong in (Grid(1.), 'one', object(), None):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          QPointF(wrong, 1)

  def test_only_itself(self) -> None:
    """What Qt has a number for goes on being that alone."""
    keys = QKeyCombination(Qt.Key.Key_A)
    self.assertIs(PlainValue.ofNumber(keys), keys)
    self.assertIs(
        PlainValue.ofNumber(Qt.Key.Key_A), Qt.Key.Key_A)
    with self.assertRaises(TypeError):
      QPoint(keys, 0)
    for same in (3, 1.5, True, 'a', b'a', None, [1], (1,)):
      self.assertIs(PlainValue.ofNumber(same), same)

  def test_items(self) -> None:
    """In a list of Qt, and in a QVariant, which Qt can show then."""
    self.assertEqual([*QList[int]([Whole(3), 4])], [3, 4])
    self.assertEqual([*QList[float]([Real(1.5), Whole(4)])], [1.5, 4.0])
    self.assertEqual(QVariant(Whole(3)).value(), 3)
    item = QStandardItem()
    item.setData(Whole(3), Qt.ItemDataRole.DisplayRole)
    self.assertEqual(item.text(), '3')
    combo = QComboBox()
    combo.addItem('one', Real(1.5))
    self.assertEqual(combo.itemData(0).value(), 1.5)

  def test_signals(self) -> None:
    """Told as the number the form names; as itself through 'object'."""
    teller = Teller()
    teller.whole.emit(Whole(3))
    teller.real.emit(Real(1.5))
    teller.real.emit(Whole(2))
    teller.many.emit(Grid(1, 2))
    thing = Whole(9)
    teller.thing.emit(thing)
    self.assertEqual(teller.heard[:4], [3, 1.5, 2.0, [1, 2]])
    self.assertIs(teller.heard[4], thing)
    with self.assertRaises(TypeError):
      teller.whole.emit(Real(1.5))
    self.assertTrue(teller.setProperty('number', Whole(8)))
    self.assertEqual(teller.number, 8)
    spin, heard = QSpinBox(), []
    spin.valueChanged[int].connect(heard.append)
    spin.valueChanged[int].emit(Whole(5))
    self.assertEqual(heard, [5])

  def test_numpy(self) -> None:
    """The numbers of numpy itself."""
    try:
      import numpy
    except ImportError:
      raise SkipTest('numpy is not here')
    x, y = numpy.array([10, 20])
    self.assertEqual(QPoint(x, y), QPoint(10, 20))
    f = numpy.float32(1.5)
    self.assertEqual(QPointF(f, numpy.uint8(2)), QPointF(1.5, 2))
    self.assertEqual(QPointF(1, 2) * f, QPointF(1.5, 3))
    spin = QSpinBox()
    spin.setEnabled(numpy.bool_(False))
    self.assertFalse(spin.isEnabled())
    model = QRangeModel(numpy.arange(6).reshape(3, 2))
    self.assertEqual((model.rowCount(), model.columnCount()), (3, 2))


class TestLists(TestCase):
  """What stands for a list."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication([])

  def test_taken(self) -> None:
    """What holds a number of things in an order."""
    for given in ({'a': 1, 'b': 2}.keys(), collections.deque('ab'),
                  Grid('a', 'b'), dict(x='a', y='b').values()):
      with self.subTest(given=type(given).__name__):
        combo = QComboBox()
        combo.addItems(given)
        self.assertEqual(
            [combo.itemText(0), combo.itemText(1), combo.count()],
            ['a', 'b', 2])
    model = QRangeModel(Grid((1, 2), (3, 4), (5, 6)))
    self.assertEqual((model.rowCount(), model.columnCount()), (3, 2))
    self.assertEqual(QRangeModel(range(4)).rowCount(), 4)
    self.assertEqual(QRangeModel(array.array('d', [1, 2])).rowCount(), 2)

  def test_refused(self) -> None:
    """A set has no order and an iterator no length; a long range handed
    over by mistake is refused at once."""
    combo = QComboBox()
    for wrong in ({'a', 'b'}, iter(['a']), (one for one in 'ab'),
                  itertools.count(), 'ab', 5, {'a': 1}, range(2)):
      with self.subTest(wrong=type(wrong).__name__):
        with self.assertRaises(TypeError):
          combo.addItems(wrong)
    self.assertEqual(combo.count(), 0)
    with self.assertRaises(TypeError):
      combo.setEditText(range(10 ** 12))


class TestMemory(TestCase):
  """What 'read' gives is memory too."""

  def test_read(self) -> None:
    """Qt reads the bytes of a QByteArray, and no more than there are."""
    numbers = array.array('f', range(16))
    held = QByteArray(numbers.tobytes())
    self.assertEqual(
        QMatrix4x4(held).data(), QMatrix4x4(numbers).data())
    with self.assertRaises(ValueError):
      QMatrix4x4(QByteArray(b'abc'))

  def test_written(self) -> None:
    """Qt writes into it, and into no other that had the same bytes."""
    held = QByteArray(bytes(64))
    other = QByteArray(held)
    QMatrix4x4().copyDataTo(held)
    self.assertEqual(
        array.array('f', bytes(held)).tolist(), QMatrix4x4().data())
    self.assertEqual(bytes(other), bytes(64))
    with self.assertRaises(ValueError):
      QMatrix4x4().copyDataTo(QByteArray(b'abc'))


class TestSlots(TestCase):
  """A function called by its name."""

  def test_size(self) -> None:
    """The size of an array, as numpy gives it."""

    class Taker(QObject):
      """Takes a number."""

      @Slot(int)
      def take(self, number: int) -> None:
        """Holds it."""
        self.held = number

    taker = Taker()
    teller = Teller()
    teller.whole.connect(taker.take)
    teller.whole.emit(One(6))
    self.assertEqual(taker.held, 6)
    self.assertEqual(QSize(*map(Whole, (2, 3))), QSize(2, 3))
