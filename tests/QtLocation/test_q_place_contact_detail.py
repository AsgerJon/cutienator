"""
TestQPlaceContactDetail asks each function of QPlaceContactDetail what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceContactDetail

from tests.charon_test import CharonTest


class TestQPlaceContactDetail(CharonTest):
  """The functions of QPlaceContactDetail."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceContactDetail()
    self.other = QPlaceContactDetail()

  def test_label(self) -> None:
    """What 'label' answers."""
    one, other = self.one, self.other
    #  QString QPlaceContactDetail::label() const
    self.assertAnswer(one.label(), '')
    self.assertAnswer(other.label(), '')

  def test_value(self) -> None:
    """What 'value' answers."""
    one, other = self.one, self.other
    #  QString QPlaceContactDetail::value() const
    self.assertAnswer(one.value(), '')
    self.assertAnswer(other.value(), '')

  def test_set_label(self) -> None:
    """What 'setLabel' answers."""
    one, other = self.one, self.other
    #  void QPlaceContactDetail::setLabel(const QString &label)
    one.setLabel('Hello World')
    self.assertAnswer(one.label(), 'Hello World')
    other.setLabel('abcdefgh')
    self.assertAnswer(other.label(), 'abcdefgh')

  def test_set_value(self) -> None:
    """What 'setValue' answers."""
    one, other = self.one, self.other
    #  void QPlaceContactDetail::setValue(const QString &value)
    one.setValue('Hello World')
    self.assertAnswer(one.value(), 'Hello World')
    other.setValue('abcdefgh')
    self.assertAnswer(other.value(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPlaceContactDetail &lhs, const
    #      QPlaceContactDetail &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPlaceContactDetail(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPlaceContactDetail &lhs, const
    #      QPlaceContactDetail &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPlaceContactDetail(), False)

  def test_made(self) -> None:
    """What a new QPlaceContactDetail answers."""
    one, other = self.one, self.other
    #  QPlaceContactDetail::QPlaceContactDetail()
    made = QPlaceContactDetail()
    #  QPlaceContactDetail::QPlaceContactDetail(const QPlaceContactDetail
    #      &other)
    made = QPlaceContactDetail(other)
    made = QPlaceContactDetail(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPlaceContactDetail::swap(QPlaceContactDetail &other)
    one.swap(other)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QPlaceContactDetail::clear()
    one.clear()
    other.clear()
