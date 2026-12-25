"""
TestQSslEllipticCurve asks each function of QSslEllipticCurve what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QSslEllipticCurve

from tests.charon_test import CharonTest


class TestQSslEllipticCurve(CharonTest):
  """The functions of QSslEllipticCurve."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSslEllipticCurve()
    self.other = QSslEllipticCurve()

  def test_from_short_name(self) -> None:
    """What 'fromShortName' answers."""
    #  QSslEllipticCurve QSslEllipticCurve::fromShortName(const QString
    #      &name)
    given = QSslEllipticCurve.fromShortName('Hello World')
    self.assertIs(type(given), QSslEllipticCurve)
    given = QSslEllipticCurve.fromShortName('abcdefgh')
    self.assertIs(type(given), QSslEllipticCurve)

  def test_from_long_name(self) -> None:
    """What 'fromLongName' answers."""
    #  QSslEllipticCurve QSslEllipticCurve::fromLongName(const QString &name)
    given = QSslEllipticCurve.fromLongName('Hello World')
    self.assertIs(type(given), QSslEllipticCurve)
    given = QSslEllipticCurve.fromLongName('abcdefgh')
    self.assertIs(type(given), QSslEllipticCurve)

  def test_short_name(self) -> None:
    """What 'shortName' answers."""
    one, other = self.one, self.other
    #  QString QSslEllipticCurve::shortName() const
    self.assertAnswer(one.shortName(), '')
    self.assertAnswer(other.shortName(), '')

  def test_long_name(self) -> None:
    """What 'longName' answers."""
    one, other = self.one, self.other
    #  QString QSslEllipticCurve::longName() const
    self.assertAnswer(one.longName(), '')
    self.assertAnswer(other.longName(), '')

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QSslEllipticCurve::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_is_tls_named_curve(self) -> None:
    """What 'isTlsNamedCurve' answers."""
    one, other = self.one, self.other
    #  bool QSslEllipticCurve::isTlsNamedCurve() const
    self.assertAnswer(one.isTlsNamedCurve(), False)
    self.assertAnswer(other.isTlsNamedCurve(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(QSslEllipticCurve lhs, QSslEllipticCurve rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QSslEllipticCurve(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(QSslEllipticCurve lhs, QSslEllipticCurve rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QSslEllipticCurve(), False)

  def test_made(self) -> None:
    """What a new QSslEllipticCurve answers."""
    one, other = self.one, self.other
    #  QSslEllipticCurve::QSslEllipticCurve()
    made = QSslEllipticCurve()
    #  QSslEllipticCurve::QSslEllipticCurve(const QSslEllipticCurve &other)
    made = QSslEllipticCurve(other)
    made = QSslEllipticCurve(one)
