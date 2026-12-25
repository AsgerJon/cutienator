"""
TestQGeoRectangle asks each function of QGeoRectangle what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtPositioning import QGeoCoordinate, QGeoRectangle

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
    given = one.topLeft()
    self.assertIs(type(given), QGeoCoordinate)
    given = other.topLeft()
    self.assertIs(type(given), QGeoCoordinate)

  def test_top_right(self) -> None:
    """What 'topRight' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoRectangle::topRight() const
    given = one.topRight()
    self.assertIs(type(given), QGeoCoordinate)
    given = other.topRight()
    self.assertIs(type(given), QGeoCoordinate)

  def test_bottom_left(self) -> None:
    """What 'bottomLeft' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoRectangle::bottomLeft() const
    given = one.bottomLeft()
    self.assertIs(type(given), QGeoCoordinate)
    given = other.bottomLeft()
    self.assertIs(type(given), QGeoCoordinate)

  def test_bottom_right(self) -> None:
    """What 'bottomRight' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoRectangle::bottomRight() const
    given = one.bottomRight()
    self.assertIs(type(given), QGeoCoordinate)
    given = other.bottomRight()
    self.assertIs(type(given), QGeoCoordinate)

  def test_center(self) -> None:
    """What 'center' answers."""
    one, other = self.one, self.other
    #  QGeoCoordinate QGeoRectangle::center() const
    given = one.center()
    self.assertIs(type(given), QGeoCoordinate)
    given = other.center()
    self.assertIs(type(given), QGeoCoordinate)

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

  def test_made(self) -> None:
    """What a new QGeoRectangle answers."""
    one, other = self.one, self.other
    #  QGeoRectangle::QGeoRectangle()
    made = QGeoRectangle()
    #  QGeoRectangle::QGeoRectangle(const QGeoRectangle &other)
    made = QGeoRectangle(other)
    made = QGeoRectangle(one)

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QGeoRectangle::translate(double degreesLatitude, double
    #      degreesLongitude)
    one.translate(1.5, 0.25)
    other.translate(0.25, 3.0)
