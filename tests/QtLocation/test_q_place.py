"""
TestQPlace asks each function of QPlace what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringList, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QLocation, QPlace, QPlaceAttribute
from cutienator.QtLocation import QPlaceContent, QPlaceIcon, QPlaceRatings
from cutienator.QtLocation import QPlaceSupplier

from tests.charon_test import CharonTest


class TestQPlace(CharonTest):
  """The functions of QPlace."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlace()
    self.other = QPlace()

  def test_ratings(self) -> None:
    """What 'ratings' answers."""
    one, other = self.one, self.other
    #  QPlaceRatings QPlace::ratings() const
    given = one.ratings()
    self.assertIs(type(given), QPlaceRatings)
    given = other.ratings()
    self.assertIs(type(given), QPlaceRatings)

  def test_supplier(self) -> None:
    """What 'supplier' answers."""
    one, other = self.one, self.other
    #  QPlaceSupplier QPlace::supplier() const
    given = one.supplier()
    self.assertIs(type(given), QPlaceSupplier)
    given = other.supplier()
    self.assertIs(type(given), QPlaceSupplier)

  def test_attribution(self) -> None:
    """What 'attribution' answers."""
    one, other = self.one, self.other
    #  QString QPlace::attribution() const
    self.assertAnswer(one.attribution(), '')
    self.assertAnswer(other.attribution(), '')

  def test_icon(self) -> None:
    """What 'icon' answers."""
    one, other = self.one, self.other
    #  QPlaceIcon QPlace::icon() const
    given = one.icon()
    self.assertIs(type(given), QPlaceIcon)
    given = other.icon()
    self.assertIs(type(given), QPlaceIcon)

  def test_total_content_count(self) -> None:
    """What 'totalContentCount' answers."""
    one, other = self.one, self.other
    #  int QPlace::totalContentCount(QPlaceContent::Type type) const
    self.assertAnswer(one.totalContentCount(QPlaceContent.Type.ImageType), 0)
    self.assertAnswer(
        other.totalContentCount(QPlaceContent.Type.CustomType), 0)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QPlace::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_place_id(self) -> None:
    """What 'placeId' answers."""
    one, other = self.one, self.other
    #  QString QPlace::placeId() const
    self.assertAnswer(one.placeId(), '')
    self.assertAnswer(other.placeId(), '')

  def test_primary_phone(self) -> None:
    """What 'primaryPhone' answers."""
    one, other = self.one, self.other
    #  QString QPlace::primaryPhone() const
    self.assertAnswer(one.primaryPhone(), '')
    self.assertAnswer(other.primaryPhone(), '')

  def test_primary_fax(self) -> None:
    """What 'primaryFax' answers."""
    one, other = self.one, self.other
    #  QString QPlace::primaryFax() const
    self.assertAnswer(one.primaryFax(), '')
    self.assertAnswer(other.primaryFax(), '')

  def test_primary_email(self) -> None:
    """What 'primaryEmail' answers."""
    one, other = self.one, self.other
    #  QString QPlace::primaryEmail() const
    self.assertAnswer(one.primaryEmail(), '')
    self.assertAnswer(other.primaryEmail(), '')

  def test_primary_website(self) -> None:
    """What 'primaryWebsite' answers."""
    one, other = self.one, self.other
    #  QUrl QPlace::primaryWebsite() const
    self.assertAnswer(one.primaryWebsite(), QUrl())
    self.assertAnswer(other.primaryWebsite(), QUrl())

  def test_details_fetched(self) -> None:
    """What 'detailsFetched' answers."""
    one, other = self.one, self.other
    #  bool QPlace::detailsFetched() const
    self.assertAnswer(one.detailsFetched(), False)
    self.assertAnswer(other.detailsFetched(), False)

  def test_extended_attribute_types(self) -> None:
    """What 'extendedAttributeTypes' answers."""
    one, other = self.one, self.other
    #  QStringList QPlace::extendedAttributeTypes() const
    self.assertAnswer(one.extendedAttributeTypes(), QStringList([]))
    self.assertAnswer(other.extendedAttributeTypes(), QStringList([]))

  def test_extended_attribute(self) -> None:
    """What 'extendedAttribute' answers."""
    one, other = self.one, self.other
    #  QPlaceAttribute QPlace::extendedAttribute(const QString
    #      &attributeType) const
    given = one.extendedAttribute('Hello World')
    self.assertIs(type(given), QPlaceAttribute)
    given = other.extendedAttribute('abcdefgh')
    self.assertIs(type(given), QPlaceAttribute)

  def test_contact_types(self) -> None:
    """What 'contactTypes' answers."""
    one, other = self.one, self.other
    #  QStringList QPlace::contactTypes() const
    self.assertAnswer(one.contactTypes(), QStringList([]))
    self.assertAnswer(other.contactTypes(), QStringList([]))

  def test_visibility(self) -> None:
    """What 'visibility' answers."""
    one, other = self.one, self.other
    #  QLocation::Visibility QPlace::visibility() const
    self.assertAnswer(
        one.visibility(), QLocation.Visibility.UnspecifiedVisibility)
    self.assertAnswer(
        other.visibility(), QLocation.Visibility.UnspecifiedVisibility)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QPlace::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_set_attribution(self) -> None:
    """What 'setAttribution' answers."""
    one, other = self.one, self.other
    #  void QPlace::setAttribution(const QString &attribution)
    one.setAttribution('Hello World')
    self.assertAnswer(one.attribution(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setAttribution('abcdefgh')
    self.assertAnswer(other.attribution(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_total_content_count(self) -> None:
    """What 'setTotalContentCount' answers."""
    one, other = self.one, self.other
    #  void QPlace::setTotalContentCount(QPlaceContent::Type type, int total)
    one.setTotalContentCount(QPlaceContent.Type.ImageType, 2)
    self.assertAnswer(one.isEmpty(), False)
    other.setTotalContentCount(QPlaceContent.Type.CustomType, 3)
    self.assertAnswer(other.isEmpty(), False)

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QPlace::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_place_id(self) -> None:
    """What 'setPlaceId' answers."""
    one, other = self.one, self.other
    #  void QPlace::setPlaceId(const QString &identifier)
    one.setPlaceId('Hello World')
    self.assertAnswer(one.placeId(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setPlaceId('abcdefgh')
    self.assertAnswer(other.placeId(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_details_fetched(self) -> None:
    """What 'setDetailsFetched' answers."""
    one, other = self.one, self.other
    #  void QPlace::setDetailsFetched(bool fetched)
    one.setDetailsFetched(True)
    self.assertAnswer(one.detailsFetched(), True)
    other.setDetailsFetched(False)

  def test_set_visibility(self) -> None:
    """What 'setVisibility' answers."""
    one, other = self.one, self.other
    #  void QPlace::setVisibility(QLocation::Visibility visibility)
    one.setVisibility(QLocation.Visibility.DeviceVisibility)
    self.assertAnswer(
        one.visibility(), QLocation.Visibility.DeviceVisibility)
    self.assertAnswer(one.isEmpty(), False)
    other.setVisibility(QLocation.Visibility.PublicVisibility)
    self.assertAnswer(
        other.visibility(), QLocation.Visibility.PublicVisibility)
    self.assertAnswer(other.isEmpty(), False)

  def test_made(self) -> None:
    """What a new QPlace answers."""
    one, other = self.one, self.other
    #  QPlace::QPlace()
    made = QPlace()
    #  QPlace::QPlace(const QPlace &other)
    made = QPlace(other)
    made = QPlace(one)
