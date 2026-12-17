"""
TestLedgerEldritchCustomSeriesData tests QCustomSeriesData of QtGraphs, one
item of a QCustomSeries, and 'QCustomSeries.dataItems', which gives them:
written by hand on 2026-12-16 (the ledger's P95). Qt declares the class in a
private header and hands its objects to a program: an eldritch class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import json
import os
import re
import sys
from typing import TYPE_CHECKING
from unittest import SkipTest

from worktoy.waitaminute.dispatch import DispatchException
from worktoy.work_test import BaseTest

from cutienator.cute import EldritchError
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestLedgerEldritchCustomSeriesData(BaseTest):
  """Tests of one item of a QCustomSeries."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    for partName in ('QtQuick', 'QtGraphs', 'QtQml'):
      if partName not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % partName)
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  @staticmethod
  def _series(*numbers: float) -> Any:
    """Gives a series with one item for each number."""
    from cutienator.QtCore import QVariant
    from cutienator.QtGraphs import QCustomSeries
    out = QCustomSeries()
    for number in numbers:
      out.append({'x': QVariant(number)})
    return out

  @staticmethod
  def _settle() -> None:
    """Has Qt remove what it was asked to."""
    from cutienator.QtCore import QCoreApplication, QEvent
    for _ in range(2):
      gc.collect()
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE FILES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_class_is_eldritch(self) -> None:
    """A program cannot make one by its name."""
    from cutienator import QtGraphs
    from cutienator.QtCore import QObject
    cls = QtGraphs.QCustomSeriesData
    self.assertIn('QCustomSeriesData', dir(QtGraphs))
    self.assertEqual(cls.__bases__[0], QObject)
    for args in ((), (None,)):
      with self.assertRaises(EldritchError):
        cls(*args)

  def test_each_ritual_is_used(self) -> None:
    """The ritual file, its sigil file and the class file name the same
    rituals."""
    import cutienator
    here = os.path.dirname(cutienator.__file__)
    stem = os.path.join(
        here, 'occult', 'rituals', 'QtGraphsRituals', 'q_custom_series_data')
    with open('%s.json' % stem) as file:
      sigils = {*json.load(file)['sigils']}
    with open('%s.cpp' % stem) as file:
      written = {*re.findall(r'\b(ritual_\w+)\(', file.read())}
    with open(os.path.join(
        here, 'QtGraphs', '_q_custom_series_data.py')) as file:
      named = {*re.findall(r"'(ritual_\w+)'", file.read())}
    self.assertEqual(sigils, written)
    #  The two telling what Qt's meta-type system knows of the list are found
    #  by the name of the one making it; see 'CuteContainer.getMetaRitual'.
    sigils = {each for each in sigils if '_list_meta_' not in each}
    self.assertEqual(len(sigils), 7)
    self.assertEqual(sigils, named)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE ITEMS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_items_of_a_series(self) -> None:
    """They come in their order, the same ones each time, and the series is
    their parent."""
    from cutienator.QtCore import QList
    from cutienator.QtGraphs import QCustomSeries, QCustomSeriesData
    self.assertEqual(len(QCustomSeries().dataItems()), 0)
    series = self._series(1.0, 2.0)
    series.insert(1)
    items = series.dataItems()
    self.assertIs(type(items), QList[QCustomSeriesData])
    self.assertEqual([len(one.data()) for one in items], [1, 0, 1])
    self.assertEqual([one.data()['x'].value() for one in items
                      if len(one.data())], [1.0, 2.0])
    for one, again in zip(items, series.dataItems()):
      self.assertIs(type(one), QCustomSeriesData)
      self.assertIs(one, again)
      self.assertIs(one.parent(), series)
    self.assertEqual([*series.children()], [items[0], items[2], items[1]])

  def test_the_data_of_an_item(self) -> None:
    """It is read and set; what was read is a copy."""
    from cutienator.QtCore import QMap, QVariant
    item, = self._series(1.0).dataItems()
    item.setData({'x': QVariant(2.5), 'y': QVariant('a')})
    found = item.data()
    self.assertIs(type(found), type(QMap[str, QVariant]()))
    self.assertEqual(sorted(found), ['x', 'y'])
    self.assertEqual((found['x'].value(), found['y'].value()), (2.5, 'a'))
    found.insert('x', QVariant(9.0))
    self.assertEqual(item.data()['x'].value(), 2.5)
    item.setData(found)
    self.assertEqual(item.data()['x'].value(), 9.0)
    item.setData(QMap[str, QVariant]())
    self.assertEqual(len(item.data()), 0)
    for wrong in (None, 1, {1: QVariant(1)}):
      with self.assertRaises(DispatchException):
        item.setData(wrong)

  def test_an_item_of_qml(self) -> None:
    """What QML calls a CustomSeriesData is one."""
    from cutienator.QtCore import QUrl
    from cutienator.QtQml import QQmlComponent, QQmlEngine
    from cutienator.QtGraphs import QCustomSeriesData
    engine = QQmlEngine()
    component = QQmlComponent(engine)
    component.setData(
        b'import QtGraphs\nCustomSeries {\n'
        b'CustomSeriesData { data: ({"x": 3}) } CustomSeriesData { } }',
        QUrl())
    series = component.create()
    if series is None:
      raise SkipTest('QML of this Qt: %s' % component.errorString())
    first, second = series.dataItems()
    self.assertIs(type(first), QCustomSeriesData)
    self.assertEqual(first.data()['x'].value(), 3)
    self.assertEqual(len(second.data()), 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  ITS END  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_series_removes_them(self) -> None:
    """'remove' one, 'clear' all, and the end of the series the rest; the
    cute object says so then."""
    series = self._series(1.0, 2.0, 3.0)
    first, second, third = series.dataItems()
    series.remove(0)
    with self.assertRaises(RuntimeError):
      first.data()
    self.assertEqual(second.data()['x'].value(), 2.0)
    series.clear()
    for one in (second, third):
      with self.assertRaises(RuntimeError):
        one.data()
    self.assertEqual(len(series.dataItems()), 0)
    series = self._series(1.0)
    item, = series.dataItems()
    del series
    self._settle()
    with self.assertRaises(RuntimeError):
      item.setData({})

  def test_a_program_does_not_remove_one(self) -> None:
    """The series would go on reading it."""
    series = self._series(1.0)
    item, = series.dataItems()
    with self.assertRaises(RuntimeError) as caught:
      item.deleteLater()
    self.assertIn("'remove'", str(caught.exception))
    self._settle()
    self.assertIs(series.dataItems()[0], item)

  def test_a_place_before_the_first(self) -> None:
    """Qt does not look and writes outside of its list: refused. Past the
    last one it does nothing."""
    series = self._series(1.0, 2.0)
    for act in (lambda: series.remove(-1), lambda: series.insert(-1),
                lambda: series.insert(-5, {})):
      with self.assertRaises(IndexError):
        act()
    series.remove(2)
    series.insert(2)
    self.assertEqual(len(series.dataItems()), 2)
