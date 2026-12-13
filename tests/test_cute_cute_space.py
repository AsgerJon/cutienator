"""
TestCuteCuteSpace tests 'CuteSpace', the namespace the body of a cute
class runs in.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import types
from unittest import mock

from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.mcls import BaseObject
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.waitaminute.dispatch import DuplicateSignature
from worktoy.waitaminute.meta import HookException
from worktoy.waitaminute.meta import MixedMethodKind
from worktoy.work_test import BaseTest

from cutienator.cute import CuteFlags, CuteNum, CuteSpace
from cutienator.cute import DoorNumber, MetaCute
from cutienator.occult import Rituals


class _Mode(CuteNum):
  """An enum a method of a test takes as its number."""
  Fast = Kee[int](1)


class _Option(CuteFlags):
  """Flags a method of a test takes as its number."""
  Wide = 0x2


class _Shade:
  """Stands for a class of Qt, 'QShade', of which a 'QPaint' is made
  unasked."""
  __qt_class__ = 'QShade'


class _DeepShade(_Shade):
  """A class built on '_Shade', which is made a 'QPaint' of as well."""


class TestCuteCuteSpace(BaseTest):
  """
  Tests 'CuteSpace' through class bodies: what a body reads, the
  signatures that wait for a late class, and the doors through which an
  overloaded name is called when no signature takes the call.

  What to know before adding a test
  ---------------------------------

  - Each test has a fresh record of the waiting fields of 'MetaCute',
    and a metaclass of its own based on it, 'self.Meta'. A late class
    of a test is made by 'self.Meta' and waited for through
    'self.Meta.WAIT', so the late classes of a test may have any name
    no class of Qt has: worktoy keeps one late name for one class of a
    metaclass and those based on it, for the whole program.
  - A class body reads the names its file imported, 'overload' too.
  """

  def setUp(self) -> None:
    """A fresh record of the waiting fields, and a metaclass of the
    test's own."""
    super().setUp()
    patcher = mock.patch.object(MetaCute, '__waiting_fields__', dict())
    patcher.start()
    self.addCleanup(patcher.stop)

    class Meta(MetaCute):
      """The metaclass of the late classes of one test."""

    self.Meta = Meta

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_cute_body_runs_in_it(self) -> None:
    """'MetaCute' gives a body a 'CuteSpace', which knows its class once
    the class is made, once."""
    space = MetaCute.__prepare__('QCutie', ())
    self.assertIsInstance(space, CuteSpace)
    with self.assertRaises(RuntimeError) as caught:
      space.getCuteClass()
    self.assertIn("'QCutie' is not made yet", str(caught.exception))

    class QCutie(metaclass=MetaCute):
      pass

    space = QCutie.getNamespace()
    self.assertIs(space.getCuteClass(), QCutie)
    with self.assertRaises(RuntimeError):
      space.setCuteClass(QCutie)

  def test_a_body_reads_what_its_file_has(self) -> None:
    """The namespace answers no name the body did not bind, 'overload'
    neither: Python then reads it in the file."""
    space = MetaCute.__prepare__('QCutie', ())
    for name in ('overload', 'nothing'):
      with self.subTest(name=name):
        with self.assertRaises(KeyError):
          space[name]
    space['overload'] = 'own'
    self.assertEqual(space['overload'], 'own')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PLAIN SIGNATURES   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_plain_signatures_are_worktoys(self) -> None:
    """Signatures naming no late class are worktoy's, in the order
    written, and wait for nothing."""

    class QCutie(metaclass=MetaCute):
      @overload(int)
      def size(self, n: int) -> str:
        return 'int %d' % n

      @overload(str)
      def size(self, s: str) -> str:
        return 'str %s' % s

    self.assertEqual(QCutie().size(3), 'int 3')
    self.assertEqual(QCutie().size('x'), 'str x')
    space = QCutie.getNamespace()
    self.assertEqual([[*s] for s, _ in space.getOverloads()['size']],
                     [[int], [str]])
    self.assertEqual(QCutie.getWaitingAt('size'), ())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WAITING SIGNATURES   # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_signature_waits_until_the_late_class_is_made(self) -> None:
    """A signature naming the placeholder 'WAIT' gives takes no call
    until the late class is made; then it takes the class, in the place
    it was written."""
    WAIT = self.Meta.WAIT

    class QWaiter(metaclass=MetaCute):
      @overload(int)
      def take(self, n: int) -> str:
        return 'int'

      @overload(WAIT['QLater'])
      def take(self, later: object) -> str:
        return 'later'

      @overload(object)
      def take(self, anything: object) -> str:
        return 'anything'

    self.assertEqual(QWaiter.getWaitingAt('take'), ('QLater',))
    self.assertEqual(QWaiter().take(1), 'int')

    class QLater(metaclass=self.Meta):
      pass

    self.assertEqual(QWaiter.getWaitingAt('take'), ())
    self.assertEqual(QWaiter().take(QLater()), 'later')
    self.assertEqual([[*s] for s, _ in QWaiter.getNamespace().getOverloads()[
        'take']], [[int], [QLater], [object]])

  def test_a_name_of_waiting_signatures_alone(self) -> None:
    """A name whose every signature waits refuses every call through its
    door until then."""
    WAIT = self.Meta.WAIT

    class QWaiter(metaclass=MetaCute):
      @overload(WAIT['QLater'])
      def take(self, later: object) -> str:
        return 'later'

    with self.assertRaises(DispatchException):
      QWaiter().take(1)

    class QLater(metaclass=self.Meta):
      pass

    self.assertEqual(QWaiter().take(QLater()), 'later')

  def test_two_late_classes_in_one_signature(self) -> None:
    """A signature naming two late classes waits for both."""
    WAIT = self.Meta.WAIT

    class QWaiter(metaclass=MetaCute):
      @overload(WAIT['QFirst'], WAIT['QSecond'])
      def take(self, a: object, b: object) -> str:
        return 'both'

    class QFirst(metaclass=self.Meta):
      pass

    self.assertEqual(QWaiter.getWaitingAt('take'), ('QSecond',))

    class QSecond(metaclass=self.Meta):
      pass

    self.assertEqual(QWaiter().take(QFirst(), QSecond()), 'both')

  def test_kinds_of_method_waiting(self) -> None:
    """A static or class method waits as an ordinary one does; mixing
    the two at one name is refused."""
    WAIT = self.Meta.WAIT

    class QWaiter(metaclass=MetaCute):
      @staticmethod
      @overload(WAIT['QLater'])
      def make(later: object) -> str:
        return 'static'

      @classmethod
      @overload(WAIT['QLater'])
      def build(cls, later: object) -> str:
        return cls.__name__

    class QLater(metaclass=self.Meta):
      pass

    self.assertEqual(QWaiter.make(QLater()), 'static')
    self.assertEqual(QWaiter.build(QLater()), 'QWaiter')
    with self.assertRaises((MixedMethodKind, HookException)):

      class QMixed(metaclass=MetaCute):
        @staticmethod
        @overload(WAIT['QLaterMixed'])
        @classmethod
        @overload(int)
        def make(cls, value: object) -> str:
          return 'mixed'

  def test_two_functions_at_one_waiting_signature(self) -> None:
    """Two functions at one waiting signature are refused: the
    placeholder of a name is one class."""
    WAIT = self.Meta.WAIT
    with self.assertRaises((DuplicateSignature, HookException)):

      class QWaiter(metaclass=MetaCute):
        @overload(WAIT['QLater'])
        def take(self, later: object) -> str:
          return 'one'

        @overload(WAIT['QLater'])
        def take(self, later: object) -> str:
          return 'two'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOORS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _cutie(self) -> type:
    """A cute class whose methods take numbers, each kind of method."""

    class QCutie(metaclass=MetaCute):
      @overload(int)
      def size(self, n: int) -> str:
        return 'size %d %s' % (n, type(n).__name__)

      @staticmethod
      @overload(int)
      def make(n: int) -> str:
        return 'make %d %s' % (n, type(n).__name__)

      @classmethod
      @overload(int)
      def build(cls, n: int) -> str:
        return 'build %s %d' % (cls.__name__, n)

      @overload(int)
      def both(self, n: int) -> str:
        return 'both on %s' % type(self).__name__

      @staticmethod
      @overload(str)
      def both(s: str) -> str:
        return 'both static'

    return QCutie

  def test_the_doors_of_each_kind(self) -> None:
    """A name of methods has one door, one of class methods or static
    methods its own, and one of methods and static methods both."""
    space = self._cutie().getNamespace()
    for name, kinds in (('size', (None,)), ('make', (staticmethod,)),
                        ('build', (classmethod,)),
                        ('both', (None, staticmethod))):
      with self.subTest(name=name):
        self.assertEqual(space._findDoorKinds(name), kinds)
        doors = space._getDoors(name)
        self.assertEqual([kind for _, kind in doors], [*kinds])
        self.assertIs(space._getDoors(name), doors)

  def test_a_member_passes_as_its_number(self) -> None:
    """A member of an enum, or a value of flags, no signature takes is
    handed in again as its number, by each kind of method."""
    QCutie = self._cutie()
    self.assertEqual(QCutie().size(_Mode.Fast), 'size 1 DoorNumber')
    self.assertEqual(QCutie.make(_Option.Wide), 'make 2 DoorNumber')
    self.assertEqual(QCutie.build(_Mode.Fast), 'build QCutie 1')
    self.assertEqual(QCutie().both(_Mode.Fast), 'both on QCutie')

  def test_what_no_signature_takes_is_refused(self) -> None:
    """What no signature takes, once handed in again, is refused by the
    dispatcher of the name."""
    QCutie = self._cutie()
    for call in (lambda: QCutie().size(2.5), lambda: QCutie.make('x'),
                 lambda: QCutie.build(None)):
      with self.subTest(call=call):
        with self.assertRaises(DispatchException):
          call()

  def test_a_door_is_not_passed_twice(self) -> None:
    """A try no signature takes comes back to its door, which takes it
    as not taken and refuses the call; a call reaching the door while
    the door swaps passes it as any other."""
    QCutie = self._cutie()
    space = QCutie.getNamespace()
    door, _ = space._getDoors('size')[0]
    cutie = QCutie()
    with mock.patch.object(DoorNumber, '__new__',
                           side_effect=lambda cls, n: door(cutie, 1)):
      with self.assertRaises(DispatchException) as caught:
        door(cutie, _Mode.Fast)
    self.assertEqual(caught.exception.posArgs, (_Mode.Fast,))
    self.assertEqual(CuteSpace._getTries(), [])

  def test_a_nested_call_on_the_same_object_passes(self) -> None:
    """A call of the name on the same object, made inside the function a
    try of the door went to, passes the door as any other call does:
    Qt calls back into Python inside a call, as 'event' inside
    'setProperty'."""
    ran = []

    class QCutie(metaclass=MetaCute):
      @overload(str, int)
      def setData(self, key: str, role: int) -> bool:
        ran.append((key, type(role).__name__))
        if key == 'outer':
          self.setData('inner', _Mode.Fast)
        return True

    cutie = QCutie()
    self.assertTrue(cutie.setData('outer', _Mode.Fast))
    self.assertEqual(ran, [('outer', 'DoorNumber'),
                           ('inner', 'DoorNumber')])
    self.assertEqual(CuteSpace._getTries(), [])

  def test_a_refusal_inside_a_try_is_raised_as_it_is(self) -> None:
    """A refusal of the name raised inside the function a try of the
    door went to is no refusal of the try: it comes out as it is, and no
    other signature is tried."""
    ran = []

    class Box:
      """A class C++ makes of text unasked."""
      __implicit_from__ = ('str',)

      def __init__(self, text: str) -> None:
        self.text = text

    class QCutie(metaclass=MetaCute):
      @overload(Box, _Mode)
      def setData(self, box: Box, mode: _Mode) -> bool:
        ran.append('Box, _Mode')
        return True

      @overload(str, int)
      def setData(self, key: str, role: int) -> bool:
        ran.append('str, int')
        QCutie().setData(2.5)
        return False

    with self.assertRaises(DispatchException) as caught:
      QCutie().setData('key', _Mode.Fast)
    self.assertEqual(caught.exception.posArgs, (2.5,))
    self.assertEqual(ran, ['str, int'])

  def test_a_refusal_on_the_same_object_inside_a_try(self) -> None:
    """A refused call of the name on the same object inside the function
    a try went to comes out as it is too, and the function runs once."""
    ran = []

    class QCutie(metaclass=MetaCute):
      @overload(int)
      def size(self, n: int) -> str:
        ran.append(n)
        return self.size('not a number')

    with self.assertRaises(DispatchException) as caught:
      QCutie().size(_Mode.Fast)
    self.assertEqual(caught.exception.posArgs, ('not a number',))
    self.assertEqual(ran, [1])

  def test_a_function_refusing_its_own_call_runs_once(self) -> None:
    """A function that refuses the very call it got, by a refusal of its
    own name, runs once: what 'findImplicit' gives is that same call,
    and the door does not try it again."""
    ran = []

    class QCutie(metaclass=MetaCute):
      @overload(int)
      def size(self, n: int) -> str:
        ran.append(n)
        raise DispatchException(QCutie.__dict__['size'], (n,))

      @overload(float)
      def size(self, n: float) -> str:
        ran.append('float')
        return 'float'

    with self.assertRaises(DispatchException) as caught:
      QCutie().size(_Mode.Fast)
    self.assertEqual(caught.exception.posArgs, (_Mode.Fast,))
    self.assertEqual(ran, [1])
    self.assertEqual(CuteSpace._getTries(), [])

  def test_the_same_call_by_equal_arguments(self) -> None:
    """Two lists of arguments are the same call where they are as many,
    and each is the very object of the other, or of its type and equal
    to it; else they are not."""
    shade = _Shade()
    same = CuteSpace._isEqualCall
    self.assertTrue(same((DoorNumber(1), shade), [DoorNumber(1), shade]))
    self.assertTrue(same((), []))
    self.assertFalse(same((DoorNumber(1),), (1,)))
    self.assertFalse(same((DoorNumber(1),), (DoorNumber(2),)))
    self.assertFalse(same((shade,), (_Shade(),)))
    self.assertFalse(same((DoorNumber(1),), (DoorNumber(1), shade)))

  def test_a_dispatch_of_another_name_is_raised_as_it_is(self) -> None:
    """A refused call of another name inside the function is not taken
    for one of this name."""

    class QCutie(metaclass=MetaCute):
      @overload(int)
      def size(self, n: int) -> str:
        return self.other('not an int')

      @overload(int)
      def other(self, n: int) -> str:
        return 'other'

    with self.assertRaises(DispatchException) as caught:
      QCutie().size(_Mode.Fast)
    dispatcher = QCutie.__dict__['other']
    self.assertIs(caught.exception.dispatch, dispatcher)

  def test_a_fallback_of_its_own(self) -> None:
    """A name with a fallback of its own keeps it, and gets no door."""

    class QCutie(metaclass=MetaCute):
      @overload(int)
      def size(self, n: int) -> str:
        return 'int'

      @overload.fallback
      def size(self, *args: object) -> str:
        return 'fallback'

    self.assertEqual(QCutie().size(_Mode.Fast), 'fallback')
    self.assertEqual(QCutie().size(2.5), 'fallback')

  def test_a_fallback_and_a_door_of_another_kind(self) -> None:
    """A name with a fallback of one kind and functions of another gets
    a door for the other."""

    class QCutie(metaclass=MetaCute):
      @overload(int)
      def both(self, n: int) -> str:
        return 'method'

      @staticmethod
      @overload(str)
      def both(s: str) -> str:
        return 'static'

      @staticmethod
      @overload.fallback
      def both(*args: object) -> str:
        return 'static fallback'

    self.assertEqual(QCutie().both(3), 'method')
    self.assertEqual(QCutie.both('x'), 'static')
    self.assertEqual(QCutie.both(2.5), 'static fallback')
    space = QCutie.getNamespace()
    kinds = [kind for _, kind in space.collectFunctionKinds('both')]
    self.assertIn(staticmethod, kinds)

  def test_a_door_of_class_methods_beside_methods(self) -> None:
    """At a name of methods beside class methods the door is a class
    method; what it reads through the class refuses for the name."""

    class QCutie(metaclass=MetaCute):
      @overload(int)
      def mix(self, n: int) -> str:
        return 'method'

      @classmethod
      @overload(str)
      def mix(cls, s: str) -> str:
        return 'class'

    space = QCutie.getNamespace()
    self.assertEqual(space._findDoorKinds('mix'), (classmethod,))
    self.assertEqual(QCutie().mix(1), 'method')
    self.assertEqual(QCutie.mix('x'), 'class')
    with self.assertRaises(DispatchException) as caught:
      QCutie().mix(2.5)
    self.assertIs(caught.exception.dispatch, QCutie.__dict__['mix'])

  def test_a_refusal_through_the_class_is_the_names(self) -> None:
    """A refusal by the dispatcher a name keeps for calls through the
    class is a refusal of the name, and the door refuses the call as
    written. No class body found so far makes a door reach it, so a
    stand-in dispatcher holds it here."""
    space = MetaCute.__prepare__('QCutie', ())
    door = space._createDoor('take', staticmethod)
    onClass = object()

    def refuse(receiver: object, *args: object) -> None:
      """Refuses the call it is handed, as worktoy's dispatch function
      does, which names the call without what it is handed first."""
      raise DispatchException(onClass, args)

    class Dispatcher:
      """Stands in for the dispatcher of the name."""
      __class_dispatcher__ = onClass

      def __get__(self, instance: object, owner: type) -> object:
        return refuse

      def _getDeclaredSigs(self) -> list:
        """No signature, so nothing is made unasked."""
        return []

    class Owner:
      """Stands in for the class the body became."""
      take = Dispatcher()

      @staticmethod
      def getWaitingAt(name: str) -> tuple:
        """Waits for nothing at any name."""
        return ()

    space.setCuteClass(Owner)
    with self.assertRaises(DispatchException) as caught:
      door(_Mode.Fast)
    self.assertIs(caught.exception.dispatch, Owner.__dict__['take'])

  def test_no_fallbacks_for_a_name_with_nothing(self) -> None:
    """A name with nothing on record and nothing waiting has no
    fallbacks, and no doors are made for it."""
    space = self._cutie().getNamespace()
    self.assertEqual(space.collectFallbacks('nothing'), [])


  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  INHERITED  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_class_built_on_a_waiting_class(self) -> None:
    """A class built on a class whose signature waits waits too, and
    takes the late class with it; its inherited spaces are kept."""
    WAIT = self.Meta.WAIT

    class QBase(metaclass=MetaCute):
      @overload(WAIT['QLater'])
      def take(self, later: object) -> str:
        return 'base'

    class QDerived(QBase):
      @overload(int)
      def take(self, n: int) -> str:
        return 'derived'

    space = QDerived.getNamespace()
    self.assertEqual(QDerived.getWaitingAt('take'), ('QLater',))
    self.assertIs(space._getInheritedSpaces('take'),
                  space._getInheritedSpaces('take'))

    class QLater(metaclass=self.Meta):
      pass

    self.assertEqual(QDerived().take(QLater()), 'base')
    self.assertEqual(QDerived().take(1), 'derived')
    self.assertEqual(QDerived.getWaitingAt('take'), ())

  def test_a_cute_class_built_on_a_plain_one(self) -> None:
    """Classes along the way whose namespace is no 'CuteSpace' are
    passed by."""

    class Plain(BaseObject):
      def other(self) -> str:
        return 'plain'

    class QCutie(Plain, metaclass=MetaCute):
      @overload(int)
      def size(self, n: int) -> str:
        return 'int'

    space = QCutie.getNamespace()
    self.assertIn('size', space.getOverloadNames())
    self.assertIsNone(space.collectFallback('other'))
    self.assertEqual(QCutie().other(), 'plain')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  A FUNCTION READ BEFORE ITS CLASS CAME  # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_function_read_before_the_late_class_came(self) -> None:
    """A function read off an object before the late class was made
    takes the late class all the same: the door tries the call again
    on the function as it is now."""
    WAIT = self.Meta.WAIT

    class QWaiter(metaclass=MetaCute):
      @overload(WAIT['QLater'])
      def take(self, later: object) -> str:
        return 'later'

    waiter = QWaiter()
    early = waiter.take

    class QLater(metaclass=self.Meta):
      pass

    self.assertEqual(early(QLater()), 'later')


