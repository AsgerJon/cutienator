"""
Ledger P233: what two QVariants hold is compared by '<', '<=', '>' and '>=',
as in the 'lessThan' of a program; and an ordering of Qt is compared with 0,
as C++ has 'QVariant::compare(a, b) < 0'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import datetime
import importlib
import math
import operator
import os
from importlib.util import find_spec
from typing import Any
from unittest import TestCase, skipIf

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QDate, QModelIndex, QPartialOrdering  # NOQA
from cutienator.QtCore import QSortFilterProxyModel, Qt, QUrl  # NOQA
from cutienator.QtCore import QVariant  # NOQA
from cutienator.QtGui import QColor, QStandardItemModel  # NOQA
from cutienator.QtGui import QTransform  # NOQA
from cutienator.QtWidgets import QApplication, QTreeWidget  # NOQA
from cutienator.QtWidgets import QTreeWidgetItem  # NOQA

SIGNS = (operator.lt, operator.le, operator.gt, operator.ge)


class Proxy(QSortFilterProxyModel):
  """Sorts by what the cells hold."""

  def lessThan(self, left: QModelIndex, right: QModelIndex) -> bool:
    """As a program writes it."""
    return left.data() < right.data()


class Row(QTreeWidgetItem):
  """A row that sorts by a number, not by its text."""

  def __lt__(self, other: Any) -> bool:
    role = Qt.ItemDataRole.UserRole
    return self.data(0, role) < other.data(0, role)


class TestOrderOfVariants(TestCase):
  """What two QVariants hold, compared."""

  @classmethod
  def setUpClass(cls) -> None:
    """Makes the application."""
    cls.app = QApplication.instance() or QApplication([])

  def test_as_python_compares_what_they_hold(self) -> None:
    """Each pair, on either side a QVariant or the value itself."""
    pairs = ((1, 2), (2, 1), (2, 2), (1, 1.5), (2.0, 2), ('a', 'b'),
             ('b', 'B'), (False, True), ([1, 2], [1, 3]),
             (math.nan, 1.0), (2 ** 40, 3))
    for one, two in pairs:
      for sign in SIGNS:
        wanted = sign(one, two)
        with self.subTest(sign=sign.__name__, one=one, two=two):
          self.assertIs(sign(QVariant(one), QVariant(two)), wanted)
          self.assertIs(sign(QVariant(one), two), wanted)
          self.assertIs(sign(one, QVariant(two)), wanted)

  def test_values_of_qt_and_of_python(self) -> None:
    """Dates of both, and a QUrl."""
    early, late = QDate(2026, 1, 1), QDate(2026, 1, 2)
    self.assertTrue(QVariant(early) < QVariant(late))
    self.assertTrue(QVariant(late) >= early)
    self.assertTrue(early < QVariant(late))
    self.assertTrue(QVariant(QUrl('a')) < QVariant(QUrl('b')))
    one, two = datetime.date(2026, 1, 1), datetime.date(2026, 1, 2)
    self.assertTrue(QVariant.fromValue(one) < QVariant.fromValue(two))
    self.assertTrue(QVariant.fromValue(two) > one)

  def test_what_python_does_not_compare(self) -> None:
    """TypeError names what is held, and not the QVariant."""
    red, blue = QColor('red'), QColor('blue')
    cases = ((QVariant('a'), QVariant(1), "'str' and 'int'"),
             (QVariant(), QVariant(1), "'NoneType' and 'int'"),
             (QVariant.fromValue(red), blue, "'QColor' and 'QColor'"))
    for one, two, said in cases:
      with self.subTest(said=said):
        with self.assertRaises(TypeError) as caught:
          _ = one < two
        self.assertIn(said, str(caught.exception))

  def test_largest_and_sorted(self) -> None:
    """Python's own functions, which ask '<' and '>'."""
    boxes = [QVariant(3), QVariant(7), QVariant(5)]
    self.assertEqual(max(boxes).value(), 7)
    self.assertEqual([box.value() for box in sorted(boxes)], [3, 5, 7])

  def test_sorting_by_a_program(self) -> None:
    """A 'lessThan' and an '__lt__' that compare the data of cells."""
    numbers = [(row * 37) % 50 for row in range(50)]
    model = QStandardItemModel(50, 1)
    tree = QTreeWidget()
    rows = [Row(tree, [str(number)]) for number in numbers]
    for row, number in enumerate(numbers):
      model.setData(model.index(row, 0), number)
      rows[row].setData(0, Qt.ItemDataRole.UserRole, number)
    proxy = Proxy()
    proxy.setSourceModel(model)
    proxy.sort(0)
    tree.sortItems(0, Qt.SortOrder.AscendingOrder)
    self.assertEqual(
        [proxy.index(row, 0).data().value() for row in range(50)],
        list(range(50)))
    self.assertEqual(
        [tree.topLevelItem(row).text(0) for row in range(50)],
        [str(number) for number in range(50)])


  @skipIf(find_spec('numpy') is None, 'numpy is not installed')
  def test_numbers_of_numpy(self) -> None:
    """What '<' of two of them gives is a 'bool' of numpy, and a number of
    rows one of its whole numbers: Qt is handed Python's."""
    numpy = importlib.import_module('numpy')
    role = Qt.ItemDataRole.UserRole

    class ByRole(QSortFilterProxyModel):
      """Sorts by the numbers of the array."""

      def lessThan(self, left: QModelIndex, right: QModelIndex) -> Any:
        """As a program writes it."""
        return left.data(role) < right.data(role)

      def filterAcceptsRow(self, row: int, parent: QModelIndex) -> Any:
        """Leaves out one."""
        return numpy.array([3, 1, 2, 9])[row] < 9

    model = QStandardItemModel(4, 1)
    for row, number in enumerate(numpy.array([3, 1, 2, 9])):
      model.setData(model.index(row, 0), number, role)
    proxy = ByRole()
    proxy.setSourceModel(model)
    proxy.sort(0)
    self.assertEqual(proxy.rowCount(), 3)
    self.assertEqual(
        [int(proxy.index(row, 0).data(role).value()) for row in range(3)],
        [1, 2, 3])

  def test_two_classes_of_one_name(self) -> None:
    """QtGui and Qt3DCore each have a 'QTransform'; a QVariant holds that
    of QtGui."""
    importlib.import_module('cutienator.Qt3DCore')
    found = QVariant(QTransform()).value()
    self.assertIs(type(found), QTransform)


