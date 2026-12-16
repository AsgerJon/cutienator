"""
TestCuteProperty tests 'Property': a Field of worktoy with a type, written
as a Field is or as PySide6 has it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.waitaminute.desc import AccessError, ProtectedError
from worktoy.waitaminute.desc import ReadOnlyError, SharedDescriptor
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


def _makeDial() -> type:
  """A class on QObject with a property written as a Field is."""
  from cutienator.QtCore import QObject
  from cutienator.cute import Signal

  class Dial(QObject):
    """With an angle, and a log of what its hooks heard."""
    __angle_value__ = 1.0
    angleChanged = Signal()
    angle = Property(float, notify=angleChanged)
    name = Property()

    def __init__(self) -> None:
      """Makes it."""
      super().__init__()
      self.log = []  # type: List[Any]

    @angle.GET
    def _getAngle(self) -> float:
      """The angle in degrees."""
      return self.__angle_value__

    @angle.SET
    def _setAngle(self, angle: float) -> None:
      """Sets it."""
      self.__angle_value__ = angle
      self.angleChanged.emit()

    @angle.DELETE
    def _dropAngle(self) -> None:
      """Back to the first."""
      self.__angle_value__ = 1.0

    @angle.preSet
    def _beforeSet(self, value: float) -> None:
      """Notes it."""
      self.log.append(('before', value))

    @angle.onSet
    def _afterSet(self, value: float) -> None:
      """Notes it."""
      self.log.append(('after', value))

    @name.GET
    def _getName(self) -> str:
      """Typed by its hint."""
      return 'dial'
  return Dial


class TestCuteProperty(BaseTest):
  """Types, setters, watching, and what a class has."""

  def test_is_a_field(self) -> None:
    """A Property is a Field, and no 'property' of Python."""
    self.assertTrue(issubclass(Property, Field))
    self.assertFalse(issubclass(Property, property))
    self.assertIsInstance(_Holder.name, Property)

  def test_written_as_a_field(self) -> None:
    """'GET', 'SET', 'DELETE' and the hooks, read and set by Python and by
    Qt; the type by the hint of the getter where none is written."""
    Dial = _makeDial()
    dial = Dial()
    self.assertIs(Dial.angle.getPropertyType(), float)
    self.assertIs(Dial.name.getPropertyType(Dial), str)
    self.assertEqual(Dial.angle.__doc__, 'The angle in degrees.')
    self.assertIsNone(Property(int).__doc__)
    self.assertEqual((Dial.angle.isReadable(), Dial.angle.isWritable(),
                      Dial.name.isWritable(), Property(int).isReadable()),
                     (True, True, False, False))
    dial.angle = 2.0
    self.assertIs(dial.setProperty('angle', 3.0), True)
    self.assertEqual((dial.angle, dial.property('angle').value()),
                     (3.0, 3.0))
    self.assertEqual(dial.log, [('before', 2.0), ('after', 2.0),
                                ('before', 3.0), ('after', 3.0)])
    self.assertEqual(dial.property('name').value(), 'dial')
    self.assertIs(dial.setProperty('name', 'other'), False)
    del dial.angle
    self.assertEqual(dial.angle, 1.0)

  def test_a_getter_by_its_name(self) -> None:
    """A class built on it that writes the getter anew has its own asked,
    by Qt too."""
    Dial = _makeDial()

    class Half(Dial):
      """Half of it."""

      def _getAngle(self) -> float:
        """In the place of the older."""
        return self.__angle_value__ / 2
    half = Half()
    half.angle = 8.0
    self.assertEqual((half.angle, half.property('angle').value()),
                     (4.0, 4.0))

  def test_a_hook_in_a_class_built_on_it(self) -> None:
    """worktoy's 'THIS[Dial].angle' gives a class a copy with one more
    hook, and leaves the older as it was."""
    Dial = _makeDial()

    class Loud(Dial):
      """One more hook."""

      @THIS[Dial].angle.onSet
      def _more(self, value: float) -> None:
        """Notes it."""
        self.log.append(('more', value))
    loud, dial = Loud(), Dial()
    loud.setProperty('angle', 3.0)
    dial.angle = 4.0
    self.assertEqual(loud.log[-1], ('more', 3.0))
    self.assertEqual(dial.log[-1], ('after', 4.0))
    self.assertIsNot(Loud.angle, Dial.angle)
    heard = []  # type: List[Any]

    def watcher(name: str, instance: Any) -> None:
      """Notes it."""
      heard.append(instance)
    Loud.angle.watch(loud, watcher)
    loud.angle = 5.0
    self.assertEqual(heard, [loud])

  def test_both_ways(self) -> None:
    """A property written as PySide6 has it takes hooks and a second
    setter by 'SET' as well, and its copies keep them."""
    class Holder:
      """Both."""
      held, heard = 'a', None

      @Property(str)
      def title(self) -> str:
        """The title."""
        return self.held

      @title.setter
      def title(self, title: str) -> None:
        """Sets it."""
        self.held = title

      @title.SET
      def _alsoSet(self, title: str) -> None:
        """Sets another."""
        self.second = title

      @title.onSet
      def _noted(self, title: str) -> None:
        """Notes it."""
        self.heard = title

      @title.deleter
      def title(self) -> None:
        """Back to the first."""
        self.held = 'a'

    class Older(Holder):
      """Another getter."""

      @Holder.title.getter
      def title(self) -> str:
        """Another text."""
        return 'older %s' % self.held
    for cls, wanted in ((Holder, 'x'), (Older, 'older x')):
      holder = cls()
      holder.title = 'x'
      self.assertEqual((holder.title, holder.second, holder.heard),
                       (wanted, 'x', 'x'))
      del holder.title
      self.assertEqual(holder.held, 'a')
    self.assertEqual((Holder.title.__doc__, Older.title.__doc__),
                     ('The title.', 'Another text.'))

  def test_refused(self) -> None:
    """Reading, setting and deleting what it has not raises worktoy's
    errors, each an AttributeError; one property in two classes is
    refused."""
    class Holder:
      """Little in it."""
      none = Property(int)
      read = Property(int, lambda self: 1)
    holder = Holder()
    with self.assertRaises(AccessError):
      _ = holder.none
    with self.assertRaises(ReadOnlyError):
      holder.read = 2
    with self.assertRaises(ProtectedError):
      del holder.read
    for error in (AccessError, ReadOnlyError, ProtectedError):
      self.assertTrue(issubclass(error, AttributeError))
    shared = Property(int, lambda self: 1)
    type('One', (), {'shared': shared})
    with self.assertRaises((SharedDescriptor, RuntimeError)):
      type('Two', (), {'shared': shared})

  def test_what_a_delete_looks_at(self) -> None:
    """A getter that raises does not keep a value from being deleted."""
    def wrong(self: Any) -> int:
      """Raises."""
      raise ValueError('no value')

    class Holder:
      """One to delete."""
      gone = False
      held = Property(int, wrong, None,
                      lambda self: setattr(self, 'gone', True))
    holder = Holder()
    del holder.held
    self.assertIs(holder.gone, True)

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
