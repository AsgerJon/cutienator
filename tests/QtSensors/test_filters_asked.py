"""
TestFiltersAsked asks each filter of a sensor, and whoever makes one or
tells of it, what Qt asks: through C++, which calls what a program wrote. By
hand: Charon has no object of a class that is all abstract, and no sensor.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QCoreApplication, QObject

from tests.QtSensors.test_own_sensor import TOLD, give, take, wanted
from tests.asked_through_qt import AskedThroughQt
from tests.called_by_name import asQts, written
from tests.charon_test import CharonTest

if 'QtSensors' not in Rituals.getInstalledParts():
  raise SkipTest('QtSensors is not installed here')

from cutienator import QtSensors
from cutienator.QtSensors import QSensor, QSensorBackend
from cutienator.QtSensors import QSensorBackendFactory
from cutienator.QtSensors import QSensorChangesInterface, QSensorFilter
from cutienator.QtSensors import QSensorPluginInterface


def same(one: Any) -> Any:
  """Gives a thing as it is: it has to be the very one."""
  return one


class TestFiltersAsked(AskedThroughQt, CharonTest):
  """The sixteen filters, QSensorFilter and what a plugin writes."""

  @classmethod
  def setUpClass(cls) -> None:
    """Signals need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def test_filters(self) -> None:
    """A reading comes to the filter of its kind as the very one it is, and
    the answer goes back. What the filter writes stands in it."""
    for name in TOLD:
      base = getattr(QtSensors, 'Q%sFilter' % name)
      kind = getattr(QtSensors, 'Q%sReading' % name)
      reading = kind()
      self.assertAsked(
          base, ('filter', (reading,), True), ('filter', (reading,), False),
          ('filter', (None,), True), look=same)
      #  The same as Qt's own sensors ask it: as a filter of any reading.
      self.assertAsked(
          QSensorFilter, ('filter', (reading,), True),
          ('filter', (reading,), False), look=same)
      change = written(
          base, filter=lambda given, name=name: give(given, name, 1) is None)
      give(reading, name, 0)
      with self.subTest(name=name), asQts(change()) as one:
        self.assertEqual(take(reading, name), wanted(name, 0))
        self.assertIs(base.filter(one, reading), True)
        self.assertEqual(take(reading, name), wanted(name, 1))

  def test_reading_of_another_kind(self) -> None:
    """Each filter has a second door for a reading that says no more than
    that it is one, and Qt does not look whether it is of the kind. The
    program is handed it as what it is."""
    #  Until 2026-12-26 it was handed one of its own kind, which read memory
    #  behind the end of that reading (the ledger's P388).
    names = [*TOLD]
    for name, other in zip(names, names[1:] + names[:1]):
      reading = getattr(QtSensors, 'Q%sReading' % other)()
      self.assertAsked(
          getattr(QtSensors, 'Q%sFilter' % name),
          ('filter', (reading,), True), ('filter', (reading,), False),
          look=same)

  def test_reading_nobody_holds(self) -> None:
    """One that C++ alone knows of is found as what it is, whatever kind it
    is said to be (P388)."""
    parent = QObject()
    address = QtSensors.QLightReading(parent).uglySide.getAddress()
    found = QtSensors.QMagnetometerReading._findRealClass(address)
    self.assertIs(found, QtSensors.QLightReading)
    self.assertIs(
        QtSensors.QLightReading._findRealClass(address), found)

  def test_sensor_of_a_filter(self) -> None:
    """A filter knows the sensor it was told of, until it is told of
    none."""
    sensor = QSensor(QByteArray(b'hay.asked'))
    one = written(QSensorFilter, filter=True)()
    with asQts(one):
      self.assertIsNone(one.m_sensor)
      QSensorFilter.setSensor(one, sensor)
      self.assertIs(one.m_sensor, sensor)
      QSensorFilter.setSensor(one, None)
      self.assertIsNone(one.m_sensor)
    self.assertEqual([*sensor.filters()], [])

  def test_written_by_a_plugin(self) -> None:
    """What a plugin gives Qt is asked with the sensor it is for, and makes
    the backend of the program."""
    sensor = QSensor(QByteArray(b'hay.asked'))
    backend = written(QSensorBackend)(sensor)
    self.assertIs(backend.sensor(), sensor)
    self.assertAsked(
        QSensorBackendFactory, ('createBackend', (sensor,), backend),
        ('createBackend', (sensor,), None), ('createBackend', (None,), None),
        look=same)
    self.assertAsked(QSensorChangesInterface, ('sensorsChanged', (), None))
    self.assertAsked(QSensorPluginInterface, ('registerSensors', (), None))
