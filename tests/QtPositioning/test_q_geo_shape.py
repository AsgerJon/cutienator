"""
TestQGeoShape asks each function of QGeoShape what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtPositioning import QGeoCoordinate, QGeoRectangle, QGeoShape

from tests.charon_test import CharonTest


class TestQGeoShape(CharonTest):
  """The functions of QGeoShape."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoShape()
    self.other = QGeoShape()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  ShapeType QGeoShape::type() const
    self.assertAnswer(one.type(), QGeoShape.ShapeType.UnknownType)
    self.assertAnswer(other.type(), QGeoShape.ShapeType.UnknownType)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QGeoShape::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QGeoShape::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QGeoShape::contains(const QGeoCoordinate &coordinate) const
    self.assertAnswer(one.contains(QGeoCoordinate(1.5, 0.25, 3.0)), False)
    self.assertAnswer(other.contains(QGeoCoordinate()), False)
    self.assertAnswer(one.contains(QGeoCoordinate(1.5, 0.25, 3.0)), False)
    self.assertAnswer(other.contains(QGeoCoordinate()), False)

  def test_bounding_geo_rectangle(self) -> None:
    """What 'boundingGeoRectangle' answers."""
    one, other = self.one, self.other
    #  QGeoRectangle QGeoShape::boundingGeoRectangle() const
    given = one.boundingGeoRectangle()
    self.assertIs(type(given), QGeoRectangle)
    given = other.boundingGeoRectangle()
    self.assertIs(type(given), QGeoRectangle)

  def test_center(self) -> None:
    """What 'center' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoShape::center() const
    self.assertAnswer(one.center(), QGeoCoordinate())
    self.assertAnswer(other.center(), QGeoCoordinate())

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QGeoShape::toString() const
    self.assertAnswer(one.toString(), 'QGeoShape(0)')
    self.assertAnswer(other.toString(), 'QGeoShape(0)')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QGeoShape &lhs, const QGeoShape &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QGeoShape(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QGeoShape &lhs, const QGeoShape &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QGeoShape(), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug dbg, const QGeoShape &shape)
    self.assertAnswer(self.debugged(one), 'QGeoShape(Unknown) ')
    self.assertAnswer(self.debugged(other), 'QGeoShape(Unknown) ')
    #  QDataStream &operator<<(QDataStream &stream, const QGeoShape &shape)
    self.assertAnswer(self.written(one), QByteArray(b'\x00\x00\x00\x00'))
    self.assertAnswer(self.written(other), QByteArray(b'\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QGeoShape answers."""
    one, other = self.one, self.other
    #  QGeoShape::QGeoShape()
    made = QGeoShape()
    #  QGeoShape::QGeoShape(const QGeoShape &other)
    made = QGeoShape(other)
    made = QGeoShape(one)
