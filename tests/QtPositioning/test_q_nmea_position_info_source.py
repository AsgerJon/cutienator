"""
TestQNmeaPositionInfoSource asks each function of QNmeaPositionInfoSource
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QObject
from cutienator.QtPositioning import QGeoPositionInfoSource
from cutienator.QtPositioning import QNmeaPositionInfoSource

from tests.charon_test import CharonTest


class TestQNmeaPositionInfoSource(CharonTest):
  """The functions of QNmeaPositionInfoSource."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNmeaPositionInfoSource(
        QNmeaPositionInfoSource.UpdateMode.RealTimeMode)
    self.other = QNmeaPositionInfoSource(
        QNmeaPositionInfoSource.UpdateMode.SimulationMode)

  def test_user_equivalent_range_error(self) -> None:
    """What 'userEquivalentRangeError' answers."""
    one, other = self.one, self.other
    #  double QNmeaPositionInfoSource::userEquivalentRangeError() const
    self.assertAnswer(one.userEquivalentRangeError(), float('nan'))
    self.assertAnswer(other.userEquivalentRangeError(), float('nan'))

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  QIODevice *QNmeaPositionInfoSource::device() const
    self.assertIsNone(one.device())
    self.assertIsNone(other.device())

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  Error QNmeaPositionInfoSource::error() const
    self.assertAnswer(
        one.error(), QGeoPositionInfoSource.Error.UnknownSourceError)
    self.assertAnswer(
        other.error(), QGeoPositionInfoSource.Error.UnknownSourceError)

  def test_set_user_equivalent_range_error(self) -> None:
    """What 'setUserEquivalentRangeError' answers."""
    one, other = self.one, self.other
    #  void QNmeaPositionInfoSource::setUserEquivalentRangeError(double uere)
    one.setUserEquivalentRangeError(1.5)
    self.assertAnswer(one.userEquivalentRangeError(), 1.5)
    other.setUserEquivalentRangeError(0.25)
    self.assertAnswer(other.userEquivalentRangeError(), 0.25)

  def test_set_device(self) -> None:
    """What 'setDevice' answers."""
    one, other = self.one, self.other
    #  void QNmeaPositionInfoSource::setDevice(QIODevice *source)
    source = QBuffer()
    one.setDevice(source)
    source2 = QBuffer()
    other.setDevice(source2)

  def test_set_error(self) -> None:
    """What 'setError' answers."""
    one, other = self.one, self.other
    #  void QNmeaPositionInfoSource::setError(QGeoPositionInfoSource::Error
    #      positionError)
    one.setError(QGeoPositionInfoSource.Error.ClosedError)
    self.assertAnswer(one.error(), QGeoPositionInfoSource.Error.ClosedError)
    other.setError(QGeoPositionInfoSource.Error.UpdateTimeoutError)
    self.assertAnswer(
        other.error(), QGeoPositionInfoSource.Error.UpdateTimeoutError)

  def test_made(self) -> None:
    """What a new QNmeaPositionInfoSource answers."""
    #  QNmeaPositionInfoSource::QNmeaPositionInfoSource(UpdateMode
    #      updateMode, QObject *parent)
    parent = QObject()
    made = QNmeaPositionInfoSource(
        QNmeaPositionInfoSource.UpdateMode.RealTimeMode, parent)
    parent2 = QObject()
    made = QNmeaPositionInfoSource(
        QNmeaPositionInfoSource.UpdateMode.SimulationMode, parent2)
    made = QNmeaPositionInfoSource(
        QNmeaPositionInfoSource.UpdateMode.RealTimeMode)

class TestQNmeaPositionInfoSourceOfQt(TestQNmeaPositionInfoSource):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