class TestOrderingWithZero(TestCase):
  """Qt's 'ordering < 0' and its like."""

  def _look(self, ordering: Any, sign: int) -> None:
    """Holds each comparison of an ordering with 0 to that of a number."""
    for compare in (*SIGNS, operator.eq, operator.ne):
      with self.subTest(compare=compare.__name__, sign=sign):
        self.assertIs(compare(ordering, 0), compare(sign, 0))
        self.assertIs(compare(0, ordering), compare(0, sign))

  def test_what_compare_gives(self) -> None:
    """'QVariant.compare(a, b) < 0', as Qt's own words have it."""
    for one, two, sign in ((1, 2, -1), (2, 1, 1), (2, 2, 0)):
      self._look(QVariant.compare(QVariant(one), QVariant(two)), sign)

  def test_each_constant(self) -> None:
    """The constants of the four classes."""
    for cls in (QPartialOrdering, Qt.partial_ordering, Qt.weak_ordering,
                Qt.strong_ordering):
      with self.subTest(cls=cls.__name__):
        self._look(cls.less, -1)
        self._look(cls.equivalent, 0)
        self._look(cls.greater, 1)
    self._look(Qt.strong_ordering.equal, 0)

  def test_not_ordered(self) -> None:
    """Of two that cannot be compared only '!= 0' is true."""
    found = QVariant.compare(QVariant('a'), QVariant(1))
    for ordering in (found, QPartialOrdering.Unordered,
                     Qt.partial_ordering.unordered):
      self.assertFalse(any(sign(ordering, 0) for sign in SIGNS))
      self.assertFalse(ordering == 0)
      self.assertTrue(ordering != 0)

  def test_no_other_number(self) -> None:
    """C++ takes the number 0 alone."""
    for other in (1, -1, 0.0, False, '0', None):
      with self.subTest(other=other):
        with self.assertRaises(TypeError):
          _ = QPartialOrdering.less < other
        self.assertFalse(QPartialOrdering.equivalent == other)
