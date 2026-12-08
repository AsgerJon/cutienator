"""
TestLedgerByHandConvNumbers tests the conversion operators of QtCore
written by hand on 2026-12-07 for the ledger, group "conv-numbers": the
whole numbers of QFlag, QIncompatibleFlag, QHashSeed, QKeyCombination and
QSocketDescriptor ('__int__', '__index__'), the float of qfloat16
('__float__'), the bool of QMetaObject.Connection ('__bool__'), the meta
object of QMetaObject.SuperData (QMetaObject.__cast_as__), and the
orderings Qt::strong_ordering, Qt::weak_ordering and QPartialOrdering make
of themselves (Qt.partial_ordering and Qt.weak_ordering, made of them and
taken in their place). They run against the real target files. Where a
check stands on a ritual written by hand on 2026-12-07, which the target
files here do not have yet, it is skipped, saying so: the four horsemen
build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
import operator
import os
import sys
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestLedgerByHandConvNumbers(BaseTest):
  """The conversion operators of group conv-numbers, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
    cls.app = _app()

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  #  QFlag, QIncompatibleFlag

  def test_q_flag_int(self) -> None:
    """A QFlag is its number wherever Python takes a whole number."""
    from cutienator.QtCore import QFlag
    self.assertEqual(int(QFlag(-5)), -5)
    self.assertEqual(int(QFlag(0)), 0)
    self.assertEqual(int(QFlag(2 ** 31 - 1)), 2 ** 31 - 1)
    self.assertEqual(int(QFlag(-2 ** 31)), -2 ** 31)
    self.assertEqual(operator.index(QFlag(7)), 7)
    self.assertEqual(hex(QFlag(255)), '0xff')
    self.assertEqual(['a', 'b', 'c'][QFlag(2)], 'c')
    self.assertIsInstance(int(QFlag(3)), int)

  def test_q_incompatible_flag_int(self) -> None:
    """A QIncompatibleFlag is its number, as 'operator int()' gives."""
    from cutienator.QtCore import QIncompatibleFlag
    self.assertEqual(int(QIncompatibleFlag(7)), 7)
    self.assertEqual(int(QIncompatibleFlag(-1)), -1)
    self.assertEqual(operator.index(QIncompatibleFlag(0x40)), 0x40)
    self.assertEqual(bin(QIncompatibleFlag(5)), '0b101')

  #  QHashSeed

  #  QKeyCombination

  def test_q_key_combination_int(self) -> None:
    """A QKeyCombination is the key and the modifiers in one number."""
    from cutienator.QtCore import QKeyCombination, Qt
    combination = QKeyCombination(
        Qt.KeyboardModifier.ControlModifier, Qt.Key.Key_A)
    self.assertEqual(int(combination), 0x04000041)
    self.assertEqual(int(combination), combination.toCombined())
    self.assertEqual(operator.index(combination), 0x04000041)
    plain = QKeyCombination(Qt.Key.Key_Escape)
    self.assertEqual(int(plain), 0x01000000)

  #  QSocketDescriptor

  def test_q_socket_descriptor_int(self) -> None:
    """A QSocketDescriptor is the descriptor wherever Python takes a whole
    number, -1 for none."""
    from cutienator.QtCore import QSocketDescriptor
    self.assertEqual(self._orSkip(lambda: int(QSocketDescriptor(5))), 5)
    self.assertEqual(int(QSocketDescriptor()), -1)
    self.assertEqual(int(QSocketDescriptor(-1)), -1)
    self.assertEqual(operator.index(QSocketDescriptor(9)), 9)
    if sys.platform == 'win32':
      return
    #  On Linux and macOS the descriptor is a file descriptor of the
    #  system, which Python's own functions take as it is.
    reading, writing = os.pipe()
    try:
      descriptor = QSocketDescriptor(reading)
      self.assertTrue(descriptor.isValid())
      self.assertEqual(int(descriptor), reading)
      self.assertEqual(os.fstat(descriptor).st_ino,
                       os.fstat(reading).st_ino)
    finally:
      os.close(reading)
      os.close(writing)

  #  qfloat16

  def test_qfloat16_float(self) -> None:
    """A qfloat16 is its number as a float, without loss."""
    from cutienator.QtCore import qfloat16
    self.assertEqual(self._orSkip(lambda: float(qfloat16(1.5))), 1.5)
    self.assertEqual(float(qfloat16(-2.0)), -2.0)
    #  The nearest qfloat16 of 0.1, and the largest finite one.
    self.assertEqual(float(qfloat16(0.1)), 0.0999755859375)
    self.assertEqual(float(qfloat16(65504.0)), 65504.0)
    self.assertEqual(float(qfloat16(float('inf'))), float('inf'))
    self.assertTrue(math.isnan(float(qfloat16(float('nan')))))
    self.assertTrue(math.isclose(qfloat16(0.5), 0.5))
    self.assertIsInstance(float(qfloat16(3.0)), float)

  #  QMetaObject.Connection

  def test_connection_bool(self) -> None:
    """A connection is True while it is valid, as 'if (connection)' says
    in C++: made by 'connect', not empty, not disconnected."""
    from cutienator.QtCore import QMetaObject, QObject
    sender, receiver = QObject(), QObject()
    made = QObject.connect(
        sender, '2objectNameChanged(QString)', receiver, '1deleteLater()')
    self.assertIsInstance(made, QMetaObject.Connection)
    self.assertTrue(self._orSkip(lambda: bool(made)))
    self.assertFalse(bool(QMetaObject.Connection()))
    self.assertTrue(QObject.disconnect(made))
    self.assertFalse(bool(made))
    if made:
      self.fail('a disconnected connection is false')

  #  QMetaObject.SuperData

  def test_super_data_meta_object(self) -> None:
    """A SuperData is taken where a QMetaObject is, as the very meta
    object it stands for."""
    from cutienator.QtCore import QMetaObject, QObject, QTimer
    from worktoy.waitaminute.dispatch import DispatchException
    timer = QMetaObject.staticMetaObject(QTimer)
    plain = QMetaObject.staticMetaObject(QObject)
    superData = QMetaObject.SuperData(timer.superClass())
    found = self._orSkip(lambda: QMetaObject.__cast_as__(superData))
    self.assertIsInstance(found, QMetaObject)
    self.assertEqual(found.className(), 'QObject')
    #  Qt's 'inherits' compares addresses: a copy would not be found.
    self.assertTrue(timer.inherits(superData))
    self.assertFalse(plain.inherits(QMetaObject.SuperData(timer)))
    self.assertTrue(timer.inherits(QMetaObject.SuperData(timer)))
    #  Anything else is no meta object, and one standing for none is
    #  refused: None is given there.
    self.assertIs(QMetaObject.__cast_as__(5), NotImplemented)
    self.assertIs(QMetaObject.__cast_as__(None), NotImplemented)
    #  A meta object itself, as worktoy hands one of a class built on
    #  QMetaObject, is given as it is.
    self.assertIs(QMetaObject.__cast_as__(plain), plain)
    self.assertIs(
        QMetaObject.__cast_as__(QMetaObject.SuperData()), NotImplemented)
    with self.assertRaises(DispatchException):
      timer.inherits(QMetaObject.SuperData())

  #  Qt::strong_ordering, Qt::weak_ordering, QPartialOrdering

  def test_ordering_constants(self) -> None:
    """Qt's public constants of the orderings are class values of their
    classes, each equal to itself and to no other (since 2026-12-08: the
    constructor Qt makes them with is its private one)."""
    from cutienator.QtCore import QPartialOrdering, Qt
    for cls, names in (
        (Qt.partial_ordering, ('less', 'equivalent', 'greater',
                               'unordered')),
        (Qt.weak_ordering, ('less', 'equivalent', 'greater')),
        (Qt.strong_ordering, ('less', 'equivalent', 'equal', 'greater')),
        (QPartialOrdering, ('Less', 'Equivalent', 'Greater', 'Unordered',
                            'less', 'equivalent', 'greater',
                            'unordered'))):
      for name in names:
        value = getattr(cls, name)
        self.assertIsInstance(value, cls)
        self.assertTrue(value == getattr(cls, name))
      for one in ('less', 'greater'):
        other = 'greater' if one == 'less' else 'less'
        self.assertFalse(getattr(cls, one) == getattr(cls, other))
    strong = Qt.strong_ordering
    self.assertTrue(strong.equal == strong.equivalent)
    self.assertTrue(QPartialOrdering.Less == QPartialOrdering.less)
    self.assertFalse(
        Qt.partial_ordering.unordered == Qt.partial_ordering.less)

  def test_strong_ordering_to_partial_ordering(self) -> None:
    """Qt.partial_ordering of a Qt.strong_ordering is the same order."""
    from cutienator.QtCore import Qt
    for name, wanted in (('less', 'less'), ('equivalent', 'equivalent'),
                         ('equal', 'equivalent'), ('greater', 'greater')):
      made = Qt.partial_ordering(getattr(Qt.strong_ordering, name))
      self.assertIsInstance(made, Qt.partial_ordering)
      self.assertFalse(made == Qt.partial_ordering.unordered)
      self.assertTrue(made == getattr(Qt.partial_ordering, wanted))

  def test_strong_ordering_to_weak_ordering(self) -> None:
    """Qt.weak_ordering of a Qt.strong_ordering is the same order."""
    from cutienator.QtCore import Qt
    made = Qt.weak_ordering(Qt.strong_ordering.less)
    self.assertIsInstance(made, Qt.weak_ordering)
    self.assertTrue(made == Qt.weak_ordering.less)
    self.assertFalse(made == Qt.weak_ordering.greater)

  def test_weak_ordering_to_partial_ordering(self) -> None:
    """Qt.partial_ordering of a Qt.weak_ordering is the same order."""
    from cutienator.QtCore import Qt
    made = Qt.partial_ordering(Qt.weak_ordering.greater)
    self.assertTrue(made == Qt.partial_ordering.greater)

  def test_q_partial_ordering_to_partial_ordering(self) -> None:
    """Qt.partial_ordering of a QPartialOrdering is the same order, the
    unordered one with it."""
    from cutienator.QtCore import QPartialOrdering, Qt
    made = Qt.partial_ordering(QPartialOrdering.Greater)
    self.assertTrue(made == Qt.partial_ordering.greater)
    made = Qt.partial_ordering(QPartialOrdering.Unordered)
    self.assertTrue(made == Qt.partial_ordering.unordered)
    self.assertFalse(made == Qt.partial_ordering.greater)

  def test_orderings_taken_in_place(self) -> None:
    """A call taking a Qt.partial_ordering or a Qt.weak_ordering takes
    the orderings C++ converts to it, made of them by the operators; the
    way back, which C++ has no operator for, is refused."""
    from cutienator.QtCore import QPartialOrdering, Qt
    from cutienator.cute._cute_space import CuteSpace
    from worktoy.waitaminute.dispatch import DispatchException
    strong = Qt.strong_ordering.equal
    weak = Qt.weak_ordering.less
    partial = QPartialOrdering.Greater
    for given, wanted, order in (
        (strong, Qt.partial_ordering, Qt.partial_ordering.equivalent),
        (weak, Qt.partial_ordering, Qt.partial_ordering.less),
        (partial, Qt.partial_ordering, Qt.partial_ordering.greater),
        (strong, Qt.weak_ordering, Qt.weak_ordering.equivalent)):
      made, changed = CuteSpace._fitImplicit(wanted, given)
      self.assertIsInstance(made, wanted)
      self.assertTrue(changed)
      self.assertTrue(made == order)
    self.assertIsNone(CuteSpace._fitImplicit(Qt.strong_ordering, weak))
    self.assertIsNone(CuteSpace._fitImplicit(
        Qt.weak_ordering, Qt.partial_ordering(weak)))
    with self.assertRaises(DispatchException):
      Qt.weak_ordering(Qt.partial_ordering(weak))
    with self.assertRaises(DispatchException):
      Qt.strong_ordering(weak)