class TestCuteImplicit(BaseTest):
  """
  Tests what a door makes of an argument no signature takes, as C++
  converts it unasked: an object of the class a signature takes, made
  of the argument when that class names it in '__implicit_from__'.
  """

  def setUp(self) -> None:
    """A fresh record of the waiting fields, and a metaclass of the
    test's own, as in 'TestCuteCuteSpace'."""
    super().setUp()
    patcher = mock.patch.object(MetaCute, '__waiting_fields__', dict())
    patcher.start()
    self.addCleanup(patcher.stop)

    class Meta(MetaCute):
      """The metaclass of the late classes of one test."""

    self.Meta = Meta

  def _classes(self) -> tuple:
    """A class made unasked of a shade, text, a mode or a number, one
    made of nothing so, and a class whose methods take them."""

    class QPaint(metaclass=MetaCute):
      __implicit_from__ = ('QShade', 'str', '_Mode', 'float')

      @overload(_Shade)
      def __init__(self, shade: _Shade) -> None:
        self.made = 'shade'

      @overload(str)
      def __init__(self, text: str) -> None:
        self.made = 'text'

      @overload(_Mode)
      def __init__(self, mode: _Mode) -> None:
        self.made = 'mode'

      @overload(float)
      def __init__(self, number: float) -> None:
        self.made = 'number'

    class QPlain(metaclass=MetaCute):
      @overload(int)
      def __init__(self, number: int) -> None:
        self.made = 'plain'

    class QPaintTaker(metaclass=MetaCute):
      @overload(QPaint)
      def fill(self, paint: QPaint) -> str:
        return paint.made

      @overload(QPaint, float)
      def place(self, paint: QPaint, x: float) -> str:
        return '%s %s' % (paint.made, x)

      @overload(QPaint, _Mode)
      def tint(self, paint: QPaint, mode: _Mode) -> str:
        return '%s %s' % (paint.made, mode.name)

      @overload(QPlain)
      def wipe(self, plain: QPlain) -> str:
        return plain.made

    return QPaint, QPlain, QPaintTaker

  def test_what_a_class_is_made_of_unasked(self) -> None:
    """A class of Qt and one built on it, text, a member of an enum and
    a whole number where a number with a fraction is named."""
    _, _, QPaintTaker = self._classes()
    painter = QPaintTaker()
    for given, made in ((_Shade(), 'shade'), (_DeepShade(), 'shade'),
                        ('red', 'text'), (_Mode.Fast, 'mode'),
                        (3, 'number')):
      with self.subTest(given=given):
        self.assertEqual(painter.fill(given), made)

  def test_the_other_arguments_fit_as_they_are(self) -> None:
    """Beside the argument made anew, a whole number fits a number with
    a fraction, and a number Qt named fits its enum."""
    _, _, QPaintTaker = self._classes()
    painter = QPaintTaker()
    self.assertEqual(painter.place(_Shade(), 2), 'shade 2.0')
    self.assertEqual(painter.tint(_Shade(), 1), 'shade Fast')

  def test_what_is_made_of_nothing_unasked(self) -> None:
    """Something no class names, a member of another enum, a class that
    names nothing, a call of another length, and a number no member of
    an enum has are refused."""
    _, _, QPaintTaker = self._classes()
    painter = QPaintTaker()
    for call in (lambda: painter.fill(b'red'),
                 lambda: painter.fill(_Option.Wide),
                 lambda: painter.wipe(_Shade()),
                 lambda: painter.place(_Shade()),
                 lambda: painter.place(_Shade(), 'x'),
                 lambda: painter.tint(_Shade(), 99)):
      with self.subTest(call=call):
        with self.assertRaises(DispatchException):
          call()

  def test_a_late_class_is_made_for_a_call(self) -> None:
    """A call no signature takes, at a name whose signatures wait for a
    late class, has the late class made by the first part of Qt that has
    it, which builds the dispatchers again, of a class built on the
    waiting one too; the call is then taken, here converted."""
    made, WAIT, Meta = [], self.Meta.WAIT, self.Meta

    def bring(name: str) -> type:
      if name != 'QLateBrush':
        raise AttributeError(name)

      class QLateBrush(metaclass=Meta):
        __implicit_from__ = ('str',)

        @overload(str)
        def __init__(self, text: str) -> None:
          self.text = text

      made.append(QLateBrush)
      return QLateBrush

    class QLateWidget(metaclass=MetaCute):
      @overload(WAIT['QLateBrush'])
      def setBrush(self, brush: object) -> str:
        return brush.text

      @overload(WAIT['QLateBrush'], int)
      def setBrush(self, brush: object, width: int) -> str:
        return '%s %d' % (brush.text, width)

      @overload(WAIT['QLateBrush'])
      def setFill(self, brush: object) -> str:
        return brush.text

    class Gutter(QLateWidget):
      pass

    bare = types.ModuleType('cutienator.QtBare')
    fake = types.ModuleType('cutienator.QtFake')
    fake.__getattr__ = bring
    parts = {'cutienator.QtBare': bare, 'cutienator.QtFake': fake}
    with mock.patch.object(Rituals, 'getComponents',
                           return_value=('QtBare', 'QtFake')):
      with mock.patch.dict(sys.modules, parts):
        self.assertEqual(Gutter().setBrush('red'), 'red')
    self.assertEqual(len(made), 1)
    self.assertEqual(Gutter().setBrush(made[0]('blue'), 2), 'blue 2')
    self.assertEqual(QLateWidget().setFill('green'), 'green')

  def test_a_late_class_no_part_has(self) -> None:
    """A late class no part of Qt has is not made, and the call is
    refused."""
    WAIT = self.Meta.WAIT

    class QLonely(metaclass=MetaCute):
      @overload(WAIT['QNowhere'])
      def take(self, thing: object) -> None:
        pass

    bare = types.ModuleType('cutienator.QtBare')
    with mock.patch.object(Rituals, 'getComponents',
                           return_value=('QtBare',)):
      with mock.patch.dict(sys.modules, {'cutienator.QtBare': bare}):
        self.assertIs(CuteSpace.makeLateClasses(QLonely, 'take'), False)
        with self.assertRaises(DispatchException):
          QLonely().take('x')

  def test_nothing_is_made_where_everything_fits(self) -> None:
    """Where each argument fits a signature as it is, nothing is made
    and nothing given."""
    QPaint, _, QPaintTaker = self._classes()
    dispatcher = QPaintTaker.__dict__['fill']
    self.assertIsNone(CuteSpace.findImplicit(dispatcher, (QPaint('x'),)))


  def test_a_late_name_with_a_part_or_dots(self) -> None:
    """A late name with a part before a colon is asked of that part
    alone, and a dotted one is read one name after the other."""
    asked = []

    class Space:
      """A namespace of Qt in the made-up part."""
      QInk = 'the ink'

    def bring(name: str) -> object:
      asked.append(name)
      if name == 'Ns':
        return Space
      if name == 'QPen':
        return 'the pen'
      raise AttributeError(name)

    bare = types.ModuleType('cutienator.QtBare')
    fake = types.ModuleType('cutienator.QtFake')
    fake.__getattr__ = bring
    parts = {'cutienator.QtBare': bare, 'cutienator.QtFake': fake}
    with mock.patch.object(Rituals, 'getComponents',
                           return_value=('QtBare', 'QtFake')):
      with mock.patch.dict(sys.modules, parts):
        self.assertIs(CuteSpace._bringLateClass('Ns.QInk'), True)
        self.assertIs(CuteSpace._bringLateClass('Ns.QNone'), False)
        self.assertIs(CuteSpace._bringLateClass('QtFake:QPen'), True)
        self.assertIs(CuteSpace._bringLateClass('QtBare:QPen'), False)
    self.assertEqual(asked, ['Ns', 'Ns', 'QPen'])
