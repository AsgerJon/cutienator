"""
TestCuteProperty tests 'Property': a property of Python with a type.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.cute import Property

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


class _Holder:
  """Properties written each way."""

  @Property(str)
  def name(self) -> str:
    """Written with its type."""
    return 'holder'

  @Property
  def count(self) -> int:
    """Typed by its return hint."""
    return getattr(self, 'counted', 0)

  @count.setter
  def count(self, value: int) -> None:
    self.counted = value

  def _getLoud(self) -> bool:
    return True

  loud = Property(bool, _getLoud)

  @Property
  def untyped(self):
    """No type anywhere."""


class TestCuteProperty(BaseTest):
  """Types, setters, watching, and what a class has."""

  def test_types(self) -> None:
    """The type written, else the return hint; none raises."""
    props = Property.findProperties(_Holder)
    self.assertEqual([*props], ['name', 'count', 'loud', 'untyped'])
    self.assertIs(props['name'].getPropertyType(), str)
    self.assertIs(props['count'].getPropertyType(_Holder), int)
    self.assertIs(props['loud'].getPropertyType(), bool)
    with self.assertRaises(TypeError):
      props['untyped'].getPropertyType()
    self.assertTrue(props['count'].isWritable())
    self.assertFalse(props['name'].isWritable())

  def test_plain_property(self) -> None:
    """Read and set as any property of Python."""
    holder = _Holder()
    self.assertEqual(holder.name, 'holder')
    holder.count = 3
    self.assertEqual(holder.count, 3)
    with self.assertRaises(AttributeError):
      holder.name = 'other'

  def test_watching(self) -> None:
    """A watcher hears each set of the property of its object only."""
    holder, other = _Holder(), _Holder()
    heard = []  # type: List[Any]
    prop = Property.findProperties(_Holder)['count']

    def watcher(name: str, instance: Any) -> None:
      heard.append((name, instance))

    prop.watch(holder, watcher)
    holder.count = 1
    other.count = 2
    prop.unwatch(holder, watcher)
    holder.count = 3
    self.assertEqual(heard, [('count', holder)])

  def test_notify(self) -> None:
    """With 'notify', each emission of the signal tells the watchers,
    and setting tells nothing more; the object can still go; anything
    but a signal is refused."""
    import gc
    import sys
    import weakref
    from worktoy.waitaminute import TypeException
    from cutienator.cute import Signal
    from cutienator.QtCore import QCoreApplication, QObject
    if QCoreApplication.instance() is None:
      QCoreApplication(sys.argv[:1])

    class Player(QObject):
      """A status changing with no setter, and one with."""
      statusChanged = Signal()

      def __init__(self) -> None:
        QObject.__init__(self)
        self.status = 'Stopped'

      @Property(str, notify=statusChanged)
      def PlaybackStatus(self) -> str:
        return self.status

      @PlaybackStatus.setter
      def PlaybackStatus(self, value: str) -> None:
        self.status = value
        self.statusChanged.emit()

    player = Player()
    prop = Property.findProperties(Player)['PlaybackStatus']
    self.assertIs(prop.getNotify(), vars(Player)['statusChanged'])
    heard = []  # type: List[Any]

    def watcher(name: str, instance: Any) -> None:
      heard.append(name)

    prop.watch(player, watcher)
    player.status = 'Playing'
    player.statusChanged.emit()
    player.PlaybackStatus = 'Paused'
    self.assertEqual(heard, ['PlaybackStatus', 'PlaybackStatus'])
    prop.unwatch(player, watcher)
    player.statusChanged.emit()
    self.assertEqual(len(heard), 2)
    prop.watch(player, watcher)
    held = weakref.ref(player)
    del player
    gc.collect()
    self.assertIsNone(held())
    with self.assertRaises(TypeException):
      Property(str, notify='statusChanged')

  @unittest.skipIf(sys.version_info < (3, 14), 'hints read on demand')
  def test_hint_read_on_demand(self) -> None:
    """From Python 3.14 on, in a module reading its hints on demand, a
    return hint naming the class of the property is read, and one naming
    nothing made raises TypeError, not NameError (finding 82 of the
    review of 2026-12-12)."""
    source = ('class Holder:\n'
              '  @Property\n'
              '  def me(self) -> Holder:\n'
              '    return self\n'
              '  @Property\n'
              '  def lost(self) -> NothingNamedSo:\n'
              '    return None\n')
    space = {'Property': Property}
    exec(compile(source, '<holder>', 'exec', dont_inherit=True), space)
    holder = space['Holder']
    props = Property.findProperties(holder)
    self.assertIs(props['me'].getPropertyType(holder), holder)
    with self.assertRaises(TypeError):
      props['lost'].getPropertyType(holder)
