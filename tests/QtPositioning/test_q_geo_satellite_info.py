"""
TestQGeoSatelliteInfo asks each function of QGeoSatelliteInfo what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtPositioning import QGeoSatelliteInfo

from tests.charon_test import CharonTest


class TestQGeoSatelliteInfo(CharonTest):
  """The functions of QGeoSatelliteInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGeoSatelliteInfo()
    self.other = QGeoSatelliteInfo()

  def test_satellite_system(self) -> None:
    """What 'satelliteSystem' answers."""
    one, other = self.one, self.other
    #  SatelliteSystem QGeoSatelliteInfo::satelliteSystem() const
    self.assertAnswer(
        one.satelliteSystem(), QGeoSatelliteInfo.SatelliteSystem.Undefined)
    self.assertAnswer(
        other.satelliteSystem(), QGeoSatelliteInfo.SatelliteSystem.Undefined)

  def test_satellite_identifier(self) -> None:
    """What 'satelliteIdentifier' answers."""
    one, other = self.one, self.other
    #  int QGeoSatelliteInfo::satelliteIdentifier() const
    self.assertAnswer(one.satelliteIdentifier(), -1)
    self.assertAnswer(other.satelliteIdentifier(), -1)

  def test_signal_strength(self) -> None:
    """What 'signalStrength' answers."""
    one, other = self.one, self.other
    #  int QGeoSatelliteInfo::signalStrength() const
    self.assertAnswer(one.signalStrength(), -1)
    self.assertAnswer(other.signalStrength(), -1)

  def test_attribute(self) -> None:
    """What 'attribute' answers."""
    one, other = self.one, self.other
    #  qreal QGeoSatelliteInfo::attribute(Attribute attribute) const
    self.assertAnswer(
        one.attribute(QGeoSatelliteInfo.Attribute.Azimuth), -1.0)
    self.assertAnswer(
        other.attribute(QGeoSatelliteInfo.Attribute.Azimuth), -1.0)

  def test_has_attribute(self) -> None:
    """What 'hasAttribute' answers."""
    one, other = self.one, self.other
    #  bool QGeoSatelliteInfo::hasAttribute(Attribute attribute) const
    self.assertAnswer(
        one.hasAttribute(QGeoSatelliteInfo.Attribute.Azimuth), False)
    self.assertAnswer(
        other.hasAttribute(QGeoSatelliteInfo.Attribute.Azimuth), False)
    self.assertAnswer(
        one.hasAttribute(QGeoSatelliteInfo.Attribute.Azimuth), False)
    self.assertAnswer(
        other.hasAttribute(QGeoSatelliteInfo.Attribute.Azimuth), False)

  def test_set_satellite_system(self) -> None:
    """What 'setSatelliteSystem' answers."""
    one, other = self.one, self.other
    #  void QGeoSatelliteInfo::setSatelliteSystem(SatelliteSystem system)
    one.setSatelliteSystem(QGeoSatelliteInfo.SatelliteSystem.GPS)
    self.assertAnswer(
        one.satelliteSystem(), QGeoSatelliteInfo.SatelliteSystem.GPS)
    other.setSatelliteSystem(QGeoSatelliteInfo.SatelliteSystem.CustomType)
    self.assertAnswer(
        other.satelliteSystem(),
        QGeoSatelliteInfo.SatelliteSystem.CustomType)

  def test_set_satellite_identifier(self) -> None:
    """What 'setSatelliteIdentifier' answers."""
    one, other = self.one, self.other
    #  void QGeoSatelliteInfo::setSatelliteIdentifier(int satId)
    one.setSatelliteIdentifier(2)
    self.assertAnswer(one.satelliteIdentifier(), 2)
    other.setSatelliteIdentifier(3)
    self.assertAnswer(other.satelliteIdentifier(), 3)

  def test_set_signal_strength(self) -> None:
    """What 'setSignalStrength' answers."""
    one, other = self.one, self.other
    #  void QGeoSatelliteInfo::setSignalStrength(int signalStrength)
    one.setSignalStrength(2)
    self.assertAnswer(one.signalStrength(), 2)
    other.setSignalStrength(3)
    self.assertAnswer(other.signalStrength(), 3)

  def test_set_attribute(self) -> None:
    """What 'setAttribute' answers."""
    one, other = self.one, self.other
    #  void QGeoSatelliteInfo::setAttribute(Attribute attribute, qreal value)
    one.setAttribute(QGeoSatelliteInfo.Attribute.Azimuth, 1.5)
    other.setAttribute(QGeoSatelliteInfo.Attribute.Azimuth, 0.25)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QGeoSatelliteInfo &lhs, const QGeoSatelliteInfo
    #      &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QGeoSatelliteInfo(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QGeoSatelliteInfo &lhs, const QGeoSatelliteInfo
    #      &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QGeoSatelliteInfo(), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug dbg, const QGeoSatelliteInfo &info)
    self.assertAnswer(
        self.debugged(one),
        'QGeoSatelliteInfo(system=QGeoSatelliteInfo::Undefined, satId=-1, s'
        'ignal-strength=-1) ')
    self.assertAnswer(
        self.debugged(other),
        'QGeoSatelliteInfo(system=QGeoSatelliteInfo::Undefined, satId=-1, s'
        'ignal-strength=-1) ')
    #  QDataStream &operator<<(QDataStream &stream, const QGeoSatelliteInfo
    #      &info)
    self.assertAnswer(
        self.written(one),
        QByteArray(
            b'\xff\xff\xff\xff\x00\x00\x00\x00\xff\xff\xff\xff\x00\x00\x00'
            b'\x00'))
    self.assertAnswer(
        self.written(other),
        QByteArray(
            b'\xff\xff\xff\xff\x00\x00\x00\x00\xff\xff\xff\xff\x00\x00\x00'
            b'\x00'))

  def test_made(self) -> None:
    """What a new QGeoSatelliteInfo answers."""
    one, other = self.one, self.other
    #  QGeoSatelliteInfo::QGeoSatelliteInfo()
    made = QGeoSatelliteInfo()
    #  QGeoSatelliteInfo::QGeoSatelliteInfo(const QGeoSatelliteInfo &other)
    made = QGeoSatelliteInfo(other)
    made = QGeoSatelliteInfo(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QGeoSatelliteInfo::swap(QGeoSatelliteInfo &other)
    one.swap(other)
    other.swap(one)

  def test_remove_attribute(self) -> None:
    """What 'removeAttribute' answers."""
    one, other = self.one, self.other
    #  void QGeoSatelliteInfo::removeAttribute(Attribute attribute)
    one.removeAttribute(QGeoSatelliteInfo.Attribute.Azimuth)
    other.removeAttribute(QGeoSatelliteInfo.Attribute.Azimuth)

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QGeoSatelliteInfo::detach()
    one.detach()
    other.detach()
