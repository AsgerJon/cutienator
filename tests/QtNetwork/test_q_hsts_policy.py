"""
TestQHstsPolicy asks each function of QHstsPolicy what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDate, QDateTime, QTime, QTimeZone, QUrl
from cutienator.QtNetwork import QHstsPolicy

from tests.charon_test import CharonTest


class TestQHstsPolicy(CharonTest):
  """The functions of QHstsPolicy."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHstsPolicy(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)),
        QHstsPolicy.PolicyFlags.IncludeSubDomains,
        'Hello World',
        QUrl.ParsingMode.StrictMode)
    self.other = QHstsPolicy()

  def test_host(self) -> None:
    """What 'host' answers."""
    one, other = self.one, self.other
    #  QString QHstsPolicy::host(QUrl::ComponentFormattingOptions options)
    #      const
    self.assertAnswer(
        one.host(QUrl.ComponentFormattingOptions.EncodeSpaces), '')
    self.assertAnswer(
        other.host(QUrl.ComponentFormattingOptions.FullyDecoded), '')
    self.assertAnswer(one.host(), '')

  def test_expiry(self) -> None:
    """What 'expiry' answers."""
    one, other = self.one, self.other
    #  QDateTime QHstsPolicy::expiry() const
    self.assertAnswer(
        one.expiry(),
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    self.assertAnswer(other.expiry(), QDateTime())

  def test_includes_sub_domains(self) -> None:
    """What 'includesSubDomains' answers."""
    one, other = self.one, self.other
    #  bool QHstsPolicy::includesSubDomains() const
    self.assertAnswer(one.includesSubDomains(), True)
    self.assertAnswer(other.includesSubDomains(), False)

  def test_is_expired(self) -> None:
    """What 'isExpired' answers."""
    one, other = self.one, self.other
    #  bool QHstsPolicy::isExpired() const
    self.assertAnswer(one.isExpired(), True)
    self.assertAnswer(other.isExpired(), True)

  def test_set_host(self) -> None:
    """What 'setHost' answers."""
    one, other = self.one, self.other
    #  void QHstsPolicy::setHost(const QString &host, QUrl::ParsingMode mode)
    one.setHost('Hello World', QUrl.ParsingMode.StrictMode)
    other.setHost('abcdefgh', QUrl.ParsingMode.DecodedMode)
    one.setHost('Hello World')

  def test_set_expiry(self) -> None:
    """What 'setExpiry' answers."""
    one, other = self.one, self.other
    #  void QHstsPolicy::setExpiry(const QDateTime &expiry)
    one.setExpiry(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)))
    other.setExpiry(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    self.assertAnswer(
        other.expiry(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))

  def test_set_includes_sub_domains(self) -> None:
    """What 'setIncludesSubDomains' answers."""
    one, other = self.one, self.other
    #  void QHstsPolicy::setIncludesSubDomains(bool include)
    one.setIncludesSubDomains(True)
    other.setIncludesSubDomains(False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QHstsPolicy &lhs, const QHstsPolicy &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QHstsPolicy(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC)),
            QHstsPolicy.PolicyFlags.IncludeSubDomains,
            'Hello World',
            QUrl.ParsingMode.StrictMode),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QHstsPolicy &lhs, const QHstsPolicy &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QHstsPolicy(
            QDateTime(
                QDate(2024, 2, 29),
                QTime(13, 45, 30, 250),
                QTimeZone(QTimeZone.Initialization.UTC)),
            QHstsPolicy.PolicyFlags.IncludeSubDomains,
            'Hello World',
            QUrl.ParsingMode.StrictMode),
        True)

  def test_made(self) -> None:
    """What a new QHstsPolicy answers."""
    one, other = self.one, self.other
    #  QHstsPolicy::QHstsPolicy()
    made = QHstsPolicy()
    self.assertAnswer(made.expiry(), QDateTime())
    self.assertAnswer(made.includesSubDomains(), False)
    #  QHstsPolicy::QHstsPolicy(const QDateTime &expiry, PolicyFlags flags,
    #      const QString &host, QUrl::ParsingMode mode)
    made = QHstsPolicy(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)),
        QHstsPolicy.PolicyFlags.IncludeSubDomains,
        'Hello World',
        QUrl.ParsingMode.StrictMode)
    made = QHstsPolicy(
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)),
        QHstsPolicy.PolicyFlags.IncludeSubDomains,
        'abcdefgh',
        QUrl.ParsingMode.DecodedMode)
    self.assertAnswer(
        made.expiry(),
        QDateTime(
            QDate(1999, 12, 31),
            QTime(6, 5, 4, 3),
            QTimeZone.fromSecondsAheadOfUtc(3600)))
    made = QHstsPolicy(
        QDateTime(
            QDate(2024, 2, 29),
            QTime(13, 45, 30, 250),
            QTimeZone(QTimeZone.Initialization.UTC)),
        QHstsPolicy.PolicyFlags.IncludeSubDomains,
        'Hello World')
    #  QHstsPolicy::QHstsPolicy(const QHstsPolicy &rhs)
    made = QHstsPolicy(other)
    self.assertAnswer(made.expiry(), QDateTime())
    self.assertAnswer(made.includesSubDomains(), False)
    made = QHstsPolicy(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QHstsPolicy::swap(QHstsPolicy &other)
    one.swap(other)
    self.assertAnswer(one.expiry(), QDateTime())
    self.assertAnswer(one.includesSubDomains(), False)
    other.swap(one)
