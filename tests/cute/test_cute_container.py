"""
TestCuteContainer tests what lists, sets and maps of Qt have in common where
the everyday tests do not go: what is put in that is none, objects Qt gave
and has removed, and what a container is made of.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import sys
from typing import TYPE_CHECKING
from unittest import SkipTest
from unittest.mock import patch

from worktoy.work_test import BaseTest

from cutienator.QtCore import QHash, QList, QMap, QObject, QPoint
from cutienator.QtCore import QVariant
from cutienator.cute import CuteContainer
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestCuteContainer(BaseTest):
  """Tests of 'CuteContainer'."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests, with widgets where there are any."""
    from cutienator.QtCore import QCoreApplication
    kind = QCoreApplication
    if 'QtWidgets' in Rituals.getInstalledParts():
      from cutienator.QtWidgets import QApplication as kind
    cls.app = QCoreApplication.instance() or kind(sys.argv[:1])
    if not isinstance(cls.app, kind):
      raise SkipTest('another test made another application')

  def test_what_is_no_container(self) -> None:
    """The class of a specialization that holds nothing says so."""
    self.assertIn('make', QList[QPoint]._getRituals())

    class Nothing(QList[QPoint]):
      """A class with no rituals of its own."""

      @classmethod
      def _getMadeSpecialization(cls) -> type:
        """Itself."""
        return cls

    with self.assertRaises(TypeError) as caught:
      Nothing._getRituals()
    self.assertIn('Nothing', str(caught.exception))

  def test_copied(self) -> None:
    """'copy.deepcopy' copies the values, as C++ copies a list."""
    points = QList[QPoint]([QPoint(1, 2), QPoint(3, 4)])
    for made in (copy.copy(points), copy.deepcopy(points)):
      self.assertEqual([*made], [QPoint(1, 2), QPoint(3, 4)])
      made.append(QPoint(5, 6))
      self.assertEqual((len(made), len(points)), (3, 2))

  def test_members_in_memory(self) -> None:
    """A list of members is gone through by the size of a member."""
    if 'Qt3DRender' not in Rituals.getInstalledParts():
      raise SkipTest('Qt3DRender is not installed here')
    from cutienator.Qt3DRender import QSortPolicy
    kind = QSortPolicy.SortType
    sorts = QList[kind]([kind.Material, kind.Texture])
    sorts.insert(1, kind.Uniform)
    self.assertEqual([*sorts], [kind.Material, kind.Uniform, kind.Texture])

  def test_what_no_variant_holds(self) -> None:
    """A map of QVariant refuses a value Qt has no QVariant of, or none that
    is large enough, and stays as it was."""
    held = QMap[str, QVariant]({'a': 1})
    for wrong in (object(), 2 ** 70, [object()]):
      with self.subTest(wrong=wrong):
        with self.assertRaises((TypeError, OverflowError)):
          held.insert('b', wrong)
    self.assertEqual([*held.keys()], ['a'])

  def test_what_a_list_is_made_of(self) -> None:
    """Of anything Python goes through; what it raises on the way is raised
    as it is, and what is none is refused in words."""

    class Broken:
      """Goes nowhere."""

      def __iter__(self) -> Any:
        """Raises."""
        raise TypeError('broken on the way')

    self.assertEqual([*QList[int](range(3))], [0, 1, 2])
    with self.assertRaises(TypeError) as caught:
      QList[int](Broken())
    self.assertEqual(str(caught.exception), 'broken on the way')
    with self.assertRaises(TypeError) as caught:
      QList[int](5)
    self.assertIn("was handed 'int'", str(caught.exception))

  def test_nothing_among_the_objects(self) -> None:
    """A list of objects made longer holds None where C++ holds no address,
    takes none itself, and lets go of what is taken out."""
    one = QObject()
    held = QList[QObject]([one, one])
    with self.assertRaises(TypeError):
      held.append(None)
    held.resize(3)
    self.assertEqual([*held], [one, one, None])
    self.assertEqual(held.removeAll(one), 2)
    self.assertEqual([*held], [None])

  def test_object_qt_removes(self) -> None:
    """The bar sets 'barsetsRemoved' tells of are those of the program,
    though Qt is removing them right then."""
    if 'QtCharts' not in Rituals.getInstalledParts():
      raise SkipTest('QtCharts is not installed here')
    from cutienator.QtCharts import QBarSeries, QBarSet
    series, heard = QBarSeries(), []
    series.append(QBarSet('one'))
    series.append(QBarSet('two'))
    series.barsetsRemoved.connect(lambda sets: heard.append(len(sets)))
    series.clear()
    self.assertEqual(heard, [2])
    self.assertEqual(series.count(), 0)

  def test_object_twice_in_a_map(self) -> None:
    """A map Qt gives that has one object at two keys holds it once, and
    gives the same object at both."""
    one = QObject()
    held = QHash[str, QObject]({'a': one, 'b': one})
    given = QVariant(held).value(QHash[str, QObject])
    self.assertIsNot(given, held)
    self.assertEqual(sorted(given.keys()), ['a', 'b'])
    self.assertIs(given['a'], one)
    self.assertIs(given['b'], one)

  def test_object_of_two_halves(self) -> None:
    """An object that is a QObject and an item stands in a list of either
    as itself."""
    if 'QtWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtWidgets is not installed here')
    from cutienator.QtWidgets import QGraphicsItem
    from cutienator.QtWidgets import QGraphicsRectItem

    class Both(QObject, QGraphicsRectItem):
      """An object with two halves."""

    both = Both()
    for wanted in (QObject, QGraphicsItem):
      with self.subTest(wanted=wanted.__name__):
        held = QList[wanted]([both])
        self.assertIs(held[0], both)
        self.assertIn(both, held)
        self.assertEqual(held.indexOf(both), 0)

  def test_object_being_removed(self) -> None:
    """What a container gives for an object Qt is removing right then is the
    cute object of the program, or where there is none one that stands for
    nothing."""
    from cutienator.QtCore import QCoreApplication, QEvent
    one, heard = QObject(), []
    where = one._addressAs('QObject')
    one.destroyed.connect(lambda *_: heard.append(
        CuteContainer._standingAt(QObject, where)))
    one.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    self.assertEqual(heard, [one])

  def test_loan_that_cannot_be_copied(self) -> None:
    """Where a part of Qt that copies a map is not there, one Qt lent for a
    call says so after it, and is not read."""
    one = QObject()
    held = QHash[str, QObject]({'a': one})
    self.assertEqual(len(held), 1)
    with patch.object(
        type(held), '_copyToKeep', side_effect=NotImplementedError):
      held._standAlone('mimeData')
    with self.assertRaises(RuntimeError) as caught:
      len(held)
    self.assertIn("'mimeData'", str(caught.exception))

  def test_objects_taken_out_unread(self) -> None:
    """Objects Qt made and the program never read are taken out of a list as
    any other."""
    if 'QtWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtWidgets is not installed here')
    from cutienator.QtWidgets import QSpinBox
    spin = QSpinBox()
    held = QList[QObject](spin.children())
    count = len(held)
    self.assertGreater(count, 0)
    given = QVariant(held).value(QList[QObject])
    given.removeAt(0)
    self.assertEqual(len(given), count - 1)
    self.assertEqual(len(spin.children()), count)
    #  Beside one of the program, which the list holds.
    other = QSpinBox()
    own = QObject(other)
    given = other.children()
    given.removeAt(0)
    self.assertEqual(len(given), count)
    self.assertIs(given[count - 1], own)

  def test_roots(self) -> None:
    """The class the containers have in common makes none."""
    with self.assertRaises((TypeError, AttributeError)):
      CuteContainer._getMadeSpecialization()
