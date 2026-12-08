"""
TestCuteSignal tests 'Signal' against real Qt: the signals Qt declares,
connected to functions of Python and emitted, and the signals a class of
a program declares, added to the meta-object of each of its objects.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import gc
import sys
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.dispatch import overload
from worktoy.work_test import BaseTest

from cutienator.cute import MetaCute, Signal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


def _makeApp() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


class TestCuteSignal(BaseTest):
  """
  Tests 'Signal' through real objects of QtCore. The classes of the
  tests name the signals of Qt they use in '__qt_signals__', as the
  generator writes it for the classes of Qt.
  """

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and the classes of the tests."""
    from cutienator.QtCore import QObject, QPoint, Qt
    cls.app = _makeApp()
    cls.QObject, cls.QPoint, cls.Qt = QObject, QPoint, Qt

    class Watched(QObject):
      __qt_signals__ = ('destroyed', 'objectNameChanged')

    class Counter(QObject):
      changed = Signal(int)
      named = Signal(str, float)
      flagged = Signal(bool)
      handed = Signal(QObject)
      placed = Signal(QPoint)
      aligned = Signal(Qt.AlignmentFlag)
      derp = Signal()
      bare = Signal()

      def __init__(self, *args: Any) -> None:
        QObject.__init__(self, *args)
        self.seen = []  # type: List[Any]

      @derp.connect
      @overload(int, int)
      def derpSlot(self, a: int, b: int) -> None:
        self.seen.append(('two', a, b))

      @derp.connect
      @overload(int)
      def derpSlot(self, a: int) -> None:
        self.seen.append(('one', a))

    cls.Watched, cls.Counter = Watched, Counter

  def setUp(self) -> None:
    """Nothing seen yet."""
    self.seen = []  # type: List[Any]

  def _note(self, *args: Any) -> None:
    """A function of Python a signal calls."""
    self.seen.append(args)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Signals Qt declares
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_placed_on_the_class(self) -> None:
    """The class holds a 'Signal' at each name it lists; a class built
    on it reads a 'Signal' tied to itself."""
    declared = self.QObject.__dict__['destroyed']
    self.assertIsInstance(declared, Signal)
    self.assertIs(self.QObject.destroyed, declared)
    self.assertTrue(self.Watched.destroyed.isDeclaredByQt())
    self.assertIsNot(self.Watched.destroyed, declared)
    self.assertIn('QObject.destroyed', repr(self.Watched.destroyed))

    class Again(self.Watched):
      __qt_signals__ = ('destroyed',)

    self.assertIsInstance(Again.destroyed, Signal)

  def test_tied_once_per_object(self) -> None:
    """Read through an object, the same tied signal each time."""
    watched = self.Watched()
    self.assertIs(watched.destroyed, watched.destroyed)
    self.assertIsNot(watched.destroyed, self.Watched().destroyed)
    self.assertIn('of', repr(watched.destroyed))

  def test_class_read_refuses_emit(self) -> None:
    """The declaration has no object to emit."""
    with self.assertRaises(TypeError):
      self.Watched.destroyed.emit()

  def test_private_signal(self) -> None:
    """A private signal of Qt connects; only its own class sends it,
    so Python cannot (his decision of 2026-12-08)."""
    watched = self.Watched()
    watched.objectNameChanged.connect(lambda name: self.seen.append(name))
    watched.setObjectName('hej')
    with self.assertRaises(NotImplementedError):
      watched.objectNameChanged.emit('x')
    self.assertEqual(self.seen, ['hej'])

  def test_destroyed_hands_the_object(self) -> None:
    """'destroyed' hands over an object, or None."""
    watched = self.Watched()
    watched.destroyed.connect(self._note)
    watched.destroyed.emit()
    self.assertEqual(self.seen, [(None,)])

  def test_fewer_arguments(self) -> None:
    """A function taking nothing gets nothing."""
    watched = self.Watched()
    watched.objectNameChanged.connect(lambda: self.seen.append('none'))
    watched.objectNameChanged.connect(lambda *args: self.seen.append(args))
    watched.setObjectName('a')
    self.assertEqual(self.seen, ['none', ('a',)])

  def test_method_held_weakly(self) -> None:
    """A method of an object goes with the object."""
    watched = self.Watched()

    class Holder:
      def __init__(self, seen: list) -> None:
        self.seen = seen

      def on(self, name: str) -> None:
        self.seen.append(name)

    holder = Holder(self.seen)
    watched.objectNameChanged.connect(holder.on)
    watched.setObjectName('one')
    del holder
    gc.collect()
    watched.setObjectName('two')
    self.assertEqual(self.seen, ['one'])

  def test_disconnect(self) -> None:
    """By the connection, by the function, all of them."""
    watched = self.Watched()
    connection = watched.objectNameChanged.connect(self._note)
    watched.objectNameChanged.connect(self._note)

    def other(name: str) -> None:
      self.seen.append(('other', name))

    watched.objectNameChanged.connect(other)
    self.assertTrue(watched.objectNameChanged.disconnect(connection))
    watched.setObjectName('a')
    self.assertEqual(len(self.seen), 2)
    self.assertTrue(watched.objectNameChanged.disconnect(self._note))
    watched.setObjectName('b')
    self.assertEqual(self.seen[-1], ('other', 'b'))
    self.assertTrue(watched.objectNameChanged.disconnect())
    self.assertFalse(watched.objectNameChanged.disconnect())
    watched.setObjectName('c')
    self.assertEqual(self.seen[-1], ('other', 'b'))

  def test_receiver_object_is_context(self) -> None:
    """A method of a QObject ends with that object."""
    watched = self.Watched()
    receiver = self.Watched()
    receiver.setObjectName('r')
    watched.objectNameChanged.connect(receiver.setObjectName)
    watched.setObjectName('given')
    self.assertEqual(receiver.objectName(), 'given')

  def test_slot_must_be_callable(self) -> None:
    """Something that cannot be called is refused."""
    with self.assertRaises(TypeError):
      self.Watched().destroyed.connect(7)

  def test_exception_in_slot(self) -> None:
    """What a function raises is raised where Python was."""
    watched = self.Watched()

    def broken(name: str) -> None:
      raise ValueError('broken')

    watched.objectNameChanged.connect(broken)
    with self.assertRaises(ValueError):
      watched.setObjectName('x')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Signals of a program
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_declared_forms(self) -> None:
    """Types given, records read, or none."""
    self.assertEqual(self.Counter.changed.getForms(), [(int,)])
    self.assertEqual(self.Counter.bare.getForms(), [()])
    self.assertEqual(sorted(self.Counter.derp.getForms()),
                     [(int,), (int, int)])
    self.assertEqual(self.Counter.derp.getClassSlots(), ('derpSlot',))
    self.assertFalse(self.Counter.changed.isDeclaredByQt())
    self.assertIsNone(self.Counter.changed.getEmitFunction())

  def test_declared_types_refused(self) -> None:
    """A type is a class."""
    with self.assertRaises(TypeError):
      Signal('int')

  def test_numbers_and_text(self) -> None:
    """int, float, bool and str cross both ways."""
    counter = self.Counter()
    counter.changed.connect(self._note)
    counter.named.connect(self._note)
    counter.flagged.connect(self._note)
    counter.changed.emit(2 ** 40)
    counter.named.emit('hej', 2)
    counter.flagged.emit(True)
    self.assertEqual(self.seen, [(2 ** 40,), ('hej', 2.0), (True,)])

  def test_objects_values_enums(self) -> None:
    """A QObject, a value class and an enum cross."""
    counter = self.Counter()
    other = self.QObject()
    counter.handed.connect(self._note)
    counter.placed.connect(self._note)
    counter.aligned.connect(self._note)
    counter.handed.emit(other)
    counter.placed.emit(self.QPoint(3, 4))
    counter.aligned.emit(self.Qt.AlignmentFlag.AlignLeft)
    self.assertIs(self.seen[0][0], other)
    self.assertEqual((self.seen[1][0].x(), self.seen[1][0].y()), (3, 4))
    self.assertIs(self.seen[2][0], self.Qt.AlignmentFlag.AlignLeft)

  def test_class_body_overloads(self) -> None:
    """Each record connects its own form."""
    counter = self.Counter()
    counter.derp.emit(1, 2)
    counter.derp.emit(3)
    self.assertEqual(counter.seen, [('two', 1, 2), ('one', 3)])

  def test_emit_without_form(self) -> None:
    """No form takes these arguments."""
    counter = self.Counter()
    with self.assertRaises(TypeError):
      counter.changed.emit('x')

  def test_bare_signal(self) -> None:
    """A bare signal hands over nothing."""
    counter = self.Counter()
    counter.bare.connect(lambda: self.seen.append('bare'))
    counter.bare.emit()
    self.assertEqual(self.seen, ['bare'])

  def test_class_body_connect_needs_name(self) -> None:
    """In a body, a method by its name."""
    with self.assertRaises(TypeError):
      self.Counter.bare.connect(7)

  def test_unknown_type_refused(self) -> None:
    """A type a signal cannot hand over is refused by the class
    statement, which makes the extra method list of the class."""
    with self.assertRaises(TypeError):

      class Odd(self.QObject):
        odd = Signal(set)

  def test_object_gone(self) -> None:
    """A tied signal of an object Python let go of refuses."""
    counter = self.Counter()
    signal = counter.changed
    del counter
    gc.collect()
    with self.assertRaises(RuntimeError):
      signal.emit(1)

  def test_place_signals_skips(self) -> None:
    """A name with no function in the class is left alone."""

    class Plain(self.QObject):
      __qt_signals__ = ('nothingHere',)

    MetaCute._placeSignals(Plain)
    self.assertNotIn('nothingHere', Plain.__dict__)

  def test_set_emit_function_refuses(self) -> None:
    """Only a function emits."""
    with self.assertRaises(TypeError):
      Signal().setEmitFunction(7)

  def test_call_functions_made_once(self) -> None:
    """The two functions of C are made once."""
    first = Signal._getCallFunctions()
    again = Signal._getCallFunctions()
    self.assertIs(first[0], again[0])
    self.assertIs(first[1], again[1])
    self.assertIsInstance(ctypes.cast(first[0], ctypes.c_void_p).value,
                          int)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The edges
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_unreadable_and_keyword_slots(self) -> None:
    """A function whose parameters cannot be read gets all; keyword-only
    parameters take nothing."""
    watched = self.Watched()

    class Unreadable:
      __signature__ = 1

      def __init__(self, seen: list) -> None:
        self.seen = seen

      def __call__(self, *args: Any) -> None:
        self.seen.append(args)

    def keyword(name: str, *, extra: int = 1) -> None:
      self.seen.append(('kw', name, extra))

    watched.objectNameChanged.connect(Unreadable(self.seen))
    watched.objectNameChanged.connect(keyword)
    watched.setObjectName('n')
    self.assertEqual(self.seen, [('n',), ('kw', 'n', 1)])

  def test_find_dispatcher(self) -> None:
    """A function of overloads is found as it is, or through its class."""
    dispatcher = self.Counter.__dict__['derpSlot']
    self.assertIs(Signal._findDispatcher(dispatcher), dispatcher)
    self.assertIsNone(Signal._findDispatcher(print))
    self.assertIsNone(Signal._findDispatcher(self._note))

  def test_call_unknown_and_dead(self) -> None:
    """A key no link has, and a method gone before Qt made the
    connection, do nothing."""
    Signal._callSlot(-1, 0)
    links = Signal.__dict__['__signal_links__']
    links[-2] = [lambda: None, (), 0, None]
    Signal._callSlot(-2, 0)
    Signal._dropLink(-2)
    self.assertNotIn(-2, links)

  def test_no_such_signal(self) -> None:
    """A name the meta-object has no signal of."""

    class Wrong(self.QObject):
      pass

    signal = Signal()
    signal.setEmitFunction(staticmethod(lambda *args: None))
    type.__setattr__(Wrong, 'nothingHere', signal)
    signal.__set_name__(Wrong, 'nothingHere')
    wrong = Wrong()
    with self.assertRaises(LookupError):
      wrong.nothingHere.connect(self._note)

  def test_emit_function_without_overloads(self) -> None:
    """A signal of Qt whose function names no types reads them from the
    meta-types; one with no form of the right count is refused."""
    from cutienator.QtCore import QObject

    class Plain(QObject):
      pass

    signal = Signal()
    signal.setEmitFunction(staticmethod(lambda *args: None))
    type.__setattr__(Plain, 'objectNameChanged', signal)
    signal.__set_name__(Plain, 'objectNameChanged')
    plain = Plain()
    plain.objectNameChanged.connect(self._note)
    plain.setObjectName('p')
    self.assertEqual(self.seen, [('p',)])

    class Two(QObject):
      @overload(int, int)
      def two(self, a: int, b: int) -> None:
        pass

    other = Signal()
    other.setEmitFunction(Two.__dict__['two'])
    type.__setattr__(Two, 'objectNameChanged', other)
    other.__set_name__(Two, 'objectNameChanged')
    two = Two()
    two.objectNameChanged.connect(self._note)
    two.setObjectName('two')
    self.assertEqual(self.seen, [('p',), ('two',)])

  def test_python_types_of_meta_types(self) -> None:
    """The type of Python of each kind of meta-type."""
    from cutienator.QtCore import QObject
    self.assertIs(Signal._findPythonType(1), bool)
    self.assertIs(Signal._findPythonType(6), float)
    self.assertIs(Signal._findPythonType(2), int)
    self.assertIs(Signal._findPythonType(10), str)
    self.assertIs(Signal._findPythonType(39), QObject)
    #  QMetaType's numbers of QPoint and std::nullptr_t.
    self.assertIs(Signal._findPythonType(25), self.QPoint)
    with self.assertRaises(TypeError):
      Signal._findPythonType(51)

  def test_readers_refused(self) -> None:
    """A number of a size Python does not read, and a type it does not
    take."""
    #  QMetaType's number of QRect, 16 bytes.
    with self.assertRaises(TypeError):
      Signal._makeReader(int, 19)
    with self.assertRaises(TypeError):
      Signal._makeReader(set, 2)

  def test_enums_and_variants_of_qt(self) -> None:
    """A signal of Qt handing over enums and a QVariant."""
    from cutienator.QtCore import QAbstractAnimation, QVariantAnimation

    class Animation(QVariantAnimation):
      __qt_signals__ = ('stateChanged', 'valueChanged', 'finished')

    animation = Animation()
    animation.stateChanged.connect(self._note)
    animation.valueChanged.connect(self._note)
    animation.setStartValue(1)
    animation.setEndValue(2)
    animation.setDuration(0)
    animation.start()
    states = [args for args in self.seen if len(args) == 2]
    self.assertTrue(states)
    self.assertIsInstance(states[0][0], QAbstractAnimation.State)
    values = [args[0] for args in self.seen if len(args) == 1]
    self.assertEqual(values[-1].toInt()[0], 2)
    meta = animation.metaObject()
    index = meta.indexOfSignal(
        'stateChanged(QAbstractAnimation::State,QAbstractAnimation::State)')
    stateType = meta.method(index).parameterType(0)
    self.assertIs(Signal._findPythonType(stateType), int)

  def test_connection_type_and_refusal(self) -> None:
    """A type of connection given; a connection Qt refused."""
    from cutienator.occult import Rituals
    counter = self.Counter()
    counter.changed.connect(
        self._note, self.Qt.ConnectionType.DirectConnection)
    counter.changed.emit(5)
    self.assertEqual(self.seen, [(5,)])
    from cutienator.QtCore import QMetaObject
    real = Rituals.callFrom

    def refusing(partName: str, name: str, *args: Any) -> Any:
      if name != 'ritual_cute_connect_slot':
        return real(partName, name, *args)
      #  An empty connection, as Qt gives back when it refuses; its new
      #  cute side owns it.
      empty = QMetaObject.Connection()
      address = empty.uglySide.getAddress()
      empty.uglySide.disown()
      return address

    with mock.patch.object(Rituals, 'callFrom', refusing):
      with self.assertRaises(RuntimeError):
        counter.changed.connect(self._note)

  def test_body_connect_twice_and_on_qt(self) -> None:
    """A record connected twice adds its form once; a method connected
    to a signal of Qt through the class is connected for each object."""

    class Twice(self.QObject):
      __qt_signals__ = ('objectNameChanged',)
      sig = Signal()

      def __init__(self, *args: Any) -> None:
        self.QObject.__init__(self, *args)
        self.seen = []  # type: List[Any]

      @sig.connect
      @sig.connect
      @overload(int)
      def slot(self, a: int) -> None:
        self.seen.append(a)

      def named(self, name: str) -> None:
        self.seen.append(name)

    Twice.QObject = self.QObject
    Twice.objectNameChanged.connect(Twice.named)
    self.assertEqual(Twice.sig.getForms(), [(int,)])
    twice = Twice()
    twice.setObjectName('t')
    twice.sig.emit(4)
    self.assertEqual(twice.seen, ['t', 4])
    other = self.QObject()
    other.setObjectName('not for others')
    self.assertEqual(
        self.QObject.objectNameChanged.getClassSlots(type(other)), ())
    self.assertEqual(
        self.QObject.objectNameChanged.getClassSlots(Twice), ('named',))

    class Thrice(Twice):
      pass

    Thrice.objectNameChanged.connect(Thrice.named)
    self.assertEqual(
        self.QObject.objectNameChanged.getClassSlots(Thrice), ('named',))

  def test_one_list_for_each_class(self) -> None:
    """One extra method list for each class, made with the class; a
    subclass builds its own on its parent's, as moc does; an object
    that is no Cute++ object is refused; where Qt's library hides the
    method list a list is built on, the first object gives it."""
    from cutienator.occult import Rituals
    held = Signal.__class_lists__[self.Counter]
    first, second = self.Counter(), self.Counter()
    first.objectName()
    second.objectName()
    self.assertIs(Signal._indexesOf(first), Signal._indexesOf(second))
    index = Signal._indexesOf(first)[('changed', 0)]
    #  A Python 'int' crosses as Qt's 'qlonglong'; see '_typeNameOf'.
    self.assertEqual(
        first.metaObject().indexOfSignal('changed(qlonglong)'), index)

    class Louder(self.Counter):
      shouted = Signal(str)

    self.assertIn(Louder, Signal.__class_lists__)
    louder = Louder()
    louder.objectName()
    self.assertEqual(Signal._indexesOf(louder)[('changed', 0)], index)
    self.assertGreater(Signal._indexesOf(louder)[('shouted', 0)], index)
    self.assertIs(Signal.__class_lists__[self.Counter], held)
    louder.shouted.connect(self._note)
    louder.shouted.emit('hey')
    self.assertEqual(self.seen, [('hey',)])
    real = Rituals.callFrom

    def refusing(partName: str, name: str, *args: Any) -> Any:
      if name == 'ritual_cute_set_class_meta':
        return False
      return real(partName, name, *args)

    with mock.patch.object(Rituals, 'callFrom', refusing):
      with self.assertRaises(RuntimeError):
        self.Counter().objectName()

    def lacking(partName: str, name: str, *args: Any) -> Any:
      raise NotImplementedError(name)

    with mock.patch.object(Rituals, 'callFrom', lacking):

      class Lacking(self.QObject):
        lost = Signal(int)

    self.assertIsInstance(
        Signal.__class_lists__[Lacking], NotImplementedError)
    lacked = Lacking()
    lacked.objectName()
    self.assertEqual(
        lacked.metaObject().indexOfSignal('lost(qlonglong)'),
        Signal._indexesOf(lacked)[('lost', 0)])

  def test_a_signal_waiting_for_a_late_class(self) -> None:
    """A signal whose signature waits for a class made later stays in
    place, and its function takes that class once it is made."""

    class Meta(MetaCute):
      """The metaclass of the late class of this test alone."""

    class Waiting(self.QObject):
      __qt_signals__ = ('lateChanged',)

      @overload(Meta.WAIT['QLaterSignalled'], int)
      def lateChanged(self, late: Any, n: int) -> str:
        return 'took %d' % n

    signal = Waiting.__dict__['lateChanged']
    emitting = signal.getEmitFunction()

    class QLaterSignalled(metaclass=Meta):
      pass

    self.assertIs(Waiting.__dict__['lateChanged'], signal)
    self.assertIs(signal.getEmitFunction(), emitting)
    self.assertEqual(emitting.__get__(Waiting(), Waiting)(
        QLaterSignalled(), 3), 'took 3')

  def test_pointer_to_value_class(self) -> None:
    """A signal handing an object by its address, as the item of a model,
    gives the cute object standing for it, not a copy."""
    from cutienator.QtGui import QStandardItem, QStandardItemModel
    model = QStandardItemModel()
    item = QStandardItem('a')
    model.appendRow(item)
    got = []
    model.itemChanged.connect(got.append)
    item.setText('b')
    self.assertEqual(len(got), 1)
    self.assertIs(got[0], item)
    meta = model.metaObject()
    method = meta.method(meta.indexOfSignal('itemChanged(QStandardItem*)'))
    found = Signal._findPythonType(method.parameterType(0))
    self.assertIs(found, QStandardItem)
