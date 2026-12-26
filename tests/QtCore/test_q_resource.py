"""
TestQResource asks each function of QResource what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLocale, QResource

from tests.charon_test import CharonTest


class TestQResource(CharonTest):
  """The functions of QResource."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QResource()
    self.other = QResource()

  def test_file_name(self) -> None:
    """What 'fileName' answers."""
    one, other = self.one, self.other
    #  QString QResource::fileName() const
    self.assertAnswer(one.fileName(), '')
    self.assertAnswer(other.fileName(), '')

  def test_set_file_name(self) -> None:
    """What 'setFileName' answers."""
    one, other = self.one, self.other
    #  void QResource::setFileName(const QString &file)
    one.setFileName('Hello World')
    self.assertAnswer(one.fileName(), 'Hello World')
    other.setFileName('abcdefgh')
    self.assertAnswer(other.fileName(), 'abcdefgh')

  def test_set_locale(self) -> None:
    """What 'setLocale' answers."""
    one, other = self.one, self.other
    #  void QResource::setLocale(const QLocale &locale)
    one.setLocale(QLocale(QLocale.Language.German, QLocale.Country.Germany))
    self.assertAnswer(one.locale(), QLocale('de_DE'))
    other.setLocale(
        QLocale(QLocale.Language.English, QLocale.Country.UnitedStates))
    self.assertAnswer(other.locale(), QLocale('en_US'))

  def test_made(self) -> None:
    """What a new QResource answers."""
    #  QResource::QResource(const QString &file, const QLocale &locale)
    made = QResource(
        'Hello World',
        QLocale(QLocale.Language.German, QLocale.Country.Germany))
    self.assertAnswer(made.fileName(), 'Hello World')
    self.assertAnswer(made.locale(), QLocale('de_DE'))
    made = QResource(
        'abcdefgh',
        QLocale(QLocale.Language.English, QLocale.Country.UnitedStates))
    self.assertAnswer(made.fileName(), 'abcdefgh')
    self.assertAnswer(made.locale(), QLocale('en_US'))
    made = QResource()
    made = QResource('Hello World')
    self.assertAnswer(made.fileName(), 'Hello World')
