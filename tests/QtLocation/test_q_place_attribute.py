"""
TestQPlaceAttribute asks each function of QPlaceAttribute what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlaceAttribute

from tests.charon_test import CharonTest


class TestQPlaceAttribute(CharonTest):
  """The functions of QPlaceAttribute."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceAttribute()
    self.other = QPlaceAttribute()

  def test_label(self) -> None:
    """What 'label' answers."""
    one, other = self.one, self.other
    #  QString QPlaceAttribute::label() const
    self.assertAnswer(one.label(), '')
    self.assertAnswer(other.label(), '')

  def test_text(self) -> None:
    """What 'text' answers."""
    one, other = self.one, self.other
    #  QString QPlaceAttribute::text() const
    self.assertAnswer(one.text(), '')
    self.assertAnswer(other.text(), '')

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QPlaceAttribute::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_set_label(self) -> None:
    """What 'setLabel' answers."""
    one, other = self.one, self.other
    #  void QPlaceAttribute::setLabel(const QString &label)
    one.setLabel('Hello World')
    self.assertAnswer(one.label(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setLabel('abcdefgh')
    self.assertAnswer(other.label(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_set_text(self) -> None:
    """What 'setText' answers."""
    one, other = self.one, self.other
    #  void QPlaceAttribute::setText(const QString &text)
    one.setText('Hello World')
    self.assertAnswer(one.text(), 'Hello World')
    self.assertAnswer(one.isEmpty(), False)
    other.setText('abcdefgh')
    self.assertAnswer(other.text(), 'abcdefgh')
    self.assertAnswer(other.isEmpty(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPlaceAttribute &lhs, const QPlaceAttribute
    #      &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPlaceAttribute(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPlaceAttribute &lhs, const QPlaceAttribute
    #      &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPlaceAttribute(), False)

  def test_made(self) -> None:
    """What a new QPlaceAttribute answers."""
    one, other = self.one, self.other
    #  QPlaceAttribute::QPlaceAttribute()
    made = QPlaceAttribute()
    #  QPlaceAttribute::QPlaceAttribute(const QPlaceAttribute &other)
    made = QPlaceAttribute(other)
    made = QPlaceAttribute(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPlaceAttribute::swap(QPlaceAttribute &other)
    one.swap(other)
    other.swap(one)
