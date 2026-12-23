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
import unittest
import weakref
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

from cutienator.cute import MetaCute, Signal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


def _makeApp() -> Any:
  """Gives the application of the tests, made once: a QApplication,
  which the menus and completers of 'TestCuteSignalWidgets' want, where
  none was made before."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


def _removeLater() -> None:
  """Runs the removals 'deleteLater' and Python's letting go of an
  object have asked Qt for."""
  from cutienator.QtCore import QCoreApplication, QEvent
  gc.collect()
  QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete.value)


#  What 'Rituals' says when a ritual is not built here yet, as opposed to
#  one the compiler refused, one no sigil file lists, or a stub.
NOT_BUILT = (
    'is not offered by',
    'which is not installed here',
    'was not built here',
    "between Qt's own '#if' lines",
)

#  The program 'test_no_slot_while_an_exception_is_kept' runs in a
#  process of its own: a timer function raises while 'exec' runs, and a
#  function connected to 'aboutToQuit' calls a ritual.
KEPT_CHILD = '''
import sys
from cutienator.QtCore import QCoreApplication, QObject, QSize, QTimer
from cutienator.cute import Signal
from cutienator.occult import Rituals

app = QCoreApplication(sys.argv[:1])
calls = []


def raiser():
  raise ValueError('raised in a timer function')


def onQuit():
  calls.append(Rituals.hasKeptException())
  QSize(1, 2).width()


app.aboutToQuit.connect(onQuit)
QTimer.singleShot(0, raiser)
try:
  app.exec()
  print('exec returned', flush=True)
except ValueError as exception:
  print('exec raised', exception, flush=True)
print('calls', len(calls), flush=True)
print('kept at end', Rituals.hasKeptException(), flush=True)


class Counter(QObject):
  changed = Signal(int)


seen = []
counter = Counter()
counter.changed.connect(seen.append)
counter.changed.emit(7)
print('after', seen, flush=True)
'''


def _isNotBuilt(exception: BaseException) -> bool:
  """Says whether a NotImplementedError is that of a ritual not built
  here yet, by the words of 'Rituals'; see 'NOT_BUILT'."""
  return any(words in str(exception) for words in NOT_BUILT)


def _runChild(code: str) -> Any:
  """Runs a program of Python in a process of its own, offscreen, with
  this cutienator found first, and gives what 'subprocess.run' gives,
  its output and errors together in 'stdout'."""
  import os
  import subprocess
  import cutienator
  found = os.path.dirname(os.path.dirname(os.path.abspath(
      cutienator.__file__)))
  paths = [found] + [
      os.path.abspath(each)
      for each in os.environ.get('PYTHONPATH', '').split(os.pathsep)
      if each]
  env = dict(os.environ, PYTHONPATH=os.pathsep.join(paths))
  env.setdefault('QT_QPA_PLATFORM', 'offscreen')
  return subprocess.run(
      [sys.executable, '-B', '-c', code], env=env,
      stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
      universal_newlines=True, timeout=600)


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
    """A private signal of Qt, which C++ lets its own class alone
    send, is an eldritch signal: a program connects to it and emits it
    (his word of 2026-12-13: emitting is using; before, from
    2026-12-08, Python could not emit it)."""
    watched = self.Watched()
    watched.objectNameChanged.connect(lambda name: self.seen.append(name))
    watched.setObjectName('hej')
    watched.objectNameChanged.emit('x')
    self.assertEqual(self.seen, ['hej', 'x'])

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
    """What is no type is refused by the class statement; a class of
    Python is one (P230)."""
    with self.assertRaises(TypeError):

      class Odd(self.QObject):
        odd = Signal(5)

    class Even(self.QObject):
      even = Signal(set)

    got, even = [], Even()
    even.even.connect(got.append)
    even.even.emit({1, 2})
    self.assertEqual(got, [{1, 2}])

  def test_object_gone(self) -> None:
    """A tied signal holds its object, as PySide6's does: the object
    goes with the last signal read through it, and the signal emits
    until then; a signal of an object Qt has removed refuses (finding 16
    of the review of 2026-12-12)."""
    counter = self.Counter()
    counter.changed.connect(self._note)
    held = weakref.ref(counter)
    signal = counter.changed
    del counter
    gc.collect()
    self.assertIsNotNone(held())
    signal.emit(1)
    self.assertEqual(self.seen, [(1,)])
    del signal
    gc.collect()
    self.assertIsNone(held())
    parent = self.QObject()
    signal = self.Counter(parent).changed
    parent.deleteLater()
    del parent
    _removeLater()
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
    links[-2] = [lambda: None, (), 0, None, {}, None]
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The review of 2026-12-12
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_overload_chosen_by_types(self) -> None:
    """A cute function of overloads is called in the longest form whose
    types take what the signal hands over, as Qt picks a slot, and none
    raises TypeError at 'connect' (finding 13)."""
    from cutienator.QtCore import QObject, QTimer

    class Clicky(QObject):
      clicked = Signal(bool)
      number = Signal(int)

      def __init__(self) -> None:
        QObject.__init__(self)
        self.seen = []  # type: List[Any]

      @overload(float)
      def half(self, value: float) -> None:
        self.seen.append(value / 2)

    clicky, timer = Clicky(), QTimer()
    timer.setInterval(1000)
    clicky.clicked.connect(timer.start)
    clicky.clicked.emit(False)
    self.assertTrue(timer.isActive())
    self.assertEqual(timer.interval(), 1000)
    timer.stop()
    watched, other = self.Watched(), QTimer()
    other.setInterval(500)
    watched.objectNameChanged.connect(other.start)
    watched.setObjectName('x')
    self.assertTrue(other.isActive())
    self.assertEqual(other.interval(), 500)
    other.stop()
    with self.assertRaises(TypeError):
      watched.objectNameChanged.connect(timer.setInterval)
    with self.assertRaises(TypeError):
      clicky.clicked.connect(timer.setInterval)
    clicky.number.connect(clicky.half)
    clicky.number.emit(3)
    self.assertEqual(clicky.seen, [1.5])
    clicky.number.connect(timer.setTimerType)
    clicky.number.emit(2)
    self.assertIs(timer.timerType(), self.Qt.TimerType.VeryCoarseTimer)

  def test_a_whole_number_is_no_bool(self) -> None:
    """A signal handing over a whole number connects to no form taking a
    bool, as a bool connects to none taking a whole number: 'connect'
    raises TypeError and connects nothing, where it connected and each
    emission raised 'DispatchException' (the ledger's P69, his word of
    2026-12-13). A function with a form for each is called in the one
    for the whole number."""
    from cutienator.QtCore import QObject

    class Sender(QObject):
      number = Signal(int)
      flag = Signal(bool)

    class Taker(QObject):

      def __init__(self) -> None:
        QObject.__init__(self)
        self.seen = []  # type: List[Any]

      @overload(bool)
      def flagged(self, flag: bool) -> None:
        self.seen.append(('flagged', flag))

      @overload(bool)
      def either(self, flag: bool) -> None:
        self.seen.append(('bool', flag))

      @overload(int)
      def either(self, number: int) -> None:
        self.seen.append(('int', number))

    sender, taker = Sender(), Taker()
    with self.assertRaises(TypeError) as caught:
      sender.number.connect(taker.flagged)
    said = str(caught.exception)
    self.assertIn("No form of 'flagged' takes what the signal hands", said)
    self.assertIn('bool is not int', said)
    #  Nothing was connected: the emission calls nothing, and raises
    #  nothing.
    sender.number.emit(5)
    self.assertEqual(taker.seen, [])
    sender.flag.connect(taker.flagged)
    sender.flag.emit(True)
    self.assertEqual(taker.seen, [('flagged', True)])
    self.assertTrue(sender.flag.disconnect(taker.flagged))
    del taker.seen[:]
    sender.number.connect(taker.either)
    sender.flag.connect(taker.either)
    sender.number.emit(5)
    sender.flag.emit(False)
    self.assertEqual(taker.seen, [('int', 5), ('bool', False)])
    #  The rule itself, either way, loose or not.
    for loose in (False, True):
      self.assertFalse(Signal._typeFits(int, bool, loose))
      self.assertFalse(Signal._typeFits(bool, int, loose))
      self.assertFalse(Signal._typeFits(bool, float, loose))
      self.assertTrue(Signal._typeFits(bool, bool, loose))
      self.assertTrue(Signal._typeFits(bool, object, loose))
    self.assertTrue(Signal._typeFits(int, float, True))

  def test_method_of_a_passing_object(self) -> None:
    """A method of a QObject of a class of Qt read through a cute object
    made for the read alone lasts as long as its C++ object (finding
    14)."""
    from cutienator.QtCore import QThread
    before = QThread.currentThread().objectName()
    watched = self.Watched()
    try:
      connection = watched.objectNameChanged.connect(
          QThread.currentThread().setObjectName)
      gc.collect()
      watched.setObjectName('first')
      self.assertEqual(QThread.currentThread().objectName(), 'first')
      watched.setObjectName('second')
      self.assertEqual(QThread.currentThread().objectName(), 'second')
      self.assertTrue(connection)
      self.assertTrue(watched.objectNameChanged.disconnect(
          QThread.currentThread().setObjectName))
    finally:
      QThread.currentThread().setObjectName(before)

  def test_destroyed_hands_no_new_object(self) -> None:
    """'destroyed' hands over the cute object standing for the object Qt
    removes, or None, never a new one around what is being removed
    (finding 15)."""
    seen = []  # type: List[Any]
    gone = self.QObject()
    gone.destroyed.connect(seen.append)
    del gone
    _removeLater()
    self.assertEqual(seen, [None])
    del seen[:]
    parent = self.QObject()
    child = self.QObject(parent)
    child.destroyed.connect(seen.append)
    parent.deleteLater()
    _removeLater()
    self.assertEqual(len(seen), 1)
    self.assertIs(seen[0], child)
    self.assertTrue(child.uglySide.isGone())

  def test_one_line_forms(self) -> None:
    """A signal read through a cute object made for the read alone
    connects and disconnects in one line, and any cute object standing
    for the sender finds its connections (finding 16)."""
    from cutienator.QtCore import QThread
    before = QThread.currentThread().objectName()
    try:
      QThread.currentThread().objectNameChanged.connect(self._note)
      QThread.currentThread().setObjectName('one')
      self.assertTrue(QThread.currentThread().objectNameChanged.disconnect(
          self._note))
      QThread.currentThread().setObjectName('two')
      self.assertEqual(self.seen, [('one',)])
      thread = QThread.currentThread()
      thread.objectNameChanged.connect(self._note)
      del thread
      gc.collect()
      again = QThread.currentThread()
      self.assertTrue(again.objectNameChanged.disconnect(self._note))
      self.assertFalse(again.objectNameChanged.disconnect())
      again.setObjectName('three')
      self.assertEqual(self.seen, [('one',)])
    finally:
      QThread.currentThread().objectNameChanged.disconnect(self._note)
      QThread.currentThread().setObjectName(before)

  def test_tied_by_identity(self) -> None:
    """The signal of an object is that of the object itself, whatever its
    '__eq__' and '__hash__' say (finding 50)."""

    class Same(self.QObject):
      changed = Signal(int)

      def __eq__(self, other: Any) -> bool:
        return isinstance(other, Same)

      def __hash__(self) -> int:
        return 7

    class Unhashable(self.QObject):
      changed = Signal(int)

      def __eq__(self, other: Any) -> bool:
        return self is other

      __hash__ = None

    first, second = Same(), Same()
    self.assertIsNot(first.changed, second.changed)
    second.changed.connect(self._note)
    first.changed.emit(5)
    self.assertEqual(self.seen, [])
    second.changed.emit(6)
    self.assertEqual(self.seen, [(6,)])
    plain = Unhashable()
    plain.changed.connect(self._note)
    plain.changed.emit(7)
    self.assertEqual(self.seen, [(6,), (7,)])

  def test_forms_of_one_count(self) -> None:
    """Forms of as many arguments are told apart by their types: a bare
    signal of a program by the number of the form, the records of a
    method by theirs (finding 51)."""

    from cutienator.QtCore import QObject

    class Thing(QObject):
      derp = Signal()

      def __init__(self) -> None:
        QObject.__init__(self)
        self.seen = []  # type: List[Any]

      @derp.connect
      @overload(int)
      def derpSlot(self, a: int) -> None:
        self.seen.append(('int', a))

      @derp.connect
      @overload(str)
      def derpSlot(self, a: str) -> None:
        self.seen.append(('str', a))

    thing = Thing()
    thing.derp.emit(1)
    thing.derp.emit('x')
    self.assertEqual(thing.seen, [('int', 1), ('str', 'x')])

  def test_signal_to_signal(self) -> None:
    """A signal connected to the signal of an object emits it; the
    connection ends with that object, and 'disconnect' takes the signal
    (finding 52)."""

    class Pair(self.QObject):
      sig = Signal(int)
      other = Signal(int)
      text = Signal(str)

    first, second = Pair(), Pair()
    second.other.connect(self._note)
    first.sig.connect(second.other)
    first.sig.emit(4)
    self.assertEqual(self.seen, [(4,)])
    self.assertTrue(first.sig.disconnect(second.other))
    first.sig.emit(5)
    self.assertEqual(self.seen, [(4,)])
    watched = self.Watched()
    second.text.connect(self._note)
    watched.objectNameChanged.connect(second.text)
    watched.setObjectName('named')
    self.assertEqual(self.seen, [(4,), ('named',)])
    with self.assertRaises(TypeError):
      first.sig.connect(second.text)
    #  Its 'emit' is the signal itself, as in PySide6: the signal read
    #  for it goes at once, and the connection stays.
    first.sig.connect(second.other.emit)
    gc.collect()
    first.sig.emit(7)
    self.assertEqual(self.seen[-1], (7,))
    self.assertTrue(first.sig.disconnect(second.other.emit))
    self.assertFalse(first.sig.disconnect(second.other))
    first.sig.connect(second.other)
    held = weakref.ref(second)
    del second
    _removeLater()
    self.assertIsNone(held())
    first.sig.emit(6)
    self.assertEqual(self.seen, [(4,), ('named',), (7,)])

  def test_form_in_brackets(self) -> None:
    """The types in brackets name one form, by type or by the name of
    the type of C++; 'connect', 'emit' and 'disconnect' then work on it
    alone; a form the signal has not raises KeyError (finding 52)."""
    counter = self.Counter()
    one = counter.derp[int]
    self.assertIsNot(one, counter.derp)
    one.connect(self._note)
    counter.derp.emit(1, 2)
    counter.derp.emit(3)
    self.assertEqual(self.seen, [(3,)])
    self.assertEqual(counter.seen, [('two', 1, 2), ('one', 3)])
    counter.derp['qlonglong', 'qlonglong'].connect(self._note)
    counter.derp[int, int].emit(4, 5)
    self.assertEqual(self.seen, [(3,), (4, 5)])
    self.assertTrue(counter.derp[int].disconnect(self._note))
    counter.derp.emit(6)
    counter.derp.emit(7, 8)
    self.assertEqual(self.seen, [(3,), (4, 5), (7, 8)])
    with self.assertRaises(KeyError):
      counter.derp[str]
    with self.assertRaises(TypeError):
      self.Counter.derp[int]

  def test_unique_connection(self) -> None:
    """'UniqueConnection' connects a function once to a form, and gives
    an empty connection after; a type of connection is one of Qt
    (finding 53)."""
    counter = self.Counter()
    unique = self.Qt.ConnectionType.UniqueConnection
    first = counter.changed.connect(self._note, unique)
    again = counter.changed.connect(self._note, unique)
    self.assertTrue(first)
    self.assertFalse(again)
    counter.changed.emit(1)
    self.assertEqual(self.seen, [(1,)])
    joined = self.Qt.ConnectionType.DirectConnection | unique
    self.assertFalse(counter.changed.connect(self._note, joined))
    with self.assertRaises(TypeException):
      counter.changed.connect(self._note, 7)

  def test_none_and_object(self) -> None:
    """None crosses a signal of a program as no object and as an empty
    QVariant (finding 54); an object of a class of Python alone, which Qt
    has no QVariant of, crosses 'object' as itself (the ledger's P58)."""

    class Carrier(self.QObject):
      anything = Signal(object)
      handed = Signal(self.QObject)

    class Plain:
      """No value of Qt."""

    carrier = Carrier()
    carrier.anything.connect(self._note)
    carrier.handed.connect(self._note)
    carrier.anything.emit(None)
    carrier.anything.emit(5)
    carrier.handed.emit(None)
    self.assertEqual(self.seen, [(None,), (5,), (None,)])
    plain = Plain()
    carrier.anything.emit(plain)
    self.assertIs(self.seen[-1][0], plain)

  def test_numbers_out_of_range(self) -> None:
    """A number its type of C++ cannot hold raises OverflowError, never
    crossing as another number (finding 55)."""
    counter = self.Counter()
    counter.changed.connect(self._note)
    counter.changed.emit(2 ** 63 - 1)
    counter.changed.emit(-2 ** 63)
    for number in (2 ** 63, 2 ** 64 + 5, -2 ** 63 - 1):
      with self.assertRaises(OverflowError):
        counter.changed.emit(number)
    self.assertEqual(self.seen, [(2 ** 63 - 1,), (-2 ** 63,)])
    with self.assertRaises(OverflowError):
      Signal._checkRange(2 ** 32, -2 ** 31, 2 ** 32 - 1, 'int')

  def test_void_pointer_read_as_address(self) -> None:
    """A 'void *' is handed over as its address, never copied as a value
    (finding 79)."""
    self.assertIs(Signal._findPythonType(31), int)
    pointer = ctypes.c_void_p(0x1234)
    argv = (ctypes.c_void_p * 2)(None, ctypes.addressof(pointer))
    for given in (object, int):
      read = Signal._makeReader(given, 31)
      self.assertEqual(read(ctypes.addressof(argv), 1), 0x1234)
    empty = ctypes.c_void_p(None)
    argv[1] = ctypes.addressof(empty)
    self.assertEqual(
        Signal._makeReader(object, 31)(ctypes.addressof(argv), 1), 0)

  def test_text_with_nul(self) -> None:
    """Text crosses whole, a NUL in it too (finding 80)."""

    class Texty(self.QObject):
      text = Signal(str)

    texty = Texty()
    texty.text.connect(self._note)
    texty.text.emit('a\x00b')
    texty.text.emit('\u00e6\U0001f600')
    self.assertEqual(self.seen, [('a\x00b',), ('\u00e6\U0001f600',)])
    #  What a slot of a program gives back, put where Qt asked for it.
    from cutienator.occult import Rituals
    asked = Rituals.holdText('')
    argv = (ctypes.c_void_p * 1)(asked)
    Signal._giveBack(ctypes.addressof(argv), 10, 'c\x00d', str, 'texts')
    self.assertEqual(Rituals.releaseText(asked), 'c\x00d')

  @unittest.skipIf(sys.version_info < (3, 14), 'hints read on demand')
  def test_function_with_unknown_hint(self) -> None:
    """A function whose hint names nothing made connects, its hints left
    unread, from Python 3.14 on (finding 82)."""
    space = {}  # type: dict
    source = ('def unknown(value: NothingNamedSo) -> None:\n'
              '  seen.append(value)\n')
    space['seen'] = self.seen
    exec(compile(source, '<hinted>', 'exec', dont_inherit=True), space)
    counter = self.Counter()
    counter.changed.connect(space['unknown'])
    counter.changed.emit(3)
    self.assertEqual(self.seen, [3])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  The verifier of group "signal", review of 2026-12-12
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_hold_with_no_sender_ends_with_its_object(self) -> None:
    """The 'emit' of the signal of an object of a class of Qt, held with
    no sender, as the D-Bus receiver holds it, ends with its cute object,
    never read anew at an address no connection of Qt watches."""
    from cutienator.QtCore import QTimer
    timer = QTimer()
    held = Signal._holdSlot(timer.objectNameChanged.emit)
    self.assertIs(held().__self__._getTiedObject(), timer)
    #  Its C++ object waits for its removal, and no cute object of it is
    #  left: none is made anew around it.
    del timer
    gc.collect()
    self.assertIsNone(held())
    _removeLater()
    watched = self.Watched()
    held = Signal._holdSlot(watched.objectNameChanged.emit)
    self.assertIs(held().__self__._getTiedObject(), watched)
    del watched
    gc.collect()
    self.assertIsNone(held())

  def test_connection_type_of_qt_alone(self) -> None:
    """A join of members of another enum is no type of connection, nor
    is a join by '&'; a join of two ways of calling is refused; a way
    joined with 'UniqueConnection', or with 'AutoConnection', is one."""
    counter = self.Counter()
    kind, timer = self.Qt.ConnectionType, self.Qt.TimerType
    for wrong in (timer.CoarseTimer | timer.VeryCoarseTimer,
                  kind.QueuedConnection & kind.UniqueConnection,
                  kind.QueuedConnection | timer.CoarseTimer, 2):
      with self.assertRaises(TypeException):
        counter.changed.connect(self._note, wrong)
    with self.assertRaises(ValueError):
      counter.changed.connect(
          self._note, kind.DirectConnection | kind.QueuedConnection)
    self.assertIsNone(Signal.__sender_records__.get(
        (counter._addressAs('QObject'), 'changed'), None))
    self.assertTrue(counter.changed.connect(
        self._note, kind.DirectConnection | kind.UniqueConnection))
    self.assertTrue(counter.changed.connect(
        self.seen.append, kind.AutoConnection | kind.DirectConnection))
    counter.changed.emit(1)
    self.assertEqual(self.seen, [(1,), 1])

  def test_unique_gives_the_new_connection(self) -> None:
    """'connect' with 'UniqueConnection' of a function of two forms, one
    connected already, gives the connection of the other, made now; an
    empty one when both were connected."""
    from cutienator.QtCore import QObject

    class Receiver(QObject):
      def __init__(self) -> None:
        QObject.__init__(self)
        self.seen = []  # type: List[Any]

      @overload(int, int)
      def on(self, a: int, b: int) -> None:
        self.seen.append((a, b))

      @overload(int)
      def on(self, a: int) -> None:
        self.seen.append((a,))

    counter, receiver = self.Counter(), Receiver()
    unique = self.Qt.ConnectionType.UniqueConnection
    self.assertTrue(counter.derp[int, int].connect(receiver.on, unique))
    made = counter.derp.connect(receiver.on, unique)
    self.assertTrue(made)
    self.assertFalse(counter.derp.connect(receiver.on, unique))
    counter.derp.emit(1, 2)
    counter.derp.emit(3)
    self.assertEqual(receiver.seen, [(1, 2), (3,)])
    self.assertTrue(counter.derp.disconnect(made))
    counter.derp.emit(4)
    counter.derp.emit(5, 6)
    self.assertEqual(receiver.seen, [(1, 2), (3,), (5, 6)])

  def test_number_for_an_enum_is_a_member(self) -> None:
    """A whole number a signal hands to a function taking a member of an
    enum of Qt is that member; a number no member has raises
    ValueError where Python was, never made a member."""
    from cutienator.QtCore import QTimer
    counter, timer = self.Counter(), QTimer()
    counter.changed.connect(timer.setTimerType)
    counter.changed.emit(2)
    self.assertIs(timer.timerType(), self.Qt.TimerType.VeryCoarseTimer)
    with self.assertRaises(ValueError) as caught:
      counter.changed.emit(99)
    self.assertIn('TimerType', str(caught.exception))
    self.assertIs(timer.timerType(), self.Qt.TimerType.VeryCoarseTimer)

  def test_standing_of_an_ugly_with_no_cute_object(self) -> None:
    """'destroyed' hands None for an Ugly that was never given a cute
    object, as for one whose cute object is gone."""
    from cutienator.occult import Ugly
    place = ctypes.create_string_buffer(8)
    address = ctypes.addressof(place)
    ugly = Ugly()
    Ugly.__by_address__[address] = ugly
    try:
      self.assertIsNone(Signal._findStanding(address))
    finally:
      Ugly.__by_address__.pop(address, None)
    self.assertIsNone(Signal._findStanding(address))

  def test_widgets_in_a_process_of_its_own(self) -> None:
    """Runs 'TestCuteSignalWidgets' in a process of its own where the
    application here is no QApplication, as in a run of the whole
    suite, and passes where it passes there."""
    from cutienator.QtWidgets import QApplication
    if isinstance(self.app, QApplication):
      self.skipTest('TestCuteSignalWidgets runs in this process')
    import os
    import subprocess
    import cutienator
    found = os.path.dirname(os.path.dirname(os.path.abspath(
        cutienator.__file__)))
    paths = [found] + [
        os.path.abspath(each)
        for each in os.environ.get('PYTHONPATH', '').split(os.pathsep)
        if each]
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(paths))
    env.setdefault('QT_QPA_PLATFORM', 'offscreen')
    #  The folder this module is found in by its name, as 'tests' for
    #  'test_cute_signal', or the repository for 'tests.test_cute_signal'.
    folder = os.path.dirname(os.path.abspath(__file__))
    for _ in range(__name__.count('.')):
      folder = os.path.dirname(folder)
    name = '%s.TestCuteSignalWidgets' % __name__
    done = subprocess.run(
        [sys.executable, '-B', '-m', 'unittest', '-v', name],
        cwd=folder, env=env, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, universal_newlines=True, timeout=600)
    self.assertEqual(done.returncode, 0, done.stdout[-4000:])
    self.assertIn('\nOK', done.stdout)
    if 'skipped' in done.stdout:
      self.skipTest('the process of its own skipped: %s' % (
          done.stdout.strip().splitlines()[-1]))

  def test_no_slot_while_an_exception_is_kept(self) -> None:
    """While 'Rituals.keepException' keeps an exception, no function
    connected to a signal is called (its rule 2): 'exec' raises what a
    timer function raised once, and a function on 'aboutToQuit' that
    calls a ritual was called over and over, each time meeting the kept
    exception, keeping it again and stopping the loop anew (the verifier
    of group "rituals", review of 2026-12-12). It is called once, as the
    exception has left the loop (2026-12-23, the ledger's P240). Run in a
    process of its own, as 'exec' stops the loop of the application. A
    function connected afterwards is called."""
    done = _runChild(KEPT_CHILD)
    self.assertEqual(done.returncode, 0, done.stdout[-4000:])
    lines = done.stdout.splitlines()
    self.assertEqual(
        lines.count('exec raised raised in a timer function'), 1,
        done.stdout[-4000:])
    self.assertIn('calls 1', lines, done.stdout[-4000:])
    self.assertIn('kept at end False', lines, done.stdout[-4000:])
    self.assertIn('after [7]', lines, done.stdout[-4000:])

  def test_source_location_read_as_a_tuple(self) -> None:
    """QtRemoteObjects' pair QRemoteObjectSourceLocation, by either name
    QMetaType gives it, is handed to Python as a tuple (name, info), read
    by the rituals 'ritual_cute_ro_source_location_name' and
    'ritual_cute_ro_source_location_info', never as the QVariantList
    'CuteValue.findKind' takes a tuple for (gaps of 2026-12-12, group
    sensors_remote). QtRemoteObjects need not be installed: the
    meta-type and the rituals are stood in for."""
    from cutienator.occult import Rituals
    from cutienator.QtRemoteObjects import QRemoteObjectSourceLocationInfo
    for name in ('std::pair<QString, QRemoteObjectSourceLocationInfo>',
                 'QRemoteObjectSourceLocation'):
      with self.subTest(name=name):
        metaType = mock.MagicMock()
        metaType.return_value.name.return_value = name
        metaType.return_value.flags.return_value.value = 0
        called = []  # type: List[Any]

        def callFrom(part: str, ritual: str, *args: Any) -> Any:
          called.append((part, ritual) + args)
          if ritual.endswith('_name'):
            return 'Thing'
          return 0x5678

        owning = mock.MagicMock(return_value='the info')
        handed = (ctypes.c_void_p * 3)(None, 0x1234, None)
        with mock.patch('cutienator.QtCore.QMetaType', metaType), (
            mock.patch.object(Rituals, 'callFrom', callFrom)), (
            mock.patch.object(
                QRemoteObjectSourceLocationInfo, '_cuteOwning', owning)):
          self.assertIs(Signal._findPythonType(0x10001), tuple)
          for given in (tuple, object):
            read = Signal._makeReader(given, 0x10001)
            self.assertEqual(
                read(ctypes.addressof(handed), 1), ('Thing', 'the info'))
          with self.assertRaises(TypeError):
            Signal._makeReader(int, 0x10001)
        part = 'QtRemoteObjects'
        self.assertEqual(called[:2], [
            (part, 'ritual_cute_ro_source_location_name', 0x1234),
            (part, 'ritual_cute_ro_source_location_info', 0x1234)])
        owning.assert_called_with(0x5678)

  def test_remote_object_added_to_a_function(self) -> None:
    """A function of Python connected to 'QRemoteObjectNode.
    remoteObjectAdded' gets the tuple (name, info) emitted. Skipped,
    naming the ritual, where QtRemoteObjects or the rituals are not
    built here."""
    from cutienator.QtRemoteObjects import (
        QRemoteObjectNode, QRemoteObjectSourceLocationInfo)
    from cutienator.QtCore import QUrl
    try:
      node = QRemoteObjectNode()
      info = QRemoteObjectSourceLocationInfo(
          'Thing', QUrl('local:registry'))
      seen = []  # type: List[Any]
      node.remoteObjectAdded.connect(seen.append)
      node.remoteObjectAdded.emit(('Thing', info))
    except NotImplementedError as exception:
      if not _isNotBuilt(exception):
        raise
      self.skipTest(str(exception))
    self.assertEqual(len(seen), 1)
    name, found = seen[0]
    self.assertEqual(name, 'Thing')
    self.assertIsInstance(found, QRemoteObjectSourceLocationInfo)
    self.assertEqual(found.typeName, 'Thing')


  def test_the_type_a_form_names(self) -> None:
    """'_findFormType' gives the class of the signal for 'THIS', a class
    as it is, the class a placeholder of 'WAIT' stands for once it is
    made, and for one still waiting the type the meta-type says, which
    makes the class, or the placeholder where the meta-type names none
    (the ledger's P23)."""
    from worktoy.core.sentinels import THIS
    from cutienator.cute import CuteMixin
    from cutienator.QtCore import QMetaType, QObject, QTime
    find = Signal._findFormType
    self.assertIs(find(THIS, QTime, 0), QTime)
    for plain in (int, str, QObject, type(None), object):
      self.assertIs(find(plain, QObject, 0), plain)
    made = MetaCute.WAIT['QObject']
    self.assertIs(made, QObject)
    self.assertIs(find(made, QObject, 0), QObject)
    #  A placeholder read before its class was made is still the
    #  placeholder after, and stands for the class.
    waiting = MetaCute.WAIT['FormTypeLateP23']
    self.assertEqual(
        MetaCute.findPlaceholderName(waiting), 'FormTypeLateP23')
    timeId = QMetaType.fromType(QTime).id()
    with mock.patch.object(
        Signal, '_findPythonType', side_effect=TypeError('no class')):
      self.assertIs(find(waiting, QObject, timeId), waiting)
    with mock.patch.object(
        Signal, '_findPythonType', return_value=QTime) as asked:
      self.assertIs(find(waiting, QObject, timeId), QTime)
    asked.assert_called_once_with(timeId)
    #  The meta-type itself, with nothing put in its place: QTime.
    self.assertIs(find(waiting, QObject, timeId), QTime)

    class FormTypeLateP23(CuteMixin, metaclass=MetaCute):
      """The class the placeholder waited for."""

    self.assertIs(MetaCute.findLateClass(waiting), FormTypeLateP23)
    with mock.patch.object(Signal, '_findPythonType') as asked:
      self.assertIs(find(waiting, QObject, timeId), FormTypeLateP23)
    asked.assert_not_called()


