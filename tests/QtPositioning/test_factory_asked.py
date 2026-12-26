"""
TestFactoryAsked asks a factory of a program for sources of places, as Qt
asks the factory of a plugin: through C++. By hand: Charon has no object of
a class that is all abstract.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QCoreApplication, QMap, QObject, QVariant

from tests.asked_through_qt import AskedThroughQt
from tests.called_by_name import asQts, written
from tests.charon_test import CharonTest

if 'QtPositioning' not in Rituals.getInstalledParts():
  raise SkipTest('QtPositioning is not installed here')

from cutienator.QtPositioning import QGeoAreaMonitorSource
from cutienator.QtPositioning import QGeoPositionInfoSourceFactory
from cutienator.QtPositioning import QNmeaPositionInfoSource
from cutienator.QtPositioning import QNmeaSatelliteInfoSource


def same(one: Any) -> Any:
  """Gives what is compared of a thing: of a map its words, and all else as
  it is."""
  if type(one).__name__.startswith('QMap'):
    return {name: one[name].value() for name in one.keys()}
  return one


class TestFactoryAsked(AskedThroughQt, CharonTest):
  """QGeoPositionInfoSourceFactory."""

  @classmethod
  def setUpClass(cls) -> None:
    """The sources need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_sources(self) -> None:
    """It is handed who is to own the source and what it is to know, and
    gives the very source it made, or none."""
    above = QObject()
    words = QMap[str, QVariant](
        {'port': QVariant('hay'), 'rate': QVariant(5)})
    places = QNmeaPositionInfoSource(
        QNmeaPositionInfoSource.UpdateMode.SimulationMode, above)
    stars = QNmeaSatelliteInfoSource(
        QNmeaSatelliteInfoSource.UpdateMode.SimulationMode, above)
    areas = written(QGeoAreaMonitorSource)(above)
    for name, source in (('positionInfoSource', places),
                         ('satelliteInfoSource', stars),
                         ('areaMonitor', areas)):
      self.assertAsked(
          QGeoPositionInfoSourceFactory, (name, (above, words), source),
          (name, (None, QMap[str, QVariant]()), None), look=same)

  def test_made_for_its_owner(self) -> None:
    """A source it makes as it is asked belongs to whom Qt named."""

    def make(parent: Any, words: Any) -> Any:
      """Makes one."""
      one = QNmeaPositionInfoSource(
          QNmeaPositionInfoSource.UpdateMode.SimulationMode, parent)
      one.setUserEquivalentRangeError(words['error'].toDouble()[0])
      return one

    above = QObject()
    words = QMap[str, QVariant]({'error': QVariant(2.5)})
    kind = written(QGeoPositionInfoSourceFactory, positionInfoSource=make)
    with asQts(kind()) as one:
      found = QGeoPositionInfoSourceFactory.positionInfoSource(
          one, above, words)
    self.assertIsInstance(found, QNmeaPositionInfoSource)
    self.assertIs(found.parent(), above)
    self.assertEqual(found.userEquivalentRangeError(), 2.5)

  def test_abstract(self) -> None:
    """A program makes no factory that makes nothing."""
    with self.assertRaises(Exception) as caught:
      QGeoPositionInfoSourceFactory()
    self.assertEqual(
        type(caught.exception).__name__, 'MissingImplementation')
