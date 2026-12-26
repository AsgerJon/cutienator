"""
TestQGeoCircle asks each function of QGeoCircle what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtPositioning import QGeoCircle, QGeoCoordinate, QGeoShape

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
    self.assertAnswer(one.center(), QGeoCoordinate())
    self.assertAnswer(other.center(), QGeoCoordinate())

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

  def test_set_center(self) -> None:
    """What 'setCenter' answers."""
    one, other = self.one, self.other
    #  void QGeoCircle::setCenter(const QGeoCoordinate &center)
    one.setCenter(QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(one.center(), QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(one.toString(), 'QGeoCircle({1.5, 0.25}, -1)')
    other.setCenter(QGeoCoordinate())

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

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &stream, const QGeoCircle &circle)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'\x00\x00\x00\x02\x7f\xf8\x00\x00\x00\x00\x00\x00\x7f\xf8\x00'
            b'\x00\x00\x00\x00\x00\x7f\xf8\x00\x00\x00\x00\x00\x00\xbf\xf0'
            b'\x00\x00\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00\x00\x00\x02\x7f\xf8\x00\x00\x00\x00\x00\x00\x7f\xf8\x00'
            b'\x00\x00\x00\x00\x00\x7f\xf8\x00\x00\x00\x00\x00\x00\xbf\xf0'
            b'\x00\x00\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QGeoCircle answers."""
    one, other = self.one, self.other
    #  QGeoCircle::QGeoCircle()
    made = QGeoCircle()
    #  QGeoCircle::QGeoCircle(const QGeoCoordinate &center, qreal radius)
    made = QGeoCircle(QGeoCoordinate(1.5, 0.25, 3.0), 1.5)
    self.assertAnswer(made.center(), QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(made.radius(), 1.5)
    self.assertAnswer(made.toString(), 'QGeoCircle({1.5, 0.25}, 1.5)')
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.isEmpty(), False)
    made = QGeoCircle(QGeoCoordinate(), 0.25)
    self.assertAnswer(made.radius(), 0.25)
    self.assertAnswer(made.toString(), 'QGeoCircle({nan, nan}, 0.25)')
    made = QGeoCircle(QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(made.center(), QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(made.toString(), 'QGeoCircle({1.5, 0.25}, -1)')
    #  QGeoCircle::QGeoCircle(const QGeoCircle &other)
    made = QGeoCircle(other)
    made = QGeoCircle(one)
    #  QGeoCircle::QGeoCircle(const QGeoShape &other)
    made = QGeoCircle(QGeoShape())
    made = QGeoCircle(QGeoShape())

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QGeoCircle::translate(double degreesLatitude, double
    #      degreesLongitude)
    one.translate(1.5, 0.25)
    other.translate(0.25, 3.0)

  def test_extend_circle(self) -> None:
    """What 'extendCircle' answers."""
    one, other = self.one, self.other
    #  void QGeoCircle::extendCircle(const QGeoCoordinate &coordinate)
    one.extendCircle(QGeoCoordinate(1.5, 0.25, 3.0))
    other.extendCircle(QGeoCoordinate())
