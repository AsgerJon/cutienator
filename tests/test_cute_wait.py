"""
TestCuteWait tests 'WAIT' of 'cutienator.cute', worktoy's 'WAIT' read
through 'MetaCute', and the waiting fields 'MetaCute' settles: the names
bound to a placeholder at the top of the file of a cute class and in the
body of one.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import types
from unittest import mock

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

from cutienator.cute import MetaCute, WAIT


class TestCuteWait(BaseTest):
  """
  Tests 'WAIT' and the waiting fields: a placeholder bound at the top
  of a file or in a class body gives way to the late class once it is
  made, so what reads the name later reads the class.

  What to know before adding a test
  ---------------------------------

  - Each test has a fresh record of the waiting fields of 'MetaCute',
    and a metaclass of its own based on it, 'self.Meta', through which
    its late classes are made and waited for, as in 'TestCuteMetaCute'.
  - A file of a cute class is a module put in 'sys.modules' for the
    test, whose text is run in it, as Python runs a file.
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

  def _runFile(self, text: str, **names: object) -> types.ModuleType:
    """Runs the text of a file of cute classes as the module
    'tests_late_file', with 'WAIT' of the test, its metaclass,
    'MetaCute', and the names given bound."""
    module = types.ModuleType('tests_late_file')
    module.WAIT, module.Meta = self.Meta.WAIT, self.Meta
    module.MetaCute = MetaCute
    module.__dict__.update(names)
    patcher = mock.patch.dict(sys.modules, {'tests_late_file': module})
    patcher.start()
    self.addCleanup(patcher.stop)
    exec(compile(text, 'tests_late_file', 'exec'), module.__dict__)
    return module

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WAIT   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_brackets_give_a_placeholder(self) -> None:
    """'WAIT[...]' gives the placeholder of the name, the same each time,
    until the class is made, and the class from then on."""
    placeholder = self.Meta.WAIT['QLater']
    self.assertIs(self.Meta.WAIT['QLater'], placeholder)
    self.assertEqual(MetaCute.findPlaceholderName(placeholder), 'QLater')

    class QLater(metaclass=self.Meta):
      pass

    self.assertIs(self.Meta.WAIT['QLater'], QLater)

  def test_brackets_take_a_dotted_name_and_a_part(self) -> None:
    """A class of a namespace is waited for by its dotted name, and one
    two parts have by its part as well."""
    for right in ('Ns.QLater', 'QtCharts:QLater', 'QtCharts:Ns.QLater'):
      with self.subTest(right=right):
        waited = self.Meta.WAIT[right]
        self.assertEqual(MetaCute.findPlaceholderName(waited), right)

  def test_brackets_refuse_what_is_no_text(self) -> None:
    """Anything but text between the brackets is refused."""
    for wrong in (7, None, MetaCute, ('QLater',)):
      with self.subTest(wrong=repr(wrong)):
        with self.assertRaises(TypeException):
          _ = WAIT[wrong]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WAITING FIELDS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_field_at_the_top_of_a_file(self) -> None:
    """A name at the top of the file of a cute class bound to a
    placeholder is the late class once it is made, for a function of
    the file that reads it."""
    module = self._runFile('''
QLater = WAIT['QLater']

class QWaiter(metaclass=MetaCute):
  def isLater(self, value) -> bool:
    return isinstance(value, QLater)
''')
    placeholder = module.QLater
    self.assertEqual(MetaCute.findPlaceholderName(placeholder), 'QLater')
    self.assertIs(module.QWaiter().isLater(object()), False)

    class QLater(metaclass=self.Meta):
      pass

    self.assertIs(module.QLater, QLater)
    self.assertIs(module.QWaiter().isLater(QLater()), True)

  def test_a_field_in_a_class_body(self) -> None:
    """A name of a class body bound to a placeholder is the late class
    once it is made, read through the class or an object of it."""
    module = self._runFile('''
class QWaiter(metaclass=MetaCute):
  class QInner(metaclass=MetaCute):
    QLater = WAIT['QLater']
''')
    QInner = module.QWaiter.QInner
    self.assertIsNotNone(MetaCute.findPlaceholderName(QInner.QLater))

    class QLater(metaclass=self.Meta):
      pass

    self.assertIs(QInner.QLater, QLater)
    self.assertIs(QInner().QLater, QLater)

  def test_a_field_whose_class_came_before_its_class(self) -> None:
    """A placeholder bound before its late class was made, in a file
    whose cute class is made after, is replaced as that class is made,
    at every name it is bound to."""
    made = []

    def makeLate() -> None:
      class QLater(metaclass=self.Meta):
        pass

      made.append(QLater)

    module = self._runFile('''
QLater = WAIT['QLater']
placeholder = QLater
makeLate()

class QWaiter(metaclass=MetaCute):
  pass
''', makeLate=makeLate)
    self.assertIs(module.QLater, made[0])
    self.assertIs(module.placeholder, made[0])

  def test_a_field_bound_to_something_else_since(self) -> None:
    """A name bound to something else after the placeholder is left as
    it is."""
    module = self._runFile('''
QLater = WAIT['QLater']

class QWaiter(metaclass=MetaCute):
  pass
''')
    module.QLater = 'mine'

    class QLater(metaclass=self.Meta):
      pass

    self.assertEqual(module.QLater, 'mine')

  def test_a_placeholder_kept_elsewhere(self) -> None:
    """A placeholder kept where no cute class is made stays the
    placeholder, and 'findLateClass' gives its class."""
    kept = [self.Meta.WAIT['QLater']]

    class QLater(metaclass=self.Meta):
      pass

    self.assertIsNot(kept[0], QLater)
    self.assertIs(MetaCute.findLateClass(kept[0]), QLater)
