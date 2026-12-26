"""
TestQHostInfo asks each function of QHostInfo what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject
from cutienator.QtNetwork import QHostAddress, QHostInfo

from tests.charon_test import CharonTest


class TestQHostInfo(CharonTest):
  """The functions of QHostInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHostInfo(2)
    self.other = QHostInfo()

  def test_lookup_host(self) -> None:
    """What 'lookupHost' answers."""
    #  int QHostInfo::lookupHost(const QString &name, const QObject
    #      *receiver, const char *member)
    receiver = QObject()
    self.assertAnswer(
        QHostInfo.lookupHost('Hello World', receiver, 'Hello World'), -1)
    receiver2 = QObject()
    self.assertAnswer(
        QHostInfo.lookupHost('abcdefgh', receiver2, 'abcdefgh'), -1)

  def test_host_name(self) -> None:
    """What 'hostName' answers."""
    one, other = self.one, self.other
    #  QString QHostInfo::hostName() const
    self.assertAnswer(one.hostName(), '')
    self.assertAnswer(other.hostName(), '')

  def test_addresses(self) -> None:
    """What 'addresses' answers."""
    one, other = self.one, self.other
    #  QList<QHostAddress> QHostInfo::addresses() const
    self.assertAnswer(one.addresses(), QList[QHostAddress]([]))
    self.assertAnswer(other.addresses(), QList[QHostAddress]([]))

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  HostInfoError QHostInfo::error() const
    self.assertAnswer(one.error(), QHostInfo.HostInfoError.NoError)
    self.assertAnswer(other.error(), QHostInfo.HostInfoError.NoError)

  def test_error_string(self) -> None:
    """What 'errorString' answers."""
    one, other = self.one, self.other
    #  QString QHostInfo::errorString() const
    self.assertAnswer(one.errorString(), 'Unknown error')
    self.assertAnswer(other.errorString(), 'Unknown error')

  def test_lookup_id(self) -> None:
    """What 'lookupId' answers."""
    one, other = self.one, self.other
    #  int QHostInfo::lookupId() const
    self.assertAnswer(one.lookupId(), 2)
    self.assertAnswer(other.lookupId(), -1)

  def test_set_host_name(self) -> None:
    """What 'setHostName' answers."""
    one, other = self.one, self.other
    #  void QHostInfo::setHostName(const QString &name)
    one.setHostName('Hello World')
    self.assertAnswer(one.hostName(), 'Hello World')
    other.setHostName('abcdefgh')
    self.assertAnswer(other.hostName(), 'abcdefgh')

  def test_set_addresses(self) -> None:
    """What 'setAddresses' answers."""
    one, other = self.one, self.other
    #  void QHostInfo::setAddresses(const QList<QHostAddress> &addresses)
    one.setAddresses(
        QList[QHostAddress](
            [QHostAddress(2), QHostAddress(), QHostAddress(2)]))
    self.assertAnswer(
        one.addresses(),
        QList[QHostAddress](
            [
                QHostAddress('0.0.0.2'),
                QHostAddress(),
                QHostAddress('0.0.0.2')]))
    other.setAddresses(
        QList[QHostAddress](
            [QHostAddress(), QHostAddress(2), QHostAddress()]))
    self.assertAnswer(
        other.addresses(),
        QList[QHostAddress](
            [QHostAddress(), QHostAddress('0.0.0.2'), QHostAddress()]))

  def test_set_error(self) -> None:
    """What 'setError' answers."""
    one, other = self.one, self.other
    #  void QHostInfo::setError(HostInfoError error)
    one.setError(QHostInfo.HostInfoError.HostNotFound)
    self.assertAnswer(one.error(), QHostInfo.HostInfoError.HostNotFound)
    other.setError(QHostInfo.HostInfoError.UnknownError)
    self.assertAnswer(other.error(), QHostInfo.HostInfoError.UnknownError)

  def test_set_error_string(self) -> None:
    """What 'setErrorString' answers."""
    one, other = self.one, self.other
    #  void QHostInfo::setErrorString(const QString &errorString)
    one.setErrorString('Hello World')
    self.assertAnswer(one.errorString(), 'Hello World')
    other.setErrorString('abcdefgh')
    self.assertAnswer(other.errorString(), 'abcdefgh')

  def test_set_lookup_id(self) -> None:
    """What 'setLookupId' answers."""
    one, other = self.one, self.other
    #  void QHostInfo::setLookupId(int id)
    one.setLookupId(2)
    other.setLookupId(3)
    self.assertAnswer(other.lookupId(), 3)

  def test_made(self) -> None:
    """What a new QHostInfo answers."""
    one, other = self.one, self.other
    #  QHostInfo::QHostInfo(int lookupId)
    made = QHostInfo(2)
    made = QHostInfo(3)
    self.assertAnswer(made.lookupId(), 3)
    made = QHostInfo()
    self.assertAnswer(made.lookupId(), -1)
    #  QHostInfo::QHostInfo(const QHostInfo &d)
    made = QHostInfo(other)
    self.assertAnswer(made.lookupId(), -1)
    made = QHostInfo(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QHostInfo::swap(QHostInfo &other)
    one.swap(other)
    self.assertAnswer(one.lookupId(), -1)
    other.swap(one)
