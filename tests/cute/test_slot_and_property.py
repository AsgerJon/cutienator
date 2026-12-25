"""
TestSlotAndProperty tests what '@Slot' and '@Property' do with the hints and
types a program seldom writes, and what watches a property as objects come
and go. The everyday use is in 'test_cute_slot' and 'test_cute_property'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import typing
from typing import TYPE_CHECKING
from unittest import SkipTest
from unittest.mock import patch

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

from cutienator.QtCore import QMetaObject, QObject
from cutienator.cute import Property, Signal, Slot
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestSlotAndProperty(BaseTest):
  """Tests of 'Slot' and 'Property'."""

  #@ Slot

  def test_slot_of_no_type(self) -> None:
    """'Slot' takes types, or the one method it stands over."""
    for wrong in ((int, 'x'), (5, int), (int, None)):
      with self.subTest(wrong=wrong):
        with self.assertRaises(TypeException):
          Slot(*wrong)
    with self.assertRaises(TypeError):
      Slot(5)

  def test_slot_of_no_object(self) -> None:
    """'@Slot' over the forms of a static function is refused, as over a
    static function of one form."""

    @staticmethod
    @overload(int)
    def many(given: int) -> None:
      """Takes no object."""

    @overload(int)
    @staticmethod
    def inside(given: int) -> None:
      """Takes no object."""

    @staticmethod
    def one(given: int) -> None:
      """Takes no object."""

    for wrong in (many, inside, one):
      with self.assertRaises(TypeError) as caught:
        Slot(wrong)
      self.assertIn('marks a method of an object', str(caught.exception))

  def test_hints_of_a_slot(self) -> None:
    """A slot with no hint of what it gives gives nothing; one with the types
    written needs no hint, nor one that can be read."""

    class Own(QObject):
      """An object with slots of many hints."""
      heard = ()

      @Slot(int)
      def plain(self, number):
        """Has no hint at all."""
        self.heard = 'plain', number
        return 5

      @Slot(int)
      def unread(self, number: NoSuchName) -> None:
        """Has a hint only a reader of the code has."""
        self.heard = 'unread', number

      @Slot(int)
      def told(self, number: Any) -> None:
        """Has one there under 'TYPE_CHECKING' alone."""
        self.heard = 'told', number

      @Slot(int)
      def some(self, number: typing.Literal[1, 2]) -> None:
        """Has one that names no class."""
        self.heard = 'some', number

    own = Own()
    for name in ('plain', 'unread', 'told', 'some'):
      with self.subTest(name=name):
        self.assertIs(QMetaObject.invokeMethod(own, name, 2), True)
        self.assertEqual(own.heard, (name, 2))
        meta = own.metaObject()
        method = meta.method(meta.indexOfMethod('%s(qlonglong)' % name))
        self.assertEqual(method.typeName(), 'void')

  def test_hint_that_is_needed(self) -> None:
    """Where no type is written the hint is the type, and is refused where
    it cannot be read, or says another type than the one written."""
    with self.assertRaises(TypeError) as caught:
      class Unread(QObject):
        """Has a slot whose type nobody knows."""

        @Slot()
        def fine(self) -> None:
          """Takes nothing."""

        @Slot
        def unread(self, number: NoSuchName) -> None:
          """Takes what?"""
    self.assertIn('NoSuchName', str(caught.exception))
    with self.assertRaises(TypeError) as caught:
      class Other(QObject):
        """Has a slot that says two things."""

        @Slot(int)
        def other(self, text: str) -> None:
          """Takes which?"""
    self.assertIn("hinted as 'str'", str(caught.exception))

  def test_slot_written_again(self) -> None:
    """A slot a class built on another writes again, in the same form, is
    one slot, and that of the object is called."""

    class Base(QObject):
      """Has one."""
      heard = ()

      @Slot(int)
      def take(self, number: int) -> None:
        """Takes a number."""
        self.heard = 'Base', number

    class Own(Base):
      """Has the same, and one more form."""

      @Slot
      @overload(int)
      def take(self, given: int) -> None:
        """Takes a number."""
        self.heard = 'Own', given

      @Slot
      @overload(str)
      def take(self, given: str) -> None:
        """Takes a text."""
        self.heard = 'Own', given

    self.assertEqual(Slot.findForms(Own)['take'], [(int,), (str,)])
    own = Own()
    for given in (5, 'a'):
      self.assertIs(QMetaObject.invokeMethod(own, 'take', given), True)
      self.assertEqual(own.heard, ('Own', given))

  #@ Property

  def test_words_and_name(self) -> None:
    """What is written of a property stays when 'GET' marks its getter, and
    one of no class goes by the name of its getter."""

    def angle(self) -> float:
      """The words of the getter."""
      return 1.5

    written = Property(float, doc='Written words.')
    self.assertIs(written.GET(angle), angle)
    self.assertEqual(written.__doc__, 'Written words.')
    bare = Property()
    bare.GET(angle)
    self.assertEqual(bare.__doc__, 'The words of the getter.')
    self.assertEqual(Property(float, angle).getPropertyName(), 'angle')
    self.assertEqual(Property(float).getPropertyName(), '')
    self.assertIs(Property(None, angle).getPropertyType(), float)

  def test_setter_before_the_getter(self) -> None:
    """A property may be given its setter first."""

    class Own(QObject):
      """An object with such a property."""
      held = 0

      count = Property(int)

      @count.setter
      def count(self, value: int) -> None:
        """Writes it."""
        self.held = value

      @count.getter
      def count(self) -> int:
        """Reads it."""
        return self.held

    own = Own()
    own.count = 7
    self.assertEqual((own.count, own.property('count').value()), (7, 7))

  def test_type_qt_has_no_property_of(self) -> None:
    """An object Qt copies none of is no value of a property: the class
    statement says so."""
    if 'QtGui' not in Rituals.getInstalledParts():
      raise SkipTest('QtGui is not installed here')
    from cutienator.QtGui import QPainter
    with self.assertRaises(TypeError) as caught:
      class Own(QObject):
        """Has a property of a painter."""

        @Property(QPainter)
        def painter(self) -> Any:
          """Gives none."""
          return None
    self.assertIn(
        "of the type 'QPainter' of C++, which Qt does not know",
        str(caught.exception))

  def test_watchers(self) -> None:
    """A watcher is told once of each change, however often it was given,
    and one that never watched ends nothing."""

    class Own(QObject):
      """An object whose property tells of its changes."""
      turned = Signal()
      held = 0

      @Property(int, notify=turned)
      def angle(self) -> int:
        """Reads it."""
        return self.held

    prop, heard = vars(Own)['angle'], []

    def hear(name: str, instance: Any) -> None:
      """Notes the change."""
      heard.append((name, instance.held))

    own = Own()
    prop.watch(own, hear)
    prop.watch(own, hear)
    own.held = 3
    own.turned.emit()
    self.assertEqual(heard, [('angle', 3)])
    prop.unwatch(own, print)
    own.turned.emit()
    self.assertEqual(heard, [('angle', 3)] * 2)
    prop.unwatch(own, hear)
    own.turned.emit()
    self.assertEqual(len(heard), 2)

  def test_change_told_as_the_object_goes(self) -> None:
    """A signal that comes from another thread as the object goes tells
    nobody: here the connection is called when it is gone."""

    class Own(QObject):
      """An object whose property tells of its changes."""
      turned = Signal()

      @Property(int, notify=turned)
      def angle(self) -> int:
        """Reads it."""
        return 1

    heard, kept = [], []
    prop, own = vars(Own)['angle'], Own()
    with patch.object(
        type(own.turned), '_connectForGood', side_effect=kept.append):
      prop.watch(own, lambda name, instance: heard.append(name))
    kept[0]()
    self.assertEqual(heard, ['angle'])
    del own
    gc.collect()
    kept[0]()
    self.assertEqual(heard, ['angle'])

  def test_watched_objects_come_and_go(self) -> None:
    """Each new object is heard, also one that stands in memory where one
    that is gone stood."""

    class Own(QObject):
      """An object whose property tells of its changes."""
      turned = Signal()

      @Property(int, notify=turned)
      def angle(self) -> int:
        """Reads it."""
        return 1

    prop, heard, places = vars(Own)['angle'], [], set()
    for count in range(1, 60):
      own = Own()
      places.add(id(own))
      prop.watch(own, lambda name, instance: heard.append(id(instance)))
      own.turned.emit()
      self.assertEqual(len(heard), count)
      del own
      gc.collect()
    self.assertLess(len(places), 59, 'no place was used twice')
    self.assertEqual(prop.__notify_links__, {})
    self.assertEqual(prop.__property_watchers__, {})
