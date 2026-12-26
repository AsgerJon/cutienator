"""
TestQGeoAreaMonitorInfo asks each function of QGeoAreaMonitorInfo what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDate, QDateTime, QMap, QTime, QTimeZone
from cutienator.QtCore import QVariant
from cutienator.QtPositioning import QGeoAreaMonitorInfo, QGeoShape

from tests.charon_test import CharonTest


class TestQGeoAreaMonitorInfo(CharonTest):
  """The functions of QGeoAreaMonitorInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoAreaMonitorInfo('Hello World')
    self.other = QGeoAreaMonitorInfo()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QGeoAreaMonitorInfo::name() const
    self.assertAnswer(one.name(), 'Hello World')
    self.assertAnswer(other.name(), '')

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QGeoAreaMonitorInfo::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_area(self) -> None:
    """What 'area' answers."""
    one, other = self.one, self.other
    #  QGeoShape QGeoAreaMonitorInfo::area() const
    given = one.area()
    self.assertIs(type(given), QGeoShape)
    given = other.area()
    self.assertIs(type(given), QGeoShape)

  def test_expiration(self) -> None:
    """What 'expiration' answers."""
    one, other = self.one, self.other
    #  QDateTime QGeoAreaMonitorInfo::expiration() const
    self.assertAnswer(one.expiration(), QDateTime())
    self.assertAnswer(other.expiration(), QDateTime())

  def test_is_persistent(self) -> None:
    """What 'isPersistent' answers."""
    one, other = self.one, self.other
    #  bool QGeoAreaMonitorInfo::isPersistent() const
    self.assertAnswer(one.isPersistent(), False)
    self.assertAnswer(other.isPersistent(), False)

  def test_notification_parameters(self) -> None:
    """What 'notificationParameters' answers."""
    one, other = self.one, self.other
    #  QVariantMap QGeoAreaMonitorInfo::notificationParameters() const
    self.assertAnswer(one.notificationParameters(), QMap[str, QVariant]({}))
    self.assertAnswer(
        other.notificationParameters(), QMap[str, QVariant]({}))

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void QGeoAreaMonitorInfo::setName(const QString &name)
    one.setName('Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_area(self) -> None:
    """What 'setArea' answers."""
    one, other = self.one, self.other
    #  void QGeoAreaMonitorInfo::setArea(const QGeoShape &newShape)
    one.setArea(QGeoShape())
    other.setArea(QGeoShape())

  def test_set_expiration(self) -> None:
    """What 'setExpiration' answers."""
    one, other = self.one, self.other
    #  void QGeoAreaMonitorInfo::setExpiration(const QDateTime &expiry)
    one.setExpiration(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(
        one.expiration(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setExpiration(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        other.expiration(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_set_persistent(self) -> None:
    """What 'setPersistent' answers."""
    one, other = self.one, self.other
    #  void QGeoAreaMonitorInfo::setPersistent(bool isPersistent)
    one.setPersistent(True)
    self.assertAnswer(one.isPersistent(), True)
    other.setPersistent(False)

  def test_set_notification_parameters(self) -> None:
    """What 'setNotificationParameters' answers."""
    one, other = self.one, self.other
    #  void QGeoAreaMonitorInfo::setNotificationParameters(const QVariantMap
    #      &parameters)
    one.setNotificationParameters(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.assertAnswer(
        one.notificationParameters(),
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    other.setNotificationParameters(
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))
    self.assertAnswer(
        other.notificationParameters(),
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QGeoAreaMonitorInfo &lhs, const
    #      QGeoAreaMonitorInfo &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QGeoAreaMonitorInfo('Hello World'), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QGeoAreaMonitorInfo &lhs, const
    #      QGeoAreaMonitorInfo &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QGeoAreaMonitorInfo('Hello World'), True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug dbg, const QGeoAreaMonitorInfo &monitor)
    self.assertAnswer(
        self.debugged(one),
        'QGeoAreaMonitorInfo("Hello World", QGeoShape(Unknown), persistent:'
        ' false, expiry: QDateTime(Invalid)) ')
    self.assertAnswer(
        self.debugged(other),
        'QGeoAreaMonitorInfo("", QGeoShape(Unknown), persistent: false, exp'
        'iry: QDateTime(Invalid)) ')

  def test_made(self) -> None:
    """What a new QGeoAreaMonitorInfo answers."""
    one, other = self.one, self.other
    #  QGeoAreaMonitorInfo::QGeoAreaMonitorInfo(const QString &name)
    made = QGeoAreaMonitorInfo('Hello World')
    made = QGeoAreaMonitorInfo('abcdefgh')
    self.assertAnswer(made.name(), 'abcdefgh')
    made = QGeoAreaMonitorInfo()
    self.assertAnswer(made.name(), '')
    #  QGeoAreaMonitorInfo::QGeoAreaMonitorInfo(const QGeoAreaMonitorInfo
    #      &other)
    made = QGeoAreaMonitorInfo(other)
    self.assertAnswer(made.name(), '')
    made = QGeoAreaMonitorInfo(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QGeoAreaMonitorInfo::swap(QGeoAreaMonitorInfo &other)
    one.swap(other)
    self.assertAnswer(one.name(), '')
    other.swap(one)

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QGeoAreaMonitorInfo::detach()
    one.detach()
    other.detach()
