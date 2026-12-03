"""
TestCuteCuteNumber tests the sized whole numbers, as 'quint32'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from worktoy.work_test import BaseTest

from cutienator.cute import (CuteNumber, qint16, qint32, qint64, quint8,
                             quint16, quint32, quint64)


class TestCuteCuteNumber(BaseTest):
  """Sizes, ranges, how they show, and what they are for Qt and D-Bus."""

  def test_sizes(self) -> None:
    """Each holds its range, and refuses past it."""
    for kind, least, most, letter in (
        (quint8, 0, 255, 'y'), (qint16, -32768, 32767, 'n'),
        (quint16, 0, 65535, 'q'), (qint32, -2 ** 31, 2 ** 31 - 1, 'i'),
        (quint32, 0, 2 ** 32 - 1, 'u'), (qint64, -2 ** 63, 2 ** 63 - 1, 'x'),
        (quint64, 0, 2 ** 64 - 1, 't')):
      with self.subTest(kind=kind.__name__):
        self.assertEqual(kind(least), least)
        self.assertEqual(kind(most), most)
        self.assertEqual(kind.__dbus_letter__, letter)
        with self.assertRaises(OverflowError):
          kind(most + 1)
        with self.assertRaises(OverflowError):
          kind(least - 1)
        self.assertTrue(kind.holds(most))
        self.assertFalse(kind.holds(True))
        self.assertFalse(kind.holds(1.0))

  def test_an_int(self) -> None:
    """It is an int, shows its size in 'repr', and its number in
    'str'."""
    number = quint32(5)
    self.assertIsInstance(number, int)
    self.assertEqual(number + 1, 6)
    self.assertEqual(repr(number), 'quint32(5)')
    self.assertEqual(str(number), '5')
    with self.assertRaises(TypeError):
      quint32(1.5)
    with self.assertRaises(TypeError):
      CuteNumber(1)