class TestCuteSignalWidgets(BaseTest):
  """Signals of QtWidgets handing over objects and forms of one count,
  which want a QApplication; skipped where another application was made
  first in the run."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, a QApplication."""
    cls.app = _makeApp()
    from cutienator.QtWidgets import QApplication
    if not isinstance(cls.app, QApplication):
      raise unittest.SkipTest(
          'these tests need a QApplication, and another application '
          'was made before them in this run')

  def test_pointer_signal_to_overload(self) -> None:
    """'QMenu.triggered' hands its QAction to a method with an
    '@overload(QAction)' record (finding 13, the pointer signals)."""
    from cutienator.QtCore import QObject
    from cutienator.QtGui import QAction
    from cutienator.QtWidgets import QMenu

    class Handler(QObject):
      def __init__(self) -> None:
        QObject.__init__(self)
        self.seen = []  # type: List[Any]

      @overload(QAction)
      def onAction(self, action: QAction) -> None:
        self.seen.append(action.text())

    menu, handler = QMenu(), Handler()
    action = menu.addAction('hello')
    menu.triggered.connect(handler.onAction)
    action.trigger()
    self.assertEqual(handler.seen, ['hello'])

  def test_completer_forms(self) -> None:
    """'QCompleter.activated' of a QString or a QModelIndex: a method
    with an '@overload(QModelIndex)' record connects the QModelIndex
    form, and the types in brackets name one (findings 51 and 52)."""
    from cutienator.QtCore import QModelIndex, QObject, QStringListModel
    from cutienator.QtWidgets import QCompleter

    class Receiver(QObject):
      def __init__(self) -> None:
        QObject.__init__(self)
        self.seen = []  # type: List[Any]

      @overload(QModelIndex)
      def onIndex(self, index: QModelIndex) -> None:
        self.seen.append(('index', index.row()))

      @overload(str)
      def onEither(self, text: str) -> None:
        self.seen.append(('either', text))

      @overload(QModelIndex)
      def onEither(self, index: QModelIndex) -> None:
        self.seen.append(('either', index.row()))

    completer, receiver = QCompleter(), Receiver()
    model = QStringListModel(['a', 'b'])
    completer.activated.connect(receiver.onIndex)
    completer.activated.emit(model.index(1, 0))
    completer.activated.emit('text')
    self.assertEqual(receiver.seen, [('index', 1)])
    del receiver.seen[:]
    completer.activated.disconnect()
    completer.activated.connect(receiver.onEither)
    completer.activated.emit('text')
    completer.activated.emit(model.index(0, 0))
    self.assertEqual(receiver.seen, [('either', 'text'), ('either', 0)])
    completer.activated.disconnect()
    seen = []  # type: List[Any]
    completer.activated[str].connect(seen.append)
    completer.activated['QModelIndex'].connect(
        lambda index: seen.append(index.row()))
    completer.activated.emit('typed')
    completer.activated.emit(model.index(0, 0))
    self.assertEqual(seen, ['typed', 0])
    with self.assertRaises(KeyError):
      completer.activated[int]

  def test_emit_in_brackets(self) -> None:
    """The 'emit' of a signal of Qt read with types in brackets takes the
    arguments of that form alone, never emitting another form by their
    types (the verifier of group "signal", review of 2026-12-12)."""
    from cutienator.QtCore import QModelIndex, QStringListModel
    from cutienator.QtWidgets import QCompleter
    completer = QCompleter()
    model = QStringListModel(['a', 'b'])
    seen = []  # type: List[Any]
    completer.activated[str].connect(seen.append)
    completer.activated['QModelIndex'].connect(
        lambda index: seen.append(index.row()))
    with self.assertRaises(TypeError):
      completer.activated[QModelIndex].emit('text')
    with self.assertRaises(TypeError):
      completer.activated[str].emit(model.index(1, 0))
    self.assertEqual(seen, [])
    completer.activated[QModelIndex].emit(model.index(1, 0))
    completer.activated['QString'].emit('typed')
    self.assertEqual(seen, [1, 'typed'])

  def test_emit_in_brackets_takes_a_member_number(self) -> None:
    """A bracketed 'emit' takes a whole number a member of the enum it
    names has, as the plain 'emit' does (the verifier of the repair
    round, review of 2026-12-12)."""
    from cutienator.QtCore import Qt
    from cutienator.QtWidgets import QToolBar
    bar = QToolBar()
    seen = []  # type: List[Any]
    bar.orientationChanged.connect(seen.append)
    bar.orientationChanged[Qt.Orientation].emit(2)
    self.assertEqual(seen, [Qt.Orientation.Vertical])
    with self.assertRaises(TypeError):
      bar.orientationChanged[Qt.Orientation].emit(3)

  def test_emit_in_brackets_takes_an_implicit_source(self) -> None:
    """A bracketed 'emit' takes what the class it names is made of as
    C++ would, by its '__implicit_from__', as the plain 'emit' does: a
    QPersistentModelIndex where QModelIndex is named (the verifier of
    the repair round, review of 2026-12-12)."""
    from cutienator.QtCore import (
        QModelIndex, QPersistentModelIndex, QStringListModel)
    from cutienator.QtWidgets import QCompleter
    completer = QCompleter()
    model = QStringListModel(['a', 'b'])
    seen = []  # type: List[Any]
    completer.activated['QModelIndex'].connect(
        lambda index: seen.append(index.row()))
    persistent = QPersistentModelIndex(model.index(1, 0))
    completer.activated[QModelIndex].emit(persistent)
    self.assertEqual(seen, [1])
    with self.assertRaises(TypeError):
      completer.activated[str].emit(persistent)
    self.assertEqual(seen, [1])

  def test_hold_of_a_removed_child_ends(self) -> None:
    """The 'emit' of the signal of a child Qt made, held with no sender
    as the D-Bus receiver holds it, ends when its cute object goes,
    never read anew at the address of a C++ object Qt has removed (the
    verifier of group "signal", review of 2026-12-12)."""
    from cutienator.QtWidgets import QMainWindow
    window = QMainWindow()
    bar = window.statusBar()
    held = Signal._holdSlot(bar.messageChanged.emit)
    del bar
    gc.collect()
    window.deleteLater()
    del window
    _removeLater()
    self.assertIsNone(held())
