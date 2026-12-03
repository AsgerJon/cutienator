"""
TestDBusTypes tests 'DBusTypes': the type hints of Python as the types
of D-Bus, and values read back by their hints.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, Dict, List, Tuple

from worktoy.work_test import BaseTest

from cutienator.cute import qint32, quint8, quint32
from cutienator.QtDBus import QDBusObjectPath, QDBusUnixFileDescriptor
from cutienator.QtDBus._d_bus_types import DBusTypes


class TestDBusTypes(BaseTest):
  """Signatures, fits, reading, and the values a method gives back."""

  def test_signatures(self) -> None:
    """Each hint as D-Bus writes it."""
    for hint, signature in (
        (int, 'x'), (quint32, 'u'), (qint32, 'i'), (bool, 'b'),
        (float, 'd'), (str, 's'), (bytes, 'ay'), (QDBusObjectPath, 'o'),
        (Any, 'v'), (List[str], 'as'), (list, 'av'), (dict, 'a{sv}'),
        (Dict[str, Any], 'a{sv}'), (Dict[int, List[str]], 'a{xas}'),
        (List[Tuple[qint32, qint32, bytes]], 'a(iiay)'),
        (Tuple[str, quint8], '(sy)'), (Tuple[int, ...], 'ax')):
      with self.subTest(hint=hint):
        self.assertEqual(DBusTypes.signatureOf(hint), signature)
    for wrong in (set, Dict[List[str], int], Tuple[()]):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          DBusTypes.signatureOf(wrong)

  def test_hints_of_signatures(self) -> None:
    """Each signature of D-Bus as a hint, and back to itself."""
    for signature in ('y', 'b', 'n', 'q', 'i', 'u', 'x', 't', 'd', 's',
                      'o', 'g', 'v', 'h', 'ay', 'as', 'ax', 'a{sv}',
                      'a{xas}', 'a(iiay)', '(sy)', 'aa{sv}',
                      '(sa(iiay)ss)'):
      with self.subTest(signature=signature):
        hint = DBusTypes.hintOf(signature)
        self.assertEqual(DBusTypes.signatureOf(hint), signature)
    self.assertIs(DBusTypes.hintOf('u'), quint32)
    self.assertEqual(DBusTypes.hintOf('a(iiay)'),
                     List[Tuple[qint32, qint32, bytes]])
    for wrong in ('', 'z', '(', 'a'):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeError):
          DBusTypes.hintOf(wrong)

  def test_open_files(self) -> None:
    """An open file fits as a file of Python or its descriptor."""
    import sys
    fits = DBusTypes.fits
    self.assertEqual(DBusTypes.signatureOf(QDBusUnixFileDescriptor), 'h')
    self.assertTrue(fits(sys.stdout, QDBusUnixFileDescriptor))
    self.assertTrue(fits(3, QDBusUnixFileDescriptor))
    self.assertFalse(fits(-1, QDBusUnixFileDescriptor))
    self.assertFalse(fits('file', QDBusUnixFileDescriptor))

  def test_fits(self) -> None:
    """A value fits its hint all the way in."""
    fits = DBusTypes.fits
    self.assertTrue(fits([(1, 2, b'x')], List[Tuple[qint32, qint32,
                                                    bytes]]))
    self.assertFalse(fits([(1, 2)], List[Tuple[qint32, qint32, bytes]]))
    self.assertFalse(fits(-1, quint32))
    self.assertFalse(fits(True, int))
    self.assertTrue(fits(2, float))
    self.assertTrue(fits('/a/b', QDBusObjectPath))
    self.assertTrue(fits({'a': [1]}, dict))
    self.assertFalse(fits({1: 'a'}, dict))
    self.assertTrue(fits(object(), Any))

  def test_reading(self) -> None:
    """Plain values made what their hints name."""
    read = DBusTypes._readAs
    self.assertEqual(read([[1, 2, [1, 2]]],
                          List[Tuple[qint32, qint32, bytes]]),
                     [(1, 2, b'\x01\x02')])
    self.assertEqual(read({'1': ['a']}, Dict[int, List[str]]),
                     {1: ['a']})
    self.assertEqual(read(['a', 3], Tuple[str, quint8]), ('a', 3))
    path = read('/a', QDBusObjectPath)
    self.assertEqual(path.path(), '/a')

  def test_outputs(self) -> None:
    """What a method gives back, by its return hint."""
    self.assertEqual(DBusTypes.outputsOf(None), [])
    self.assertEqual(DBusTypes.outputsOf(int), [int])
    self.assertEqual(DBusTypes.outputsOf(Tuple[str, str]), [str, str])
    self.assertEqual(DBusTypes.outputsOf(Tuple[Tuple[str, int]]),
                     [Tuple[str, int]])
    self.assertEqual(DBusTypes.outputsOf(Tuple[int, ...]),
                     [Tuple[int, ...]])
