"""
TestCuteProperty tests 'Property': a property of Python with a type.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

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
