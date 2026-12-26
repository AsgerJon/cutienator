"""
TestQLowEnergyAdvertisingParameters asks each function of
QLowEnergyAdvertisingParameters what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtBluetooth import QLowEnergyAdvertisingParameters

from tests.charon_test import CharonTest


class TestQLowEnergyAdvertisingParameters(CharonTest):
  """The functions of QLowEnergyAdvertisingParameters."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLowEnergyAdvertisingParameters()
    self.other = QLowEnergyAdvertisingParameters()

  def test_mode(self) -> None:
    """What 'mode' answers."""
    one, other = self.one, self.other
    #  Mode QLowEnergyAdvertisingParameters::mode() const
    self.assertAnswer(
        one.mode(), QLowEnergyAdvertisingParameters.Mode.AdvInd)
    self.assertAnswer(
        other.mode(), QLowEnergyAdvertisingParameters.Mode.AdvInd)

  def test_white_list(self) -> None:
    """What 'whiteList' answers."""
    one, other = self.one, self.other
    #  QList<AddressInfo> QLowEnergyAdvertisingParameters::whiteList() const
    self.assertEqual(len(one.whiteList()), 0)
    self.assertEqual(len(other.whiteList()), 0)

  def test_filter_policy(self) -> None:
    """What 'filterPolicy' answers."""
    one, other = self.one, self.other
    #  FilterPolicy QLowEnergyAdvertisingParameters::filterPolicy() const
    self.assertAnswer(
        one.filterPolicy(),
        QLowEnergyAdvertisingParameters.FilterPolicy.IgnoreWhiteList)
    self.assertAnswer(
        other.filterPolicy(),
        QLowEnergyAdvertisingParameters.FilterPolicy.IgnoreWhiteList)

  def test_minimum_interval(self) -> None:
    """What 'minimumInterval' answers."""
    one, other = self.one, self.other
    #  int QLowEnergyAdvertisingParameters::minimumInterval() const
    self.assertAnswer(one.minimumInterval(), 1280)
    self.assertAnswer(other.minimumInterval(), 1280)

  def test_maximum_interval(self) -> None:
    """What 'maximumInterval' answers."""
    one, other = self.one, self.other
    #  int QLowEnergyAdvertisingParameters::maximumInterval() const
    self.assertAnswer(one.maximumInterval(), 1280)
    self.assertAnswer(other.maximumInterval(), 1280)

  def test_set_mode(self) -> None:
    """What 'setMode' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyAdvertisingParameters::setMode(Mode mode)
    one.setMode(QLowEnergyAdvertisingParameters.Mode.AdvScanInd)
    self.assertAnswer(
        one.mode(), QLowEnergyAdvertisingParameters.Mode.AdvScanInd)
    other.setMode(QLowEnergyAdvertisingParameters.Mode.AdvNonConnInd)
    self.assertAnswer(
        other.mode(), QLowEnergyAdvertisingParameters.Mode.AdvNonConnInd)

  def test_set_interval(self) -> None:
    """What 'setInterval' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyAdvertisingParameters::setInterval(quint16 minimum,
    #      quint16 maximum)
    one.setInterval(2, 3)
    self.assertAnswer(one.minimumInterval(), 2)
    self.assertAnswer(one.maximumInterval(), 3)
    other.setInterval(3, 5)
    self.assertAnswer(other.minimumInterval(), 3)
    self.assertAnswer(other.maximumInterval(), 5)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QLowEnergyAdvertisingParameters &a, const
    #      QLowEnergyAdvertisingParameters &b)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QLowEnergyAdvertisingParameters(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QLowEnergyAdvertisingParameters &a, const
    #      QLowEnergyAdvertisingParameters &b)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QLowEnergyAdvertisingParameters(), False)

  def test_made(self) -> None:
    """What a new QLowEnergyAdvertisingParameters answers."""
    one, other = self.one, self.other
    #  QLowEnergyAdvertisingParameters::QLowEnergyAdvertisingParameters()
    made = QLowEnergyAdvertisingParameters()
    #  QLowEnergyAdvertisingParameters::QLowEnergyAdvertisingParameters(const
    #      QLowEnergyAdvertisingParameters &other)
    made = QLowEnergyAdvertisingParameters(other)
    made = QLowEnergyAdvertisingParameters(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QLowEnergyAdvertisingParameters::swap(
    #      QLowEnergyAdvertisingParameters &other)
    one.swap(other)
    other.swap(one)
