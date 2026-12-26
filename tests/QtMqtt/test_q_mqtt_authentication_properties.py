"""
TestQMqttAuthenticationProperties asks each function of
QMqttAuthenticationProperties what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtMqtt import QMqttAuthenticationProperties
from cutienator.QtMqtt import QMqttUserProperties

from tests.charon_test import CharonTest


class TestQMqttAuthenticationProperties(CharonTest):
  """The functions of QMqttAuthenticationProperties."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMqttAuthenticationProperties()
    self.other = QMqttAuthenticationProperties()

  def test_authentication_method(self) -> None:
    """What 'authenticationMethod' answers."""
    one, other = self.one, self.other
    #  QString QMqttAuthenticationProperties::authenticationMethod() const
    self.assertAnswer(one.authenticationMethod(), '')
    self.assertAnswer(other.authenticationMethod(), '')

  def test_authentication_data(self) -> None:
    """What 'authenticationData' answers."""
    one, other = self.one, self.other
    #  QByteArray QMqttAuthenticationProperties::authenticationData() const
    self.assertAnswer(one.authenticationData(), QByteArray(b''))
    self.assertAnswer(other.authenticationData(), QByteArray(b''))

  def test_reason(self) -> None:
    """What 'reason' answers."""
    one, other = self.one, self.other
    #  QString QMqttAuthenticationProperties::reason() const
    self.assertAnswer(one.reason(), '')
    self.assertAnswer(other.reason(), '')

  def test_user_properties(self) -> None:
    """What 'userProperties' answers."""
    one, other = self.one, self.other
    #  QMqttUserProperties QMqttAuthenticationProperties::userProperties()
    #      const
    given = one.userProperties()
    self.assertIs(type(given), QMqttUserProperties)
    given = other.userProperties()
    self.assertIs(type(given), QMqttUserProperties)

  def test_set_authentication_method(self) -> None:
    """What 'setAuthenticationMethod' answers."""
    one, other = self.one, self.other
    #  void QMqttAuthenticationProperties::setAuthenticationMethod(const
    #      QString &method)
    one.setAuthenticationMethod('Hello World')
    self.assertAnswer(one.authenticationMethod(), 'Hello World')
    other.setAuthenticationMethod('abcdefgh')
    self.assertAnswer(other.authenticationMethod(), 'abcdefgh')

  def test_set_authentication_data(self) -> None:
    """What 'setAuthenticationData' answers."""
    one, other = self.one, self.other
    #  void QMqttAuthenticationProperties::setAuthenticationData(const
    #      QByteArray &adata)
    one.setAuthenticationData(QByteArray(b'Hello World'))
    self.assertAnswer(one.authenticationData(), QByteArray(b'Hello World'))
    other.setAuthenticationData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.authenticationData(), QByteArray(b'abcdefgh'))

  def test_set_reason(self) -> None:
    """What 'setReason' answers."""
    one, other = self.one, self.other
    #  void QMqttAuthenticationProperties::setReason(const QString &r)
    one.setReason('Hello World')
    self.assertAnswer(one.reason(), 'Hello World')
    other.setReason('abcdefgh')
    self.assertAnswer(other.reason(), 'abcdefgh')

  def test_set_user_properties(self) -> None:
    """What 'setUserProperties' answers."""
    one, other = self.one, self.other
    #  void QMqttAuthenticationProperties::setUserProperties(const
    #      QMqttUserProperties &user)
    one.setUserProperties(QMqttUserProperties())
    other.setUserProperties(QMqttUserProperties())

  def test_made(self) -> None:
    """What a new QMqttAuthenticationProperties answers."""
    one, other = self.one, self.other
    #  QMqttAuthenticationProperties::QMqttAuthenticationProperties()
    made = QMqttAuthenticationProperties()
    #  QMqttAuthenticationProperties::QMqttAuthenticationProperties(const
    #      QMqttAuthenticationProperties &a0)
    made = QMqttAuthenticationProperties(other)
    made = QMqttAuthenticationProperties(one)
