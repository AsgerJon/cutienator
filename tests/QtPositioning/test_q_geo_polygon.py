"""
TestQGeoPolygon asks each function of QGeoPolygon what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtPositioning import QGeoCoordinate, QGeoPolygon

from tests.charon_test import CharonTest


class TestQGeoPolygon(CharonTest):
  """The functions of QGeoPolygon."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoPolygon()
    self.other = QGeoPolygon()

  def test_holes_count(self) -> None:
    """What 'holesCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QGeoPolygon::holesCount() const
    self.assertAnswer(one.holesCount(), 0)
    self.assertAnswer(other.holesCount(), 0)

  def test_translated(self) -> None:
    """What 'translated' answers."""
    one, other = self.one, self.other
    #  QGeoPolygon QGeoPolygon::translated(double degreesLatitude, double
    #      degreesLongitude) const
    given = one.translated(1.5, 0.25)
    self.assertIs(type(given), QGeoPolygon)
    given = other.translated(0.25, 3.0)
    self.assertIs(type(given), QGeoPolygon)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other = self.one, self.other
    #  double QGeoPolygon::length(qsizetype indexFrom, qsizetype indexTo)
    #      const
    self.assertAnswer(one.length(2, 3), 0.0)
    self.assertAnswer(other.length(3, 5), 0.0)
    self.assertAnswer(one.length(), 0.0)
    self.assertAnswer(one.length(2), 0.0)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  qsizetype QGeoPolygon::size() const
    self.assertAnswer(one.size(), 0)
    self.assertAnswer(other.size(), 0)

  def test_coordinate_at(self) -> None:
    """What 'coordinateAt' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoPolygon::coordinateAt(qsizetype index) const
    given = one.coordinateAt(2)
    self.assertIs(type(given), QGeoCoordinate)
    given = other.coordinateAt(3)
    self.assertIs(type(given), QGeoCoordinate)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QGeoPolygon::toString() const
    self.assertAnswer(one.toString(), 'QGeoPolygon([  ])')
    self.assertAnswer(other.toString(), 'QGeoPolygon([  ])')

  def test_made(self) -> None:
    """What a new QGeoPolygon answers."""
    one, other = self.one, self.other
    #  QGeoPolygon::QGeoPolygon()
    made = QGeoPolygon()
    #  QGeoPolygon::QGeoPolygon(const QGeoPolygon &other)
    made = QGeoPolygon(other)
    made = QGeoPolygon(one)

  def test_add_hole(self) -> None:
    """What 'addHole' answers."""
    one, other = self.one, self.other
    #  void QGeoPolygon::addHole(const QVariant &holePath)
    one.addHole(QVariant(5))
    self.assertAnswer(one.holesCount(), 1)
    other.addHole(QVariant('12'))
    self.assertAnswer(other.holesCount(), 1)

  def test_remove_hole(self) -> None:
    """What 'removeHole' answers."""
    one, other = self.one, self.other
    #  void QGeoPolygon::removeHole(qsizetype index)
    one.removeHole(2)
    other.removeHole(3)

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QGeoPolygon::translate(double degreesLatitude, double
    #      degreesLongitude)
    one.translate(1.5, 0.25)
    other.translate(0.25, 3.0)

  def test_remove_coordinate(self) -> None:
    """What 'removeCoordinate' answers."""
    one, other = self.one, self.other
    #  void QGeoPolygon::removeCoordinate(qsizetype index)
    one.removeCoordinate(2)
    other.removeCoordinate(3)
