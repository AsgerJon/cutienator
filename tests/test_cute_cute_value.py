"""
TestCuteCuteValue tests 'CuteValue': values of Qt turned into values of
Python and back, and the types of Python a signal or slot names.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
from typing import Dict, List

from worktoy.work_test import BaseTest

from cutienator.cute import CuteValue, Signal, quint64
from cutienator.occult import Rituals
from cutienator.QtCore import (QBasicTimer, QByteArray, QHash, QMap,
                               QMutex, QObject, QStringList, QTimer,
                               QVariant)


class TestCuteCuteValue(BaseTest):
  """Kinds, fits, and both ways of turning values."""

  def test_kinds(self) -> None:
    """The type of Qt a type of Python is handed over as."""
    names = {hint: CuteValue.findKind(hint)[0] for hint in (
        bytes, List[str], List[int], List[float], list, dict,
        Dict[str, int])}
    self.assertEqual(names, {
        bytes: 'QByteArray', List[str]: 'QStringList',
        List[int]: 'QList<qlonglong>', List[float]: 'QList<double>',
        list: 'QVariantList', dict: 'QVariantMap',
        Dict[str, int]: 'QVariantMap'})
    for plain in (int, str, float, bool, QVariant):
      self.assertIsNone(CuteValue.findKind(plain))

  def test_fits(self) -> None:
    """A value fits its type, an int a float, a list by its items."""
    self.assertTrue(CuteValue.fits(3, float))
    self.assertFalse(CuteValue.fits(True, float))
    self.assertTrue(CuteValue.fits(['a'], List[str]))
    self.assertFalse(CuteValue.fits(['a', 1], List[str]))
    self.assertTrue(CuteValue.fits({'a': 1}, dict))
    self.assertFalse(CuteValue.fits('a', bytes))
    self.assertIs(CuteValue.baseOf(List[str]), list)

  def test_from_variant(self) -> None:
    """What a QVariant holds, as Python has it."""
    read = CuteValue.fromVariant
    self.assertIs(read(QVariant(True)), True)
    self.assertEqual(read(QVariant(5)), 5)
    self.assertEqual(read(QVariant(0.5)), 0.5)
    self.assertEqual(read(QVariant('text')), 'text')
    self.assertEqual(read(QVariant(QStringList(['a', 'b']))), ['a', 'b'])
    self.assertEqual(read(QVariant(QByteArray(b'ab'))), b'ab')
    self.assertEqual(read('not a variant'), 'not a variant')

  def test_both_ways(self) -> None:
    """A value of Python made a QVariant and read back."""
    for value in (True, 7, 2 ** 40, 0.25, 'text', b'bytes', ['a', 'b'],
                  [1, 'two', 3.0], {'a': 1, 'b': ['x']}):
      with self.subTest(value=value):
        self.assertEqual(
            CuteValue.fromVariant(CuteValue.toVariant(value)), value)
    with self.assertRaises(TypeError):
      CuteValue.toVariant({1: 'not text'})
    with self.assertRaises(TypeError):
      CuteValue.toVariant(object())

  def test_a_number_a_qlonglong_cannot_hold(self) -> None:
    """An int is held as a 'qlonglong', and one it cannot hold is
    refused, never cut down; a 'quint64' holds one up to 2 ** 64 -
    1."""
    for value in (2 ** 63 - 1, -2 ** 63):
      with self.subTest(value=value):
        self.assertEqual(
            CuteValue.fromVariant(CuteValue.toVariant(value)), value)
    for value in (2 ** 63, 2 ** 64 + 5, -2 ** 63 - 1):
      with self.subTest(value=value):
        with self.assertRaises(OverflowError) as caught:
          CuteValue.toVariant(value)
        self.assertIn("'qlonglong'", str(caught.exception))
    large = CuteValue.toVariant(quint64(2 ** 64 - 1))
    self.assertEqual(large.typeName(), 'qulonglong')
    self.assertEqual(CuteValue.fromVariant(large), 2 ** 64 - 1)

  def test_an_object_by_its_address(self) -> None:
    """A QObject is held by its address, as 'QObject *', and comes out
    as itself; a value Qt cannot copy is refused, never an empty
    QVariant."""
    for made in (QObject, QTimer):
      with self.subTest(made=made):
        held = made()
        variant = CuteValue.toVariant(held)
        self.assertTrue(variant.isValid())
        self.assertEqual(variant.typeName(), 'QObject*')
        self.assertIs(variant.value(), held)
    for made in (QMutex, QBasicTimer):
      with self.subTest(made=made):
        with self.assertRaises(TypeError) as caught:
          CuteValue.toVariant(made())
        self.assertIn("Qt has no QVariant of", str(caught.exception))

  def test_maps_of_both_types(self) -> None:
    """A QVariant of a QVariantMap and one of a QVariantHash each give a
    dict, of each value as Python has it, the hash nested too."""
    inner = QHash[str, QVariant]({'n': QVariant(2)})
    mapped = QVariant(QMap[str, QVariant](
        {'a': QVariant(1), 'h': QVariant(inner)}))
    hashed = QVariant(QHash[str, QVariant](
        {'a': QVariant('x'), 'l': QVariant(QStringList(['y']))}))
    self.assertEqual(mapped.typeId(), 8)
    self.assertEqual(hashed.typeId(), 28)
    self.assertEqual(
        CuteValue.fromVariant(mapped), {'a': 1, 'h': {'n': 2}})
    self.assertEqual(CuteValue.fromVariant(hashed), {'a': 'x', 'l': ['y']})
    self.assertEqual(
        CuteValue.fromVariant(QVariant(QHash[str, QVariant]())), {})

  def test_an_object_comes_out_as_itself(self) -> None:
    """A 'QObject *' a QVariant holds gives the cute object, the one the
    program made, as PySide gives it; a null one gives None."""
    for made in (QObject, QTimer):
      with self.subTest(made=made):
        held = made()
        self.assertIs(CuteValue.fromVariant(CuteValue.toVariant(held)),
                      held)
        self.assertIs(CuteValue.toVariant(held).value(), held)
    nothing = ctypes.c_void_p(None)
    address = Rituals.callFrom(
        'QtCore', 'ritual_cute_variant_of', QVariant.__qobject_star__,
        ctypes.addressof(nothing))
    empty = QVariant._cuteOwning(address)
    self.assertEqual(empty.typeName(), 'QObject*')
    self.assertIsNone(CuteValue.fromVariant(empty))
    self.assertIsNone(empty.value())

  def test_an_object_through_a_signal_of_object(self) -> None:
    """A QObject emitted by a signal taking 'object' reaches the slot as
    itself, not as the QVariant holding its address; so does a value of
    Python alone, which Qt has no QVariant of (the ledger's P58)."""

    class Carrier(QObject):
      """Hands anything on."""

      anything = Signal(object)

    carrier = Carrier()
    seen = []  # type: List[object]
    carrier.anything.connect(seen.append)
    timer = QTimer()
    carrier.anything.emit(timer)
    carrier.anything.emit({'a': 1})
    self.assertEqual(len(seen), 2)
    self.assertIs(seen[0], timer)
    self.assertEqual(seen[1], {'a': 1})
    alone = object()
    carrier.anything.emit(alone)
    self.assertIs(seen[2], alone)
