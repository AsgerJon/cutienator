"""
TestQNetworkAddressEntry asks each function of QNetworkAddressEntry what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDeadlineTimer
from cutienator.QtNetwork import QHostAddress, QNetworkAddressEntry

from tests.charon_test import CharonTest


class TestQNetworkAddressEntry(CharonTest):
  """The functions of QNetworkAddressEntry."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNetworkAddressEntry()
    self.other = QNetworkAddressEntry()

  def test_dns_eligibility(self) -> None:
    """What 'dnsEligibility' answers."""
    one, other = self.one, self.other
    #  DnsEligibilityStatus QNetworkAddressEntry::dnsEligibility() const
    self.assertAnswer(
        one.dnsEligibility(),
        QNetworkAddressEntry.DnsEligibilityStatus.DnsEligibilityUnknown)
    self.assertAnswer(
        other.dnsEligibility(),
        QNetworkAddressEntry.DnsEligibilityStatus.DnsEligibilityUnknown)

  def test_ip(self) -> None:
    """What 'ip' answers."""
    one, other = self.one, self.other
    #  QHostAddress QNetworkAddressEntry::ip() const
    self.assertAnswer(one.ip(), QHostAddress())
    self.assertAnswer(other.ip(), QHostAddress())

  def test_netmask(self) -> None:
    """What 'netmask' answers."""
    one, other = self.one, self.other
    #  QHostAddress QNetworkAddressEntry::netmask() const
    self.assertAnswer(one.netmask(), QHostAddress())
    self.assertAnswer(other.netmask(), QHostAddress())

  def test_prefix_length(self) -> None:
    """What 'prefixLength' answers."""
    one, other = self.one, self.other
    #  int QNetworkAddressEntry::prefixLength() const
    self.assertAnswer(one.prefixLength(), -1)
    self.assertAnswer(other.prefixLength(), -1)

  def test_broadcast(self) -> None:
    """What 'broadcast' answers."""
    one, other = self.one, self.other
    #  QHostAddress QNetworkAddressEntry::broadcast() const
    self.assertAnswer(one.broadcast(), QHostAddress())
    self.assertAnswer(other.broadcast(), QHostAddress())

  def test_is_lifetime_known(self) -> None:
    """What 'isLifetimeKnown' answers."""
    one, other = self.one, self.other
    #  bool QNetworkAddressEntry::isLifetimeKnown() const
    self.assertAnswer(one.isLifetimeKnown(), False)
    self.assertAnswer(other.isLifetimeKnown(), False)

  def test_preferred_lifetime(self) -> None:
    """What 'preferredLifetime' answers."""
    one, other = self.one, self.other
    #  QDeadlineTimer QNetworkAddressEntry::preferredLifetime() const
    given = one.preferredLifetime()
    self.assertIs(type(given), QDeadlineTimer)
    self.assertAnswer(given.isForever(), True)
    self.assertAnswer(given.hasExpired(), False)
    self.assertAnswer(given.remainingTime(), -1)
    self.assertAnswer(given.remainingTimeNSecs(), -1)
    self.assertAnswer(given.deadline(), 9223372036854775807)
    self.assertAnswer(given.deadlineNSecs(), 9223372036854775807)
    self.assertAnswer(given.remainingTimeAsDuration(), 9223372036854775807)
    given = other.preferredLifetime()
    self.assertIs(type(given), QDeadlineTimer)
    self.assertAnswer(given.isForever(), True)
    self.assertAnswer(given.hasExpired(), False)
    self.assertAnswer(given.remainingTime(), -1)
    self.assertAnswer(given.remainingTimeNSecs(), -1)
    self.assertAnswer(given.deadline(), 9223372036854775807)
    self.assertAnswer(given.deadlineNSecs(), 9223372036854775807)
    self.assertAnswer(given.remainingTimeAsDuration(), 9223372036854775807)

  def test_validity_lifetime(self) -> None:
    """What 'validityLifetime' answers."""
    one, other = self.one, self.other
    #  QDeadlineTimer QNetworkAddressEntry::validityLifetime() const
    given = one.validityLifetime()
    self.assertIs(type(given), QDeadlineTimer)
    self.assertAnswer(given.isForever(), True)
    self.assertAnswer(given.hasExpired(), False)
    self.assertAnswer(given.remainingTime(), -1)
    self.assertAnswer(given.remainingTimeNSecs(), -1)
    self.assertAnswer(given.deadline(), 9223372036854775807)
    self.assertAnswer(given.deadlineNSecs(), 9223372036854775807)
    self.assertAnswer(given.remainingTimeAsDuration(), 9223372036854775807)
    given = other.validityLifetime()
    self.assertIs(type(given), QDeadlineTimer)
    self.assertAnswer(given.isForever(), True)
    self.assertAnswer(given.hasExpired(), False)
    self.assertAnswer(given.remainingTime(), -1)
    self.assertAnswer(given.remainingTimeNSecs(), -1)
    self.assertAnswer(given.deadline(), 9223372036854775807)
    self.assertAnswer(given.deadlineNSecs(), 9223372036854775807)
    self.assertAnswer(given.remainingTimeAsDuration(), 9223372036854775807)

  def test_is_permanent(self) -> None:
    """What 'isPermanent' answers."""
    one, other = self.one, self.other
    #  bool QNetworkAddressEntry::isPermanent() const
    self.assertAnswer(one.isPermanent(), True)
    self.assertAnswer(other.isPermanent(), True)

  def test_is_temporary(self) -> None:
    """What 'isTemporary' answers."""
    one, other = self.one, self.other
    #  bool QNetworkAddressEntry::isTemporary() const
    self.assertAnswer(one.isTemporary(), False)
    self.assertAnswer(other.isTemporary(), False)

  def test_set_dns_eligibility(self) -> None:
    """What 'setDnsEligibility' answers."""
    one, other = self.one, self.other
    #  void QNetworkAddressEntry::setDnsEligibility(DnsEligibilityStatus
    #      status)
    one.setDnsEligibility(
        QNetworkAddressEntry.DnsEligibilityStatus.DnsEligibilityUnknown)
    other.setDnsEligibility(
        QNetworkAddressEntry.DnsEligibilityStatus.DnsEligible)
    self.assertAnswer(
        other.dnsEligibility(),
        QNetworkAddressEntry.DnsEligibilityStatus.DnsEligible)

  def test_set_ip(self) -> None:
    """What 'setIp' answers."""
    one, other = self.one, self.other
    #  void QNetworkAddressEntry::setIp(const QHostAddress &newIp)
    one.setIp(QHostAddress(2))
    self.assertAnswer(one.ip(), QHostAddress('0.0.0.2'))
    other.setIp(QHostAddress())

  def test_set_netmask(self) -> None:
    """What 'setNetmask' answers."""
    one, other = self.one, self.other
    #  void QNetworkAddressEntry::setNetmask(const QHostAddress &newNetmask)
    one.setNetmask(QHostAddress(2))
    other.setNetmask(QHostAddress())

  def test_set_prefix_length(self) -> None:
    """What 'setPrefixLength' answers."""
    one, other = self.one, self.other
    #  void QNetworkAddressEntry::setPrefixLength(int length)
    one.setPrefixLength(2)
    other.setPrefixLength(3)

  def test_set_broadcast(self) -> None:
    """What 'setBroadcast' answers."""
    one, other = self.one, self.other
    #  void QNetworkAddressEntry::setBroadcast(const QHostAddress
    #      &newBroadcast)
    one.setBroadcast(QHostAddress(2))
    self.assertAnswer(one.broadcast(), QHostAddress('0.0.0.2'))
    other.setBroadcast(QHostAddress())

  def test_set_address_lifetime(self) -> None:
    """What 'setAddressLifetime' answers."""
    one, other = self.one, self.other
    #  void QNetworkAddressEntry::setAddressLifetime(QDeadlineTimer
    #      preferred, QDeadlineTimer validity)
    one.setAddressLifetime(
        QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever),
        QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever))
    self.assertAnswer(one.isLifetimeKnown(), True)
    other.setAddressLifetime(
        QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever),
        QDeadlineTimer(QDeadlineTimer.ForeverConstant.Forever))
    self.assertAnswer(other.isLifetimeKnown(), True)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QNetworkAddressEntry::operator==(const QNetworkAddressEntry
    #      &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QNetworkAddressEntry(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QNetworkAddressEntry::operator!=(const QNetworkAddressEntry
    #      &other) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QNetworkAddressEntry(), False)

  def test_made(self) -> None:
    """What a new QNetworkAddressEntry answers."""
    one, other = self.one, self.other
    #  QNetworkAddressEntry::QNetworkAddressEntry()
    made = QNetworkAddressEntry()
    #  QNetworkAddressEntry::QNetworkAddressEntry(const QNetworkAddressEntry
    #      &other)
    made = QNetworkAddressEntry(other)
    made = QNetworkAddressEntry(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QNetworkAddressEntry::swap(QNetworkAddressEntry &other)
    one.swap(other)
    other.swap(one)

  def test_clear_address_lifetime(self) -> None:
    """What 'clearAddressLifetime' answers."""
    one, other = self.one, self.other
    #  void QNetworkAddressEntry::clearAddressLifetime()
    one.clearAddressLifetime()
    other.clearAddressLifetime()
