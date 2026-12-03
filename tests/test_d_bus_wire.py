"""
TestDBusWire tests 'DBusWire': values written by their D-Bus types for
the carrier, read back in exactly those types, and messages framed.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, Dict, List, Tuple

from worktoy.work_test import BaseTest

from cutienator.cute import qint32, quint8, quint32
from cutienator.QtDBus import QDBusObjectPath, QDBusUnixFileDescriptor
from cutienator.QtDBus._d_bus_typed import DBusTyped
from cutienator.QtDBus._d_bus_wire import DBusWire


class TestDBusWire(BaseTest):
  """Each type there and back, variants, files refused, frames."""

  def test_there_and_back(self) -> None:
    """Values of each type of D-Bus, written and read back."""
    for value, hint in (
        (True, bool), (-5, int), (7, quint32), (0.5, float), ('text', str),
        (b'\x00\xff', bytes), (['a', 'b'], List[str]),
        ([(2, 1, b'\x01')], List[Tuple[qint32, qint32, bytes]]),
        (('hi', 3), Tuple[str, quint8]), ({1: ['x']}, Dict[int, List[str]]),
        ({'a': 1, 'b': 'two', 'c': [1.5]}, dict), ([1, 'two'], list)):
      with self.subTest(hint=hint):
        wire = DBusWire.toWire(value, hint)
        self.assertEqual(DBusWire.fromWire(wire, hint), value)

  def test_object_paths_and_variants(self) -> None:
    """An object path as its text; a variant with its signature."""
    path = DBusWire.fromWire(
        DBusWire.toWire(QDBusObjectPath('/a/b'), QDBusObjectPath),
        QDBusObjectPath)
    self.assertEqual(path.path(), '/a/b')
    wire = DBusWire.toWire(DBusTyped(5, quint32), Any)
    self.assertEqual(wire, {'sig': 'u', 'value': 5})
    self.assertEqual(DBusWire.fromWire(wire, Any), 5)
    self.assertEqual(DBusWire.toWire(True, Any)['sig'], 'b')
    self.assertEqual(DBusWire.toWire(['a'], Any)['sig'], 'as')

  def test_files_refused(self) -> None:
    """An open file goes over D-Bus only."""
    with self.assertRaises(TypeError):
      DBusWire.toWire(3, QDBusUnixFileDescriptor)

  def test_frames(self) -> None:
    """Messages framed, read back whole, a part kept for later."""
    one = DBusWire.frame({'kind': 'call', 'id': 1})
    two = DBusWire.frame({'kind': 'reply', 'id': 1, 'args': ['x']})
    messages, rest = DBusWire.readFrames(one + two[:5])
    self.assertEqual(messages, [{'kind': 'call', 'id': 1}])
    messages, rest = DBusWire.readFrames(rest + two[5:])
    self.assertEqual(messages, [{'kind': 'reply', 'id': 1, 'args': ['x']}])
    self.assertEqual(rest, b'')
    message = DBusWire.writeValues([7, 'a'], [quint32, str])
    self.assertEqual(message['sigs'], ['u', 's'])
    self.assertEqual(DBusWire.readValues(message), [7, 'a'])
