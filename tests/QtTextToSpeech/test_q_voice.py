"""
TestQVoice asks each function of QVoice what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtTextToSpeech import QVoice

from tests.charon_test import CharonTest


class TestQVoice(CharonTest):
  """The functions of QVoice."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVoice()
    self.other = QVoice()

  def test_gender_name(self) -> None:
    """What 'genderName' answers."""
    #  QString QVoice::genderName(QVoice::Gender gender)
    self.assertAnswer(QVoice.genderName(QVoice.Gender.Female), 'Female')
    self.assertAnswer(
        QVoice.genderName(QVoice.Gender.Unknown), 'Unknown Gender')

  def test_age_name(self) -> None:
    """What 'ageName' answers."""
    #  QString QVoice::ageName(QVoice::Age age)
    self.assertAnswer(QVoice.ageName(QVoice.Age.Teenager), 'Teenager')
    self.assertAnswer(QVoice.ageName(QVoice.Age.Other), 'Other Age')

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QVoice::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_gender(self) -> None:
    """What 'gender' answers."""
    one, other = self.one, self.other
    #  Gender QVoice::gender() const
    self.assertAnswer(one.gender(), QVoice.Gender.Unknown)
    self.assertAnswer(other.gender(), QVoice.Gender.Unknown)

  def test_age(self) -> None:
    """What 'age' answers."""
    one, other = self.one, self.other
    #  Age QVoice::age() const
    self.assertAnswer(one.age(), QVoice.Age.Other)
    self.assertAnswer(other.age(), QVoice.Age.Other)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QVoice &lhs, const QVoice &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QVoice(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QVoice &lhs, const QVoice &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QVoice(), False)

  def test_made(self) -> None:
    """What a new QVoice answers."""
    one, other = self.one, self.other
    #  QVoice::QVoice()
    made = QVoice()
    #  QVoice::QVoice(const QVoice &other)
    made = QVoice(other)
    made = QVoice(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QVoice::swap(QVoice &other)
    one.swap(other)
    other.swap(one)
