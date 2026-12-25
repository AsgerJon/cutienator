"""
TestQPlaceResult asks each function of QPlaceResult what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlace, QPlaceResult, QPlaceSearchResult

from tests.charon_test import CharonTest


class TestQPlaceResult(CharonTest):
  """The functions of QPlaceResult."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceResult()
    self.other = QPlaceResult()

  def test_distance(self) -> None:
    """What 'distance' answers."""
    one, other = self.one, self.other
    #  qreal QPlaceResult::distance() const
    self.assertAnswer(one.distance(), float('nan'))
    self.assertAnswer(other.distance(), float('nan'))

  def test_place(self) -> None:
    """What 'place' answers."""
    one, other = self.one, self.other
    #  QPlace QPlaceResult::place() const
    given = one.place()
    self.assertIs(type(given), QPlace)
    given = other.place()
    self.assertIs(type(given), QPlace)

  def test_is_sponsored(self) -> None:
    """What 'isSponsored' answers."""
    one, other = self.one, self.other
    #  bool QPlaceResult::isSponsored() const
    self.assertAnswer(one.isSponsored(), False)
    self.assertAnswer(other.isSponsored(), False)

  def test_set_distance(self) -> None:
    """What 'setDistance' answers."""
    one, other = self.one, self.other
    #  void QPlaceResult::setDistance(qreal distance)
    one.setDistance(1.5)
    self.assertAnswer(one.distance(), 1.5)
    other.setDistance(0.25)
    self.assertAnswer(other.distance(), 0.25)

  def test_set_place(self) -> None:
    """What 'setPlace' answers."""
    one, other = self.one, self.other
    #  void QPlaceResult::setPlace(const QPlace &place)
    one.setPlace(QPlace())
    other.setPlace(QPlace())

  def test_set_sponsored(self) -> None:
    """What 'setSponsored' answers."""
    one, other = self.one, self.other
    #  void QPlaceResult::setSponsored(bool sponsored)
    one.setSponsored(True)
    self.assertAnswer(one.isSponsored(), True)
    other.setSponsored(False)

  def test_made(self) -> None:
    """What a new QPlaceResult answers."""
    one, other = self.one, self.other
    #  QPlaceResult::QPlaceResult()
    made = QPlaceResult()
    #  QPlaceResult::QPlaceResult(const QPlaceResult &other)
    made = QPlaceResult(other)
    made = QPlaceResult(one)
    #  QPlaceResult::QPlaceResult(const QPlaceSearchResult &other)
    made = QPlaceResult(QPlaceSearchResult())
    made = QPlaceResult(QPlaceSearchResult())
