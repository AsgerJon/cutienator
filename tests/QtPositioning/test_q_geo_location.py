"""
TestQGeoLocation asks each function of QGeoLocation what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QVariant
from cutienator.QtPositioning import QGeoAddress, QGeoCoordinate
from cutienator.QtPositioning import QGeoLocation, QGeoShape

from tests.charon_test import CharonTest


class TestQGeoLocation(CharonTest):
  """The functions of QGeoLocation."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoLocation()
    self.other = QGeoLocation()

  def test_address(self) -> None:
    """What 'address' answers."""
    one, other = self.one, self.other
    #  QGeoAddress QGeoLocation::address() const
    given = one.address()
    self.assertIs(type(given), QGeoAddress)
    given = other.address()
    self.assertIs(type(given), QGeoAddress)

  def test_coordinate(self) -> None:
    """What 'coordinate' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoLocation::coordinate() const
    self.assertAnswer(one.coordinate(), QGeoCoordinate())
    self.assertAnswer(other.coordinate(), QGeoCoordinate())

  def test_bounding_shape(self) -> None:
    """What 'boundingShape' answers."""
    one, other = self.one, self.other
    #  QGeoShape QGeoLocation::boundingShape() const
    given = one.boundingShape()
    self.assertIs(type(given), QGeoShape)
    given = other.boundingShape()
    self.assertIs(type(given), QGeoShape)

  def test_extended_attributes(self) -> None:
    """What 'extendedAttributes' answers."""
    one, other = self.one, self.other
    #  QVariantMap QGeoLocation::extendedAttributes() const
    self.assertAnswer(one.extendedAttributes(), QMap[str, QVariant]({}))
    self.assertAnswer(other.extendedAttributes(), QMap[str, QVariant]({}))

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QGeoLocation::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_set_address(self) -> None:
    """What 'setAddress' answers."""
    one, other = self.one, self.other
    #  void QGeoLocation::setAddress(const QGeoAddress &address)
    one.setAddress(QGeoAddress())
    other.setAddress(QGeoAddress())

  def test_set_coordinate(self) -> None:
    """What 'setCoordinate' answers."""
    one, other = self.one, self.other
    #  void QGeoLocation::setCoordinate(const QGeoCoordinate &position)
    one.setCoordinate(QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(one.coordinate(), QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(one.isEmpty(), False)
    other.setCoordinate(QGeoCoordinate())

  def test_set_bounding_shape(self) -> None:
    """What 'setBoundingShape' answers."""
    one, other = self.one, self.other
    #  void QGeoLocation::setBoundingShape(const QGeoShape &shape)
    one.setBoundingShape(QGeoShape())
    other.setBoundingShape(QGeoShape())

  def test_set_extended_attributes(self) -> None:
    """What 'setExtendedAttributes' answers."""
    one, other = self.one, self.other
    #  void QGeoLocation::setExtendedAttributes(const QVariantMap &data)
    one.setExtendedAttributes(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.assertAnswer(
        one.extendedAttributes(),
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.assertAnswer(one.isEmpty(), False)
    other.setExtendedAttributes(
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))
    self.assertAnswer(
        other.extendedAttributes(),
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))
    self.assertAnswer(other.isEmpty(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QGeoLocation &lhs, const QGeoLocation &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QGeoLocation(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QGeoLocation &lhs, const QGeoLocation &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QGeoLocation(), False)

  def test_made(self) -> None:
    """What a new QGeoLocation answers."""
    one, other = self.one, self.other
    #  QGeoLocation::QGeoLocation()
    made = QGeoLocation()
    #  QGeoLocation::QGeoLocation(const QGeoLocation &other)
    made = QGeoLocation(other)
    made = QGeoLocation(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QGeoLocation::swap(QGeoLocation &other)
    one.swap(other)
    other.swap(one)
