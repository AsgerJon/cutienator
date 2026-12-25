"""
TestQGeoCircle asks each function of QGeoCircle what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtPositioning import QGeoCircle, QGeoCoordinate

from tests.charon_test import CharonTest


class TestQGeoCircle(CharonTest):
  """The functions of QGeoCircle."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoCircle()
    self.other = QGeoCircle()

  def test_center(self) -> None:
    """What 'center' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoCircle::center() const
    given = one.center()
    self.assertIs(type(given), QGeoCoordinate)
    given = other.center()
    self.assertIs(type(given), QGeoCoordinate)

  def test_radius(self) -> None:
    """What 'radius' answers."""
    one, other = self.one, self.other
    #  qreal QGeoCircle::radius() const
    self.assertAnswer(one.radius(), -1.0)
    self.assertAnswer(other.radius(), -1.0)

  def test_translated(self) -> None:
    """What 'translated' answers."""
    one, other = self.one, self.other
    #  QGeoCircle QGeoCircle::translated(double degreesLatitude, double
    #      degreesLongitude) const
    given = one.translated(1.5, 0.25)
    self.assertIs(type(given), QGeoCircle)
    given = other.translated(0.25, 3.0)
    self.assertIs(type(given), QGeoCircle)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QGeoCircle::toString() const
    self.assertAnswer(one.toString(), 'QGeoCircle({nan, nan}, -1)')
    self.assertAnswer(other.toString(), 'QGeoCircle({nan, nan}, -1)')

  def test_set_radius(self) -> None:
    """What 'setRadius' answers."""
    one, other = self.one, self.other
    #  void QGeoCircle::setRadius(qreal radius)
    one.setRadius(1.5)
    self.assertAnswer(one.radius(), 1.5)
    self.assertAnswer(one.toString(), 'QGeoCircle({nan, nan}, 1.5)')
    other.setRadius(0.25)
    self.assertAnswer(other.radius(), 0.25)
    self.assertAnswer(other.toString(), 'QGeoCircle({nan, nan}, 0.25)')

  def test_made(self) -> None:
    """What a new QGeoCircle answers."""
    one, other = self.one, self.other
    #  QGeoCircle::QGeoCircle()
    made = QGeoCircle()
    #  QGeoCircle::QGeoCircle(const QGeoCircle &other)
    made = QGeoCircle(other)
    made = QGeoCircle(one)

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QGeoCircle::translate(double degreesLatitude, double
    #      degreesLongitude)
    one.translate(1.5, 0.25)
    other.translate(0.25, 3.0)
