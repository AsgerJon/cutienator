"""
TestCuteMetaCute tests 'MetaCute', the metaclass of every cute class:
the name each class goes by, and the classes that wait for a class made
later.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import types
from unittest import mock

from worktoy.dispatch import overload
from worktoy.waitaminute import MissingVariable
from worktoy.waitaminute.dispatch import DispatchException
from worktoy.waitaminute.meta import DuplicateLateClass
from worktoy.work_test import BaseTest

from cutienator.cute import CuteSpace, MetaCute, WAIT


class TestCuteMetaCute(BaseTest):
  """
  Tests 'MetaCute': the namespace it gives, the late name of a class
  and the table it is read from, the signatures that wait for a late
  class on a waiting class and the classes built on it, and the
  placeholders of 'WAIT'.

  What to know before adding a test
  ---------------------------------

  - Each test has a fresh record of the waiting fields of 'MetaCute',
    and a metaclass of its own based on it, 'self.Meta'. A late class
    of a test is made by 'self.Meta' and waited for through
    'self.Meta.WAIT', so the late classes of a test may have any name
    no class of Qt has: worktoy keeps one late name for one class of a
    metaclass and those based on it, for the whole program.
  - A made-up part of Qt is a module put in 'sys.modules' as
    'cutienator.QtFakeMeta', and a class statement of it is run by
    'exec' with that package as the module's.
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
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _waiter(self, name: str = 'QWaiter') -> type:
    """A class whose one signature waits for 'QLater'."""
    WAIT = self.Meta.WAIT

    class QWaiter(metaclass=MetaCute):
      @overload(WAIT['QLater'])
      def take(self, later: object) -> str:
        return 'later'

    QWaiter.__name__ = name
    return QWaiter

  def _fakePart(self, table: object) -> str:
    """Puts the made-up part 'QtFakeMeta' in 'sys.modules' for the test,
    with 'table' as its '__late_names__' unless it is None, and gives
    the name of a file of it."""
    part = types.ModuleType('cutienator.QtFakeMeta')
    if table is not None:
      part.__late_names__ = table
    patcher = mock.patch.dict(sys.modules, {'cutienator.QtFakeMeta': part})
    patcher.start()
    self.addCleanup(patcher.stop)
    return 'cutienator.QtFakeMeta._q_fake'

  @staticmethod
  def _runIn(moduleName: str, text: str) -> dict:
    """Runs a class statement as the file 'moduleName' would."""
    space = dict(__name__=moduleName, MetaCute=MetaCute)
    exec(compile(text, moduleName, 'exec'), space)
    return space

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  MAKING A CLASS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_body_runs_in_a_cute_space(self) -> None:
    """'__prepare__' gives a new 'CuteSpace' each time."""
    first = MetaCute.__prepare__('QCutie', ())
    self.assertIsInstance(first, CuteSpace)
    self.assertIsNot(MetaCute.__prepare__('QCutie', ()), first)

  def test_the_wait_of_the_package(self) -> None:
    """'WAIT' of 'cutienator.cute' is worktoy's, read through
    'MetaCute'."""
    self.assertIs(WAIT['QWaitOfThePackage'],
                  MetaCute.WAIT['QWaitOfThePackage'])
    self.assertIn('QWaitOfThePackage', MetaCute.getWaiting())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE LATE NAME  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_class_of_no_part_goes_by_its_name(self) -> None:
    """A class of a module of no part of Qt goes by the name of its
    statement, whatever its body says."""
    for module in ('__main__', 'tests.mine', 'cutienator.cute._x',
                   'cutienator.QtNotBroughtIn._x'):
      with self.subTest(module=module):
        self.assertEqual(MetaCute.getLateName('QEntity', module, 'QEntity'),
                         'QEntity')

  def test_a_class_of_a_part_goes_by_its_table(self) -> None:
    """A class of the package of a part goes by what the table of the
    package says for its file and its qualified name, else by its
    name."""
    module = self._fakePart({
        ('_q_fake', 'QEntity'): 'Ns.QEntity',
        ('_q_fake', 'QOuter.QInner'): 'QOuter.QInner',
    })
    self.assertEqual(MetaCute.getLateName('QEntity', module, 'QEntity'),
                     'Ns.QEntity')
    self.assertEqual(
        MetaCute.getLateName('QInner', module, 'QOuter.QInner'),
        'QOuter.QInner')
    self.assertEqual(MetaCute.getLateName('QPlain', module, 'QPlain'),
                     'QPlain')

  def test_a_part_with_no_table(self) -> None:
    """The package of a part with no table is refused: it was written
    before there were any."""
    module = self._fakePart(None)
    with self.assertRaises(MissingVariable):
      MetaCute.getLateName('QEntity', module, 'QEntity')

  def test_a_class_statement_of_a_part(self) -> None:
    """A class statement of a part whose body says the name its table
    gives is made, and is found by that name; one whose body says
    another is refused, naming both."""
    module = self._fakePart({
        ('_q_fake', 'QFakeEntity'): 'Ns.QFakeEntity',
        ('_q_fake', 'QFakeBar'): 'QtFakeMeta:QFakeBar',
    })
    made = self._runIn(module, '''
class QFakeEntity(metaclass=MetaCute):
  __qt_class__ = 'Ns::QFakeEntity'

class QFakeBar(metaclass=MetaCute):
  __qt_class__ = 'QFakeBar'
  __qt_part__ = 'QtFakeMeta'

class QFakePlain(metaclass=MetaCute):
  __qt_class__ = 'QFakePlain'

class QFakeMine(QFakePlain):
  pass
''')
    self.assertIs(MetaCute.WAIT['Ns.QFakeEntity'], made['QFakeEntity'])
    self.assertIs(MetaCute.WAIT['QtFakeMeta:QFakeBar'], made['QFakeBar'])
    with self.assertRaises(TypeError) as caught:
      self._runIn(module, '''
class QFakeStale(metaclass=MetaCute):
  __qt_class__ = 'Ns::QFakeStale'
''')
    said = str(caught.exception)
    self.assertIn("goes by 'Ns.QFakeStale'", said)
    self.assertIn("gives 'QFakeStale'", said)

  def test_the_classes_made_by_their_late_name(self) -> None:
    """Every cute class made is noted by its late name, without waiting
    for it; a name no class has is none."""
    module = self._fakePart({('_q_fake', 'QFakeNoted'): 'Ns.QFakeNoted'})
    made = self._runIn(module, '''
class QFakeNoted(metaclass=MetaCute):
  __qt_class__ = 'Ns::QFakeNoted'
''')
    noted = MetaCute._getMadeClasses()
    self.assertIs(noted['Ns.QFakeNoted'], made['QFakeNoted'])
    self.assertNotIn('Ns.QFakeNowhere', noted)
    self.assertNotIn('Ns.QFakeNowhere', MetaCute.getWaiting())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTLING   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_late_class_made_later(self) -> None:
    """Until the late class is made it is waited for, and the signature
    takes no call; then it takes the class."""
    QWaiter = self._waiter()
    self.assertIn('QLater', self.Meta.getWaiting())
    with self.assertRaises(DispatchException):
      QWaiter().take(1)

    class QLater(metaclass=self.Meta):
      pass

    self.assertNotIn('QLater', self.Meta.getWaiting())
    self.assertEqual(QWaiter().take(QLater()), 'later')

  def test_a_late_class_made_before(self) -> None:
    """A 'WAIT' for a class made already gives the class."""

    class QLater(metaclass=self.Meta):
      pass

    self.assertIs(self.Meta.WAIT['QLater'], QLater)
    self.assertEqual(self._waiter()().take(QLater()), 'later')

  def test_every_class_waiting_is_settled(self) -> None:
    """Two classes waiting for one late class both take it."""
    first, other = self._waiter('QFirst'), self._waiter('QOther')

    class QLater(metaclass=self.Meta):
      pass

    self.assertEqual(first().take(QLater()), 'later')
    self.assertEqual(other().take(QLater()), 'later')

  def test_the_classes_built_on_a_waiting_class(self) -> None:
    """A class built on the waiting class, before the late class is made
    or after, takes it too; one that defines the name plainly keeps its
    own."""
    QBase = self._waiter('QBase')

    class QBuilt(QBase):
      pass

    class QPlain(QBase):
      def take(self, later: object) -> str:
        return 'plain'

    class QLater(metaclass=self.Meta):
      pass

    class QAfter(QBase):
      pass

    self.assertEqual(QBuilt().take(QLater()), 'later')
    self.assertEqual(QAfter().take(QLater()), 'later')
    self.assertEqual(QPlain().take(QLater()), 'plain')

  def test_a_metaclass_based_on_it(self) -> None:
    """A class of a metaclass based on the one a 'WAIT' was read through
    is the late class of its name too."""

    class BasedMeta(self.Meta):
      """A metaclass based on that of the test."""

    QWaiter = self._waiter()

    class QLater(metaclass=BasedMeta):
      pass

    self.assertEqual(QWaiter().take(QLater()), 'later')

  def test_a_second_class_of_a_waited_name(self) -> None:
    """A second class of a late name a 'WAIT' names is refused."""
    self._waiter()

    class QLater(metaclass=self.Meta):
      pass

    with self.assertRaises(DuplicateLateClass):

      class QLater(metaclass=self.Meta):
        pass

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PLACEHOLDERS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_telling_a_placeholder(self) -> None:
    """A placeholder gives the name its 'WAIT' wrote, and its class once
    made; anything else gives no name and is itself."""
    placeholder = self.Meta.WAIT['Ns.QLater']
    self.assertEqual(MetaCute.findPlaceholderName(placeholder), 'Ns.QLater')
    self.assertIs(MetaCute.findLateClass(placeholder), placeholder)
    for other in (None, 7, 'QLater', int, MetaCute, CuteSpace):
      with self.subTest(other=other):
        self.assertIsNone(MetaCute.findPlaceholderName(other))
        self.assertIs(MetaCute.findLateClass(other), other)

    class QLater(metaclass=self.Meta):
      pass

    self.assertIsNone(MetaCute.findPlaceholderName(QLater))
    late = self.Meta.WAIT['QLaterToo']

    class QLaterToo(metaclass=self.Meta):
      pass

    self.assertIs(MetaCute.findLateClass(late), QLaterToo)
