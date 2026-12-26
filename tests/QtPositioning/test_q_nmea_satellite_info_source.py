"""
TestQNmeaSatelliteInfoSource asks each function of QNmeaSatelliteInfoSource
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QObject
from cutienator.QtPositioning import QGeoSatelliteInfoSource
from cutienator.QtPositioning import QNmeaSatelliteInfoSource

from tests.charon_test import CharonTest


class TestQNmeaSatelliteInfoSource(CharonTest):
  """The functions of QNmeaSatelliteInfoSource."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNmeaSatelliteInfoSource(
        QNmeaSatelliteInfoSource.UpdateMode.RealTimeMode)
    self.other = QNmeaSatelliteInfoSource(
        QNmeaSatelliteInfoSource.UpdateMode.SimulationMode)

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  QIODevice *QNmeaSatelliteInfoSource::device() const
    self.assertIsNone(one.device())
    self.assertIsNone(other.device())

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  Error QNmeaSatelliteInfoSource::error() const
    self.assertAnswer(one.error(), QGeoSatelliteInfoSource.Error.NoError)
    self.assertAnswer(other.error(), QGeoSatelliteInfoSource.Error.NoError)

  def test_set_device(self) -> None:
    """What 'setDevice' answers."""
    one, other = self.one, self.other
    #  void QNmeaSatelliteInfoSource::setDevice(QIODevice *source)
    source = QBuffer()
    one.setDevice(source)
    source2 = QBuffer()
    other.setDevice(source2)

  def test_set_error(self) -> None:
    """What 'setError' answers."""
    one, other = self.one, self.other
    #  void QNmeaSatelliteInfoSource::setError(QGeoSatelliteInfoSource::Error
    #      satelliteError)
    one.setError(QGeoSatelliteInfoSource.Error.ClosedError)
    self.assertAnswer(one.error(), QGeoSatelliteInfoSource.Error.ClosedError)
    other.setError(QGeoSatelliteInfoSource.Error.UpdateTimeoutError)
    self.assertAnswer(
        other.error(), QGeoSatelliteInfoSource.Error.UpdateTimeoutError)

  def test_made(self) -> None:
    """What a new QNmeaSatelliteInfoSource answers."""
    #  QNmeaSatelliteInfoSource::QNmeaSatelliteInfoSource(UpdateMode mode,
    #      QObject *parent)
    parent = QObject()
    made = QNmeaSatelliteInfoSource(
        QNmeaSatelliteInfoSource.UpdateMode.RealTimeMode, parent)
    parent2 = QObject()
    made = QNmeaSatelliteInfoSource(
        QNmeaSatelliteInfoSource.UpdateMode.SimulationMode, parent2)
    made = QNmeaSatelliteInfoSource(
        QNmeaSatelliteInfoSource.UpdateMode.RealTimeMode)

class TestQNmeaSatelliteInfoSourceOfQt(TestQNmeaSatelliteInfoSource):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
