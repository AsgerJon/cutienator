"""
TestCuteCuteValue tests 'CuteValue': values of Qt turned into values of
Python and back, and the types of Python a signal or slot names.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Dict, List

from worktoy.work_test import BaseTest

from cutienator.cute import CuteValue
from cutienator.QtCore import QByteArray, QStringList, QVariant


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
