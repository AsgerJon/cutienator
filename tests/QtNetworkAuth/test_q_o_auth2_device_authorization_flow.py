"""
TestQOAuth2DeviceAuthorizationFlow asks each function of
QOAuth2DeviceAuthorizationFlow what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDate, QDateTime, QObject, QTime, QTimeZone
from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtNetworkAuth import QOAuth2DeviceAuthorizationFlow

from tests.charon_test import CharonTest


class TestQOAuth2DeviceAuthorizationFlow(CharonTest):
  """The functions of QOAuth2DeviceAuthorizationFlow."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOAuth2DeviceAuthorizationFlow()
    self.other = QOAuth2DeviceAuthorizationFlow()

  def test_made(self) -> None:
    """What a new QOAuth2DeviceAuthorizationFlow answers."""
    #  QOAuth2DeviceAuthorizationFlow::QOAuth2DeviceAuthorizationFlow()
    made = QOAuth2DeviceAuthorizationFlow()
    #  QOAuth2DeviceAuthorizationFlow::QOAuth2DeviceAuthorizationFlow(QObject
    #      *parent)
    parent3 = QObject()
    made = QOAuth2DeviceAuthorizationFlow(parent3)
    parent4 = QObject()
    made = QOAuth2DeviceAuthorizationFlow(parent4)

  def test_authorize_with_user_code(self) -> None:
    """What 'authorizeWithUserCode' answers."""
    one, other = self.one, self.other
    #  void QOAuth2DeviceAuthorizationFlow::authorizeWithUserCode(const QUrl
    #      &verificationUrl, const QString &userCode, const QUrl
    #      &completeVerificationUrl)
    self.assertEmits(
        one.authorizeWithUserCode,
        (
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
            'Hello World',
            QUrl('file:///home/me/notes.txt')),
        (
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
            'Hello World',
            QUrl('file:///home/me/notes.txt')))
    self.assertEmits(
        other.authorizeWithUserCode,
        (
            QUrl('file:///home/me/notes.txt'),
            'abcdefgh',
            QUrl('http://example.com/')),
        (
            QUrl('file:///home/me/notes.txt'),
            'abcdefgh',
            QUrl('http://example.com/')))

  def test_user_code_changed(self) -> None:
    """What 'userCodeChanged' answers."""
    one, other = self.one, self.other
    #  void QOAuth2DeviceAuthorizationFlow::userCodeChanged(const QString
    #      &userCode)
    self.assertEmits(one.userCodeChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.userCodeChanged, ('abcdefgh',), ('abcdefgh',))

  def test_verification_url_changed(self) -> None:
    """What 'verificationUrlChanged' answers."""
    one, other = self.one, self.other
    #  void QOAuth2DeviceAuthorizationFlow::verificationUrlChanged(const QUrl
    #      &verificationUrl)
    self.assertEmits(
        one.verificationUrlChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.verificationUrlChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_complete_verification_url_changed(self) -> None:
    """What 'completeVerificationUrlChanged' answers."""
    one, other = self.one, self.other
    #  void QOAuth2DeviceAuthorizationFlow::completeVerificationUrlChanged(
    #      const QUrl &completeVerificationUrl)
    self.assertEmits(
        one.completeVerificationUrlChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.completeVerificationUrlChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_polling_changed(self) -> None:
    """What 'pollingChanged' answers."""
    one, other = self.one, self.other
    #  void QOAuth2DeviceAuthorizationFlow::pollingChanged(bool polling)
    self.assertEmits(one.pollingChanged, (True,), (True,))
    self.assertEmits(other.pollingChanged, (False,), (False,))

  def test_user_code_expiration_at_changed(self) -> None:
    """What 'userCodeExpirationAtChanged' answers."""
    one, other = self.one, self.other
    #  void QOAuth2DeviceAuthorizationFlow::userCodeExpirationAtChanged(const
    #      QDateTime &expiration)
    self.assertEmits(
        one.userCodeExpirationAtChanged,
        (
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC)),),
        (
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC)),))
    self.assertEmits(
        other.userCodeExpirationAtChanged,
        (
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600)),),
        (
            QDateTime(
                QDate(1999, 12, 31),
                QTime(6, 5, 4, 3),
                QTimeZone.fromSecondsAheadOfUtc(3600)),))

class TestQOAuth2DeviceAuthorizationFlowOfQt(
    TestQOAuth2DeviceAuthorizationFlow):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
