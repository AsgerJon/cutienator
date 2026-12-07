"""
TestCuteUnsupportedMeta tests 'UnsupportedMeta', which makes the classes
that stand in a cute class for a class of Qt with no cute class yet.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from unittest import mock

from worktoy.work_test import BaseTest

from cutienator.cute import MetaCute, UnsupportedMeta


class TestCuteUnsupportedMeta(BaseTest):
  """
  Tests 'UnsupportedMeta': a stand-in refuses to be called and refuses
  every attribute it does not have, saying what it stands for, and is no
  cute class, so a 'WAIT' for its class of Qt waits on.

  What to know before adding a test
  ---------------------------------

  - Each test has a fresh record of the waiting fields of 'MetaCute',
    and a metaclass of its own based on it, 'self.Meta', through which
    a late class is waited for: worktoy keeps one late name for one
    class of a metaclass and those based on it, for the whole program.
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

  def test_a_stand_in_cannot_be_called(self) -> None:
    """Calling a stand-in raises, naming it and what it stands for."""

    class QGone(metaclass=UnsupportedMeta):
      """The class 'QGone' of Qt, which has no cute class yet."""

    with self.assertRaises(NotImplementedError) as caught:
      QGone(1, key=2)
    said = str(caught.exception)
    self.assertIn("'%s' cannot be called" % QGone.__qualname__, said)
    self.assertIn("The class 'QGone' of Qt, which has no cute", said)

  def test_a_stand_in_has_no_attributes_of_its_own(self) -> None:
    """An attribute it has not raises, saying what it stands for; a
    dunder it has not is an ordinary 'AttributeError'."""

    class QGone(metaclass=UnsupportedMeta):
      """Stands for QGone."""

    with self.assertRaises(NotImplementedError) as caught:
      QGone.size
    self.assertIn("has no attribute 'size'", str(caught.exception))
    self.assertIn('Stands for QGone.', str(caught.exception))
    with self.assertRaises(AttributeError) as caught:
      QGone.__wrapped__
    self.assertNotIsInstance(caught.exception, NotImplementedError)
    self.assertFalse(hasattr(QGone, '__length_hint__'))

  def test_the_info_of_a_stand_in(self) -> None:
    """Its docstring on one line, or nothing without one."""

    class QGone(metaclass=UnsupportedMeta):
      """
      Stands for
        QGone.
      """

    class QNoDoc(metaclass=UnsupportedMeta):
      pass

    self.assertEqual(QGone.getInfo(), 'Stands for QGone.')
    self.assertEqual(QNoDoc.getInfo(), '')

  def test_a_stand_in_is_no_cute_class(self) -> None:
    """A stand-in naming its class of Qt is no cute class: a 'WAIT' for
    that class waits on, and the name is still waited for."""

    class QWaiter(metaclass=MetaCute):
      Later = self.Meta.WAIT['QStoodIn']

    class QStoodIn(metaclass=UnsupportedMeta):
      __qt_class__ = 'QStoodIn'

    self.assertEqual(MetaCute.findPlaceholderName(QWaiter.Later), 'QStoodIn')
    self.assertIsNot(self.Meta.WAIT['QStoodIn'], QStoodIn)
    self.assertIn('QStoodIn', self.Meta.getWaiting())
