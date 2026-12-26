"""
TestQCollator asks each function of QCollator what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCollator, QCollatorSortKey, QLocale, Qt

from tests.charon_test import CharonTest


class TestQCollator(CharonTest):
  """The functions of QCollator."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCollator(
        QLocale(QLocale.Language.German, QLocale.Country.Germany))
    self.other = QCollator()

  def test_default_compare(self) -> None:
    """What 'defaultCompare' answers."""
    #  int QCollator::defaultCompare(QStringView s1, QStringView s2)
    self.assertAnswer(
        self.sign(QCollator.defaultCompare('abcdefgh', 'x=1; y=2')), -1)

  def test_default_sort_key(self) -> None:
    """What 'defaultSortKey' answers."""
    #  QCollatorSortKey QCollator::defaultSortKey(QStringView key)
    given = QCollator.defaultSortKey('Hello World')
    self.assertIs(type(given), QCollatorSortKey)
    given = QCollator.defaultSortKey('abcdefgh')
    self.assertIs(type(given), QCollatorSortKey)

  def test_case_sensitivity(self) -> None:
    """What 'caseSensitivity' answers."""
    one, other = self.one, self.other
    #  Qt::CaseSensitivity QCollator::caseSensitivity() const
    self.assertAnswer(
        one.caseSensitivity(), Qt.CaseSensitivity.CaseSensitive)
    self.assertAnswer(
        other.caseSensitivity(), Qt.CaseSensitivity.CaseSensitive)

  def test_numeric_mode(self) -> None:
    """What 'numericMode' answers."""
    one, other = self.one, self.other
    #  bool QCollator::numericMode() const
    self.assertAnswer(one.numericMode(), False)
    self.assertAnswer(other.numericMode(), False)

  def test_ignore_punctuation(self) -> None:
    """What 'ignorePunctuation' answers."""
    one, other = self.one, self.other
    #  bool QCollator::ignorePunctuation() const
    self.assertAnswer(one.ignorePunctuation(), False)
    self.assertAnswer(other.ignorePunctuation(), False)

  def test_compare(self) -> None:
    """What 'compare' answers."""
    one, other = self.one, self.other
    #  int QCollator::compare(const QString &s1, const QString &s2) const
    self.assertAnswer(self.sign(one.compare('Hello World', 'abcdefgh')), 1)
    self.assertAnswer(self.sign(other.compare('abcdefgh', 'x=1; y=2')), -1)

  def test_sort_key(self) -> None:
    """What 'sortKey' answers."""
    one, other = self.one, self.other
    #  QCollatorSortKey QCollator::sortKey(const QString &string) const
    given = one.sortKey('Hello World')
    self.assertIs(type(given), QCollatorSortKey)
    given = other.sortKey('abcdefgh')
    self.assertIs(type(given), QCollatorSortKey)

  def test_set_locale(self) -> None:
    """What 'setLocale' answers."""
    one, other = self.one, self.other
    #  void QCollator::setLocale(const QLocale &locale)
    one.setLocale(QLocale(QLocale.Language.German, QLocale.Country.Germany))
    other.setLocale(
        QLocale(QLocale.Language.English, QLocale.Country.UnitedStates))
    self.assertAnswer(other.locale(), QLocale('en_US'))

  def test_set_case_sensitivity(self) -> None:
    """What 'setCaseSensitivity' answers."""
    one, other = self.one, self.other
    #  void QCollator::setCaseSensitivity(Qt::CaseSensitivity cs)
    one.setCaseSensitivity(Qt.CaseSensitivity.CaseSensitive)
    other.setCaseSensitivity(Qt.CaseSensitivity.CaseSensitive)

  def test_set_numeric_mode(self) -> None:
    """What 'setNumericMode' answers."""
    one, other = self.one, self.other
    #  void QCollator::setNumericMode(bool on)
    one.setNumericMode(True)
    self.assertAnswer(one.numericMode(), True)
    other.setNumericMode(False)

  def test_set_ignore_punctuation(self) -> None:
    """What 'setIgnorePunctuation' answers."""
    one, other = self.one, self.other
    #  void QCollator::setIgnorePunctuation(bool on)
    one.setIgnorePunctuation(True)
    self.assertAnswer(one.ignorePunctuation(), True)
    other.setIgnorePunctuation(False)

  def test_call(self) -> None:
    """What 'operator()' answers."""
    one, other = self.one, self.other
    #  bool QCollator::operator()(const QString &s1, const QString &s2) const
    self.assertAnswer(one('Hello World', 'abcdefgh'), False)
    self.assertAnswer(other('abcdefgh', 'x=1; y=2'), True)
    self.assertAnswer(one('x=1; y=2', 'Hello World'), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QCollator &lhs, const QCollator &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QCollator(
            QLocale(QLocale.Language.German, QLocale.Country.Germany)),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QCollator &lhs, const QCollator &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QCollator(
            QLocale(QLocale.Language.German, QLocale.Country.Germany)),
        True)

  def test_made(self) -> None:
    """What a new QCollator answers."""
    one, other = self.one, self.other
    #  QCollator::QCollator()
    made = QCollator()
    #  QCollator::QCollator(const QLocale &locale)
    made = QCollator(
        QLocale(QLocale.Language.German, QLocale.Country.Germany))
    made = QCollator(
        QLocale(QLocale.Language.English, QLocale.Country.UnitedStates))
    self.assertAnswer(made.locale(), QLocale('en_US'))
    #  QCollator::QCollator(const QCollator &a0)
    made = QCollator(other)
    made = QCollator(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCollator::swap(QCollator &other)
    one.swap(other)
    other.swap(one)
