"""
TestQLocationPermission asks each function of QLocationPermission what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLocationPermission

from tests.charon_test import CharonTest


class TestQLocationPermission(CharonTest):
  """The functions of QLocationPermission."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLocationPermission()
    self.other = QLocationPermission()

  def test_accuracy(self) -> None:
    """What 'accuracy' answers."""
    one, other = self.one, self.other
    #  Accuracy QLocationPermission::accuracy() const
    self.assertAnswer(
        one.accuracy(), QLocationPermission.Accuracy.Approximate)
    self.assertAnswer(
        other.accuracy(), QLocationPermission.Accuracy.Approximate)

  def test_availability(self) -> None:
    """What 'availability' answers."""
    one, other = self.one, self.other
    #  Availability QLocationPermission::availability() const
    self.assertAnswer(
        one.availability(), QLocationPermission.Availability.WhenInUse)
    self.assertAnswer(
        other.availability(), QLocationPermission.Availability.WhenInUse)

  def test_set_accuracy(self) -> None:
    """What 'setAccuracy' answers."""
    one, other = self.one, self.other
    #  void QLocationPermission::setAccuracy(Accuracy accuracy)
    one.setAccuracy(QLocationPermission.Accuracy.Precise)
    self.assertAnswer(one.accuracy(), QLocationPermission.Accuracy.Precise)
    other.setAccuracy(QLocationPermission.Accuracy.Precise)
    self.assertAnswer(other.accuracy(), QLocationPermission.Accuracy.Precise)

  def test_set_availability(self) -> None:
    """What 'setAvailability' answers."""
    one, other = self.one, self.other
    #  void QLocationPermission::setAvailability(Availability availability)
    one.setAvailability(QLocationPermission.Availability.Always)
    self.assertAnswer(
        one.availability(), QLocationPermission.Availability.Always)
    other.setAvailability(QLocationPermission.Availability.Always)
    self.assertAnswer(
        other.availability(), QLocationPermission.Availability.Always)

  def test_made(self) -> None:
    """What a new QLocationPermission answers."""
    one, other = self.one, self.other
    #  QLocationPermission::QLocationPermission()
    made = QLocationPermission()
    #  QLocationPermission::QLocationPermission(const QLocationPermission
    #      &other)
    made = QLocationPermission(other)
    made = QLocationPermission(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QLocationPermission::swap(QLocationPermission &other)
    one.swap(other)
    other.swap(one)
