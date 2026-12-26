"""
TestQOpcUaConnectionSettings asks each function of QOpcUaConnectionSettings
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringList
from cutienator.QtOpcUa import QOpcUaConnectionSettings

from tests.charon_test import CharonTest


class TestQOpcUaConnectionSettings(CharonTest):
  """The functions of QOpcUaConnectionSettings."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaConnectionSettings()
    self.other = QOpcUaConnectionSettings()

  def test_session_locale_ids(self) -> None:
    """What 'sessionLocaleIds' answers."""
    one, other = self.one, self.other
    #  QStringList QOpcUaConnectionSettings::sessionLocaleIds() const
    self.assertAnswer(one.sessionLocaleIds(), QStringList([]))
    self.assertAnswer(other.sessionLocaleIds(), QStringList([]))

  def test_secure_channel_life_time(self) -> None:
    """What 'secureChannelLifeTime' answers."""
    one, other = self.one, self.other
    #  std::chrono::milliseconds
    #      QOpcUaConnectionSettings::secureChannelLifeTime() const
    self.assertAnswer(one.secureChannelLifeTime(), 600000)
    self.assertAnswer(other.secureChannelLifeTime(), 600000)

  def test_session_timeout(self) -> None:
    """What 'sessionTimeout' answers."""
    one, other = self.one, self.other
    #  std::chrono::milliseconds QOpcUaConnectionSettings::sessionTimeout()
    #      const
    self.assertAnswer(one.sessionTimeout(), 1200000)
    self.assertAnswer(other.sessionTimeout(), 1200000)

  def test_request_timeout(self) -> None:
    """What 'requestTimeout' answers."""
    one, other = self.one, self.other
    #  std::chrono::milliseconds QOpcUaConnectionSettings::requestTimeout()
    #      const
    self.assertAnswer(one.requestTimeout(), 5000)
    self.assertAnswer(other.requestTimeout(), 5000)

  def test_connect_timeout(self) -> None:
    """What 'connectTimeout' answers."""
    one, other = self.one, self.other
    #  std::chrono::milliseconds QOpcUaConnectionSettings::connectTimeout()
    #      const
    self.assertAnswer(one.connectTimeout(), 5000)
    self.assertAnswer(other.connectTimeout(), 5000)

  def test_set_session_locale_ids(self) -> None:
    """What 'setSessionLocaleIds' answers."""
    one, other = self.one, self.other
    #  void QOpcUaConnectionSettings::setSessionLocaleIds(const QStringList
    #      &localeIds)
    one.setSessionLocaleIds(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.sessionLocaleIds(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setSessionLocaleIds(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.sessionLocaleIds(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

  def test_set_secure_channel_life_time(self) -> None:
    """What 'setSecureChannelLifeTime' answers."""
    one, other = self.one, self.other
    #  void QOpcUaConnectionSettings::setSecureChannelLifeTime(std::chrono::m
    #      illiseconds lifeTime)
    one.setSecureChannelLifeTime(2)
    self.assertAnswer(one.secureChannelLifeTime(), 2)
    other.setSecureChannelLifeTime(3)
    self.assertAnswer(other.secureChannelLifeTime(), 3)

  def test_set_session_timeout(self) -> None:
    """What 'setSessionTimeout' answers."""
    one, other = self.one, self.other
    #  void
    #      QOpcUaConnectionSettings::setSessionTimeout(std::chrono::milliseco
    #      nds timeout)
    one.setSessionTimeout(2)
    self.assertAnswer(one.sessionTimeout(), 2)
    other.setSessionTimeout(3)
    self.assertAnswer(other.sessionTimeout(), 3)

  def test_set_request_timeout(self) -> None:
    """What 'setRequestTimeout' answers."""
    one, other = self.one, self.other
    #  void
    #      QOpcUaConnectionSettings::setRequestTimeout(std::chrono::milliseco
    #      nds timeout)
    one.setRequestTimeout(2)
    self.assertAnswer(one.requestTimeout(), 2)
    other.setRequestTimeout(3)
    self.assertAnswer(other.requestTimeout(), 3)

  def test_set_connect_timeout(self) -> None:
    """What 'setConnectTimeout' answers."""
    one, other = self.one, self.other
    #  void
    #      QOpcUaConnectionSettings::setConnectTimeout(std::chrono::milliseco
    #      nds timeout)
    one.setConnectTimeout(2)
    self.assertAnswer(one.connectTimeout(), 2)
    other.setConnectTimeout(3)
    self.assertAnswer(other.connectTimeout(), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QOpcUaConnectionSettings &lhs, const
    #      QOpcUaConnectionSettings &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaConnectionSettings(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QOpcUaConnectionSettings &lhs, const
    #      QOpcUaConnectionSettings &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QOpcUaConnectionSettings(), False)

  def test_made(self) -> None:
    """What a new QOpcUaConnectionSettings answers."""
    one, other = self.one, self.other
    #  QOpcUaConnectionSettings::QOpcUaConnectionSettings()
    made = QOpcUaConnectionSettings()
    #  QOpcUaConnectionSettings::QOpcUaConnectionSettings(const
    #      QOpcUaConnectionSettings &other)
    made = QOpcUaConnectionSettings(other)
    made = QOpcUaConnectionSettings(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QOpcUaConnectionSettings::swap(QOpcUaConnectionSettings &other)
    one.swap(other)
    other.swap(one)
