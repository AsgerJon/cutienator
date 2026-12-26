"""
TestQGeoRectangle asks each function of QGeoRectangle what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QList
from cutienator.QtPositioning import QGeoCoordinate, QGeoRectangle, QGeoShape

from tests.charon_test import CharonTest


class TestQGeoRectangle(CharonTest):
  """The functions of QGeoRectangle."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoRectangle()
    self.other = QGeoRectangle()

  def test_top_left(self) -> None:
    """What 'topLeft' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoRectangle::topLeft() const
    self.assertAnswer(one.topLeft(), QGeoCoordinate())
    self.assertAnswer(other.topLeft(), QGeoCoordinate())

  def test_top_right(self) -> None:
    """What 'topRight' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoRectangle::topRight() const
    self.assertAnswer(one.topRight(), QGeoCoordinate())
    self.assertAnswer(other.topRight(), QGeoCoordinate())

  def test_bottom_left(self) -> None:
    """What 'bottomLeft' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoRectangle::bottomLeft() const
    self.assertAnswer(one.bottomLeft(), QGeoCoordinate())
    self.assertAnswer(other.bottomLeft(), QGeoCoordinate())

  def test_bottom_right(self) -> None:
    """What 'bottomRight' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoRectangle::bottomRight() const
    self.assertAnswer(one.bottomRight(), QGeoCoordinate())
    self.assertAnswer(other.bottomRight(), QGeoCoordinate())

  def test_center(self) -> None:
    """What 'center' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoRectangle::center() const
    self.assertAnswer(one.center(), QGeoCoordinate())
    self.assertAnswer(other.center(), QGeoCoordinate())

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  double QGeoRectangle::width() const
    self.assertAnswer(one.width(), float('nan'))
    self.assertAnswer(other.width(), float('nan'))

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  double QGeoRectangle::height() const
    self.assertAnswer(one.height(), float('nan'))
    self.assertAnswer(other.height(), float('nan'))

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QGeoRectangle::contains(const QGeoRectangle &rectangle) const
    self.assertAnswer(one.contains(other), False)
    self.assertAnswer(other.contains(one), False)
    self.assertAnswer(one.contains(one), False)
    self.assertAnswer(other.contains(QGeoRectangle()), False)

  def test_intersects(self) -> None:
    """What 'intersects' answers."""
    one, other = self.one, self.other
    #  bool QGeoRectangle::intersects(const QGeoRectangle &rectangle) const
    self.assertAnswer(one.intersects(other), True)
    self.assertAnswer(other.intersects(one), True)
    self.assertAnswer(one.intersects(one), True)
    self.assertAnswer(other.intersects(QGeoRectangle()), True)

  def test_translated(self) -> None:
    """What 'translated' answers."""
    one, other = self.one, self.other
    #  QGeoRectangle QGeoRectangle::translated(double degreesLatitude, double
    #      degreesLongitude) const
    given = one.translated(1.5, 0.25)
    self.assertIs(type(given), QGeoRectangle)
    given = other.translated(0.25, 3.0)
    self.assertIs(type(given), QGeoRectangle)

  def test_united(self) -> None:
    """What 'united' answers."""
    one, other = self.one, self.other
    #  QGeoRectangle QGeoRectangle::united(const QGeoRectangle &rectangle)
    #      const
    given = one.united(other)
    self.assertIs(type(given), QGeoRectangle)
    given = other.united(one)
    self.assertIs(type(given), QGeoRectangle)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QGeoRectangle::toString() const
    self.assertAnswer(
        one.toString(), 'QGeoRectangle({nan, nan}, {nan, nan})')
    self.assertAnswer(
        other.toString(), 'QGeoRectangle({nan, nan}, {nan, nan})')

  def test_set_top_left(self) -> None:
    """What 'setTopLeft' answers."""
    one, other = self.one, self.other
    #  void QGeoRectangle::setTopLeft(const QGeoCoordinate &topLeft)
    one.setTopLeft(QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(one.topLeft(), QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(
        one.toString(), 'QGeoRectangle({1.5, 0.25}, {nan, nan})')
    other.setTopLeft(QGeoCoordinate())

  def test_set_top_right(self) -> None:
    """What 'setTopRight' answers."""
    one, other = self.one, self.other
    #  void QGeoRectangle::setTopRight(const QGeoCoordinate &topRight)
    one.setTopRight(QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(
        one.toString(), 'QGeoRectangle({1.5, nan}, {nan, 0.25})')
    other.setTopRight(QGeoCoordinate())

  def test_set_bottom_left(self) -> None:
    """What 'setBottomLeft' answers."""
    one, other = self.one, self.other
    #  void QGeoRectangle::setBottomLeft(const QGeoCoordinate &bottomLeft)
    one.setBottomLeft(QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(
        one.toString(), 'QGeoRectangle({nan, 0.25}, {1.5, nan})')
    other.setBottomLeft(QGeoCoordinate())

  def test_set_bottom_right(self) -> None:
    """What 'setBottomRight' answers."""
    one, other = self.one, self.other
    #  void QGeoRectangle::setBottomRight(const QGeoCoordinate &bottomRight)
    one.setBottomRight(QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(one.bottomRight(), QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(
        one.toString(), 'QGeoRectangle({nan, nan}, {1.5, 0.25})')
    other.setBottomRight(QGeoCoordinate())

  def test_set_center(self) -> None:
    """What 'setCenter' answers."""
    one, other = self.one, self.other
    #  void QGeoRectangle::setCenter(const QGeoCoordinate &center)
    one.setCenter(QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(one.topLeft(), QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(one.topRight(), QGeoCoordinate(1.5, 0.25))
    self.assertAnswer(one.bottomLeft(), QGeoCoordinate(1.5, 0.25))
    self.assertAnswer(one.bottomRight(), QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(one.center(), QGeoCoordinate(1.5, 0.25))
    self.assertAnswer(one.width(), 0.0)
    self.assertAnswer(one.height(), 0.0)
    self.assertAnswer(
        one.toString(), 'QGeoRectangle({1.5, 0.25}, {1.5, 0.25})')
    self.assertAnswer(one.isValid(), True)
    other.setCenter(QGeoCoordinate())

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void QGeoRectangle::setWidth(double degreesWidth)
    one.setWidth(1.5)
    other.setWidth(0.25)

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void QGeoRectangle::setHeight(double degreesHeight)
    one.setHeight(1.5)
    other.setHeight(0.25)

  def test_or(self) -> None:
    """What 'operator|' answers."""
    one, other = self.one, self.other
    #  QGeoRectangle QGeoRectangle::operator|(const QGeoRectangle &rectangle)
    #      const
    given = one | other
    self.assertIs(type(given), QGeoRectangle)
    given = other | one
    self.assertIs(type(given), QGeoRectangle)

  def test_ior(self) -> None:
    """What 'operator|=' answers."""
    one, other = self.one, self.other
    #  QGeoRectangle &QGeoRectangle::operator|=(const QGeoRectangle
    #      &rectangle)
    one |= other
    other |= one

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDataStream &operator<<(QDataStream &stream, const QGeoRectangle
    #      &rectangle)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'\x00\x00\x00\x01\x7f\xf8\x00\x00\x00\x00\x00\x00\x7f\xf8\x00'
            b'\x00\x00\x00\x00\x00\x7f\xf8\x00\x00\x00\x00\x00\x00\x7f\xf8'
            b'\x00\x00\x00\x00\x00\x00\x7f\xf8\x00\x00\x00\x00\x00\x00\x7f'
            b'\xf8\x00\x00\x00\x00\x00\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\x00\x00\x00\x01\x7f\xf8\x00\x00\x00\x00\x00\x00\x7f\xf8\x00'
            b'\x00\x00\x00\x00\x00\x7f\xf8\x00\x00\x00\x00\x00\x00\x7f\xf8'
            b'\x00\x00\x00\x00\x00\x00\x7f\xf8\x00\x00\x00\x00\x00\x00\x7f'
            b'\xf8\x00\x00\x00\x00\x00\x00'))

  def test_made(self) -> None:
    """What a new QGeoRectangle answers."""
    one, other = self.one, self.other
    #  QGeoRectangle::QGeoRectangle()
    made = QGeoRectangle()
    #  QGeoRectangle::QGeoRectangle(const QGeoCoordinate &center, double
    #      degreesWidth, double degreesHeight)
    made = QGeoRectangle(QGeoCoordinate(1.5, 0.25, 3.0), 1.5, 0.25)
    self.assertAnswer(made.topLeft(), QGeoCoordinate(1.625, -0.5))
    self.assertAnswer(made.topRight(), QGeoCoordinate(1.625, 1.0))
    self.assertAnswer(made.bottomLeft(), QGeoCoordinate(1.375, -0.5))
    self.assertAnswer(made.bottomRight(), QGeoCoordinate(1.375, 1.0))
    self.assertAnswer(made.center(), QGeoCoordinate(1.5, 0.25))
    self.assertAnswer(made.width(), 1.5)
    self.assertAnswer(made.height(), 0.25)
    self.assertAnswer(
        made.toString(), 'QGeoRectangle({1.625, -0.5}, {1.375, 1})')
    self.assertAnswer(made.isValid(), True)
    self.assertAnswer(made.isEmpty(), False)
    made = QGeoRectangle(QGeoCoordinate(), 0.25, 3.0)
    #  QGeoRectangle::QGeoRectangle(const QGeoCoordinate &topLeft, const
    #      QGeoCoordinate &bottomRight)
    made = QGeoRectangle(QGeoCoordinate(1.5, 0.25, 3.0), QGeoCoordinate())
    self.assertAnswer(made.topLeft(), QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(
        made.toString(), 'QGeoRectangle({1.5, 0.25}, {nan, nan})')
    made = QGeoRectangle(QGeoCoordinate(), QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(made.bottomRight(), QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(
        made.toString(), 'QGeoRectangle({nan, nan}, {1.5, 0.25})')
    #  QGeoRectangle::QGeoRectangle(const QList<QGeoCoordinate> &coordinates)
    made = QGeoRectangle(
        QList[QGeoCoordinate](
            [
                QGeoCoordinate(1.5, 0.25, 3.0),
                QGeoCoordinate(),
                QGeoCoordinate(1.5, 0.25, 3.0)]))
    self.assertAnswer(made.topLeft(), QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(made.topRight(), QGeoCoordinate(1.5, 0.25))
    self.assertAnswer(made.bottomLeft(), QGeoCoordinate(1.5, 0.25))
    self.assertAnswer(made.bottomRight(), QGeoCoordinate(1.5, 0.25, 3.0))
    self.assertAnswer(made.center(), QGeoCoordinate(1.5, 0.25))
    self.assertAnswer(made.width(), 0.0)
    self.assertAnswer(made.height(), 0.0)
    self.assertAnswer(
        made.toString(), 'QGeoRectangle({1.5, 0.25}, {1.5, 0.25})')
    self.assertAnswer(made.isValid(), True)
    made = QGeoRectangle(
        QList[QGeoCoordinate](
            [
                QGeoCoordinate(),
                QGeoCoordinate(1.5, 0.25, 3.0),
                QGeoCoordinate()]))
    #  QGeoRectangle::QGeoRectangle(const QGeoRectangle &other)
    made = QGeoRectangle(other)
    made = QGeoRectangle(one)
    #  QGeoRectangle::QGeoRectangle(const QGeoShape &other)
    made = QGeoRectangle(QGeoShape())
    made = QGeoRectangle(QGeoShape())

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QGeoRectangle::translate(double degreesLatitude, double
    #      degreesLongitude)
    one.translate(1.5, 0.25)
    other.translate(0.25, 3.0)

  def test_extend_rectangle(self) -> None:
    """What 'extendRectangle' answers."""
    one, other = self.one, self.other
    #  void QGeoRectangle::extendRectangle(const QGeoCoordinate &coordinate)
    one.extendRectangle(QGeoCoordinate(1.5, 0.25, 3.0))
    other.extendRectangle(QGeoCoordinate())
