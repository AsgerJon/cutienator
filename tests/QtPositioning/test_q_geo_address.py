"""
TestQGeoAddress asks each function of QGeoAddress what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtPositioning import QGeoAddress

from tests.charon_test import CharonTest


class TestQGeoAddress(CharonTest):
  """The functions of QGeoAddress."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoAddress()
    self.other = QGeoAddress()

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QGeoAddress::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_country(self) -> None:
    """What 'country' answers."""
    one, other = self.one, self.other
    #  QString QGeoAddress::country() const
    self.assertAnswer(one.country(), '')
    self.assertAnswer(other.country(), '')

  def test_country_code(self) -> None:
    """What 'countryCode' answers."""
    one, other = self.one, self.other
    #  QString QGeoAddress::countryCode() const
    self.assertAnswer(one.countryCode(), '')
    self.assertAnswer(other.countryCode(), '')

  def test_state(self) -> None:
    """What 'state' answers."""
    one, other = self.one, self.other
    #  QString QGeoAddress::state() const
    self.assertAnswer(one.state(), '')
    self.assertAnswer(other.state(), '')

  def test_county(self) -> None:
    """What 'county' answers."""
    one, other = self.one, self.other
    #  QString QGeoAddress::county() const
    self.assertAnswer(one.county(), '')
    self.assertAnswer(other.county(), '')

  def test_city(self) -> None:
    """What 'city' answers."""
    one, other = self.one, self.other
    #  QString QGeoAddress::city() const
    self.assertAnswer(one.city(), '')
    self.assertAnswer(other.city(), '')

  def test_district(self) -> None:
    """What 'district' answers."""
    one, other = self.one, self.other
    #  QString QGeoAddress::district() const
    self.assertAnswer(one.district(), '')
    self.assertAnswer(other.district(), '')

  def test_postal_code(self) -> None:
    """What 'postalCode' answers."""
    one, other = self.one, self.other
    #  QString QGeoAddress::postalCode() const
    self.assertAnswer(one.postalCode(), '')
    self.assertAnswer(other.postalCode(), '')

  def test_street(self) -> None:
    """What 'street' answers."""
    one, other = self.one, self.other
    #  QString QGeoAddress::street() const
    self.assertAnswer(one.street(), '')
    self.assertAnswer(other.street(), '')

  def test_street_number(self) -> None:
    """What 'streetNumber' answers."""
    one, other = self.one, self.other
    #  QString QGeoAddress::streetNumber() const
    self.assertAnswer(one.streetNumber(), '')
    self.assertAnswer(other.streetNumber(), '')

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QGeoAddress::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_is_text_generated(self) -> None:
    """What 'isTextGenerated' answers."""
    one, other = self.one, self.other
    #  bool QGeoAddress::isTextGenerated() const
    self.assertAnswer(one.isTextGenerated(), True)
    self.assertAnswer(other.isTextGenerated(), True)

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QGeoAddress::setText(const QString &text)
    one.setText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.isTextGenerated(), False)
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.isTextGenerated(), False)

  def test_set_country(self) -> None:
    """What 'setCountry' answers."""
    one, other = self.one, self.other
    #  void QGeoAddress::setCountry(const QString &country)
    one.setCountry('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.country(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setCountry('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.country(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_country_code(self) -> None:
    """What 'setCountryCode' answers."""
    one, other = self.one, self.other
    #  void QGeoAddress::setCountryCode(const QString &countryCode)
    one.setCountryCode('Hello World')
    self.assertAnswer(one.countryCode(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setCountryCode('abcdefgh')
    self.assertAnswer(other.countryCode(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_state(self) -> None:
    """What 'setState' answers."""
    one, other = self.one, self.other
    #  void QGeoAddress::setState(const QString &state)
    one.setState('Hello World')
    self.assertAnswer(one.state(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setState('abcdefgh')
    self.assertAnswer(other.state(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_county(self) -> None:
    """What 'setCounty' answers."""
    one, other = self.one, self.other
    #  void QGeoAddress::setCounty(const QString &county)
    one.setCounty('Hello World')
    self.assertAnswer(one.county(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setCounty('abcdefgh')
    self.assertAnswer(other.county(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_city(self) -> None:
    """What 'setCity' answers."""
    one, other = self.one, self.other
    #  void QGeoAddress::setCity(const QString &city)
    one.setCity('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.city(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setCity('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.city(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_district(self) -> None:
    """What 'setDistrict' answers."""
    one, other = self.one, self.other
    #  void QGeoAddress::setDistrict(const QString &district)
    one.setDistrict('Hello World')
    self.assertAnswer(one.district(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setDistrict('abcdefgh')
    self.assertAnswer(other.district(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_postal_code(self) -> None:
    """What 'setPostalCode' answers."""
    one, other = self.one, self.other
    #  void QGeoAddress::setPostalCode(const QString &postalCode)
    one.setPostalCode('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.postalCode(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setPostalCode('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.postalCode(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_street(self) -> None:
    """What 'setStreet' answers."""
    one, other = self.one, self.other
    #  void QGeoAddress::setStreet(const QString &street)
    one.setStreet('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.street(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setStreet('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.street(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_street_number(self) -> None:
    """What 'setStreetNumber' answers."""
    one, other = self.one, self.other
    #  void QGeoAddress::setStreetNumber(const QString &streetNumber)
    one.setStreetNumber('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.streetNumber(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setStreetNumber('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.streetNumber(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QGeoAddress &lhs, const QGeoAddress &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QGeoAddress(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QGeoAddress &lhs, const QGeoAddress &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QGeoAddress(), False)

  def test_made(self) -> None:
    """What a new QGeoAddress answers."""
    one, other = self.one, self.other
    #  QGeoAddress::QGeoAddress()
    made = QGeoAddress()
    #  QGeoAddress::QGeoAddress(const QGeoAddress &other)
    made = QGeoAddress(other)
    made = QGeoAddress(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QGeoAddress::swap(QGeoAddress &other)
    one.swap(other)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QGeoAddress::clear()
    one.clear()
    other.clear()
