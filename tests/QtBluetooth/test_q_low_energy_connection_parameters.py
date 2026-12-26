"""
TestQLowEnergyConnectionParameters asks each function of
QLowEnergyConnectionParameters what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtBluetooth import QLowEnergyConnectionParameters

from tests.charon_test import CharonTest


class TestQLowEnergyConnectionParameters(CharonTest):
  """The functions of QLowEnergyConnectionParameters."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLowEnergyConnectionParameters()
    self.other = QLowEnergyConnectionParameters()

  def test_minimum_interval(self) -> None:
    """What 'minimumInterval' answers."""
    one, other = self.one, self.other
    #  double QLowEnergyConnectionParameters::minimumInterval() const
    self.assertAnswer(one.minimumInterval(), 7.5)
    self.assertAnswer(other.minimumInterval(), 7.5)

  def test_maximum_interval(self) -> None:
    """What 'maximumInterval' answers."""
    one, other = self.one, self.other
    #  double QLowEnergyConnectionParameters::maximumInterval() const
    self.assertAnswer(one.maximumInterval(), 4000.0)
    self.assertAnswer(other.maximumInterval(), 4000.0)

  def test_latency(self) -> None:
    """What 'latency' answers."""
    one, other = self.one, self.other
    #  int QLowEnergyConnectionParameters::latency() const
    self.assertAnswer(one.latency(), 0)
    self.assertAnswer(other.latency(), 0)

  def test_supervision_timeout(self) -> None:
    """What 'supervisionTimeout' answers."""
    one, other = self.one, self.other
    #  int QLowEnergyConnectionParameters::supervisionTimeout() const
    self.assertAnswer(one.supervisionTimeout(), 32000)
    self.assertAnswer(other.supervisionTimeout(), 32000)

  def test_set_interval_range(self) -> None:
    """What 'setIntervalRange' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyConnectionParameters::setIntervalRange(double minimum,
    #      double maximum)
    one.setIntervalRange(1.5, 0.25)
    self.assertAnswer(one.minimumInterval(), 1.5)
    self.assertAnswer(one.maximumInterval(), 1.5)
    other.setIntervalRange(0.25, 3.0)
    self.assertAnswer(other.minimumInterval(), 0.25)
    self.assertAnswer(other.maximumInterval(), 3.0)

  def test_set_latency(self) -> None:
    """What 'setLatency' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyConnectionParameters::setLatency(int latency)
    one.setLatency(2)
    self.assertAnswer(one.latency(), 2)
    other.setLatency(3)
    self.assertAnswer(other.latency(), 3)

  def test_set_supervision_timeout(self) -> None:
    """What 'setSupervisionTimeout' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyConnectionParameters::setSupervisionTimeout(int
    #      timeout)
    one.setSupervisionTimeout(2)
    self.assertAnswer(one.supervisionTimeout(), 2)
    other.setSupervisionTimeout(3)
    self.assertAnswer(other.supervisionTimeout(), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QLowEnergyConnectionParameters &a, const
    #      QLowEnergyConnectionParameters &b)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QLowEnergyConnectionParameters(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QLowEnergyConnectionParameters &a, const
    #      QLowEnergyConnectionParameters &b)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QLowEnergyConnectionParameters(), False)

  def test_made(self) -> None:
    """What a new QLowEnergyConnectionParameters answers."""
    one, other = self.one, self.other
    #  QLowEnergyConnectionParameters::QLowEnergyConnectionParameters()
    made = QLowEnergyConnectionParameters()
    #  QLowEnergyConnectionParameters::QLowEnergyConnectionParameters(const
    #      QLowEnergyConnectionParameters &other)
    made = QLowEnergyConnectionParameters(other)
    made = QLowEnergyConnectionParameters(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyConnectionParameters::swap(
    #      QLowEnergyConnectionParameters &other)
    one.swap(other)
    other.swap(one)
