"""
TestQPlaceMatchRequest asks each function of QPlaceMatchRequest what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QMap, QVariant
from cutienator.QtGui import QGuiApplication
from cutienator.QtLocation import QPlace, QPlaceMatchRequest
from cutienator.QtLocation import QPlaceSearchResult

from tests.charon_test import CharonTest


class TestQPlaceMatchRequest(CharonTest):
  """The functions of QPlaceMatchRequest."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaceMatchRequest()
    self.other = QPlaceMatchRequest()

  def test_places(self) -> None:
    """What 'places' answers."""
    one, other = self.one, self.other
    #  QList<QPlace> QPlaceMatchRequest::places() const
    self.assertEqual(len(one.places()), 0)
    self.assertEqual(len(other.places()), 0)

  def test_parameters(self) -> None:
    """What 'parameters' answers."""
    one, other = self.one, self.other
    #  QVariantMap QPlaceMatchRequest::parameters() const
    self.assertAnswer(one.parameters(), QMap[str, QVariant]({}))
    self.assertAnswer(other.parameters(), QMap[str, QVariant]({}))

  def test_set_places(self) -> None:
    """What 'setPlaces' answers."""
    one, other = self.one, self.other
    #  void QPlaceMatchRequest::setPlaces(const QList<QPlace> &places)
    one.setPlaces(
        QList[QPlace](
            [
                QPlace(),
                QPlace(),
                QPlace(),
                QPlace(),
                QPlace(),
                QPlace(),
                QPlace(),
                QPlace()]))
    self.assertEqual(len(one.places()), 8)
    other.setPlaces(
        QList[QPlace](
            [
                QPlace(),
                QPlace(),
                QPlace(),
                QPlace(),
                QPlace(),
                QPlace(),
                QPlace(),
                QPlace()]))
    self.assertEqual(len(other.places()), 8)

  def test_set_results(self) -> None:
    """What 'setResults' answers."""
    one, other = self.one, self.other
    #  void QPlaceMatchRequest::setResults(const QList<QPlaceSearchResult>
    #      &results)
    one.setResults(
        QList[QPlaceSearchResult](
            [
                QPlaceSearchResult(),
                QPlaceSearchResult(),
                QPlaceSearchResult()]))
    other.setResults(
        QList[QPlaceSearchResult](
            [
                QPlaceSearchResult(),
                QPlaceSearchResult(),
                QPlaceSearchResult()]))

  def test_set_parameters(self) -> None:
    """What 'setParameters' answers."""
    one, other = self.one, self.other
    #  void QPlaceMatchRequest::setParameters(const QVariantMap &parameters)
    one.setParameters(
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    self.assertAnswer(
        one.parameters(),
        QMap[str, QVariant](
            {'Hello World': QVariant(5), 'abcdefgh': QVariant('12')}))
    other.setParameters(
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))
    self.assertAnswer(
        other.parameters(),
        QMap[str, QVariant](
            {'Hello World': QVariant('12'), 'abcdefgh': QVariant(2.5)}))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPlaceMatchRequest &lhs, const
    #      QPlaceMatchRequest &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPlaceMatchRequest(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPlaceMatchRequest &lhs, const
    #      QPlaceMatchRequest &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPlaceMatchRequest(), False)

  def test_made(self) -> None:
    """What a new QPlaceMatchRequest answers."""
    one, other = self.one, self.other
    #  QPlaceMatchRequest::QPlaceMatchRequest()
    made = QPlaceMatchRequest()
    #  QPlaceMatchRequest::QPlaceMatchRequest(const QPlaceMatchRequest
    #      &other)
    made = QPlaceMatchRequest(other)
    made = QPlaceMatchRequest(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPlaceMatchRequest::swap(QPlaceMatchRequest &other)
    one.swap(other)
    other.swap(one)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QPlaceMatchRequest::clear()
    one.clear()
    other.clear()
