"""
TestQOperatingSystemVersion asks each function of QOperatingSystemVersion
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QOperatingSystemVersion
from cutienator.QtCore import QOperatingSystemVersionBase, QVersionNumber

from tests.charon_test import CharonTest


class TestQOperatingSystemVersion(CharonTest):
  """The functions of QOperatingSystemVersion."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOperatingSystemVersion(
        QOperatingSystemVersion.OSType.MacOS, 14, 2, 1)
    self.other = QOperatingSystemVersion(
        QOperatingSystemVersion.OSType.Windows, 10, 0, 19041)

  def test_current(self) -> None:
    """What 'current' answers."""
    #  QOperatingSystemVersion QOperatingSystemVersion::current()
    given = QOperatingSystemVersion.current()
    self.assertIs(type(given), QOperatingSystemVersion)
    self.assertAnswer(given.version(), QVersionNumber([-1, -1, -1]))
    self.assertAnswer(given.majorVersion(), -1)
    self.assertAnswer(given.minorVersion(), -1)
    self.assertAnswer(given.microVersion(), -1)
    self.assertAnswer(given.segmentCount(), 0)

  def test_current_type(self) -> None:
    """What 'currentType' answers."""
    #  OSType QOperatingSystemVersion::currentType()
    self.assertAnswer(
        QOperatingSystemVersion.currentType(),
        QOperatingSystemVersion.OSType.Unknown)

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  OSType QOperatingSystemVersion::type() const
    self.assertAnswer(one.type(), QOperatingSystemVersion.OSType.MacOS)
    self.assertAnswer(other.type(), QOperatingSystemVersion.OSType.Windows)

  def test_made(self) -> None:
    """What a new QOperatingSystemVersion answers."""
    one, other = self.one, self.other
    #  QOperatingSystemVersion::QOperatingSystemVersion(const
    #      QOperatingSystemVersion &other)
    made = QOperatingSystemVersion(other)
    self.assertAnswer(made.type(), QOperatingSystemVersion.OSType.Windows)
    self.assertAnswer(made.version(), QVersionNumber([10, 0, 19041]))
    self.assertAnswer(made.majorVersion(), 10)
    self.assertAnswer(made.minorVersion(), 0)
    self.assertAnswer(made.microVersion(), 19041)
    made = QOperatingSystemVersion(one)
    #  QOperatingSystemVersion::QOperatingSystemVersion(const
    #      QOperatingSystemVersionBase &osversion)
    made = QOperatingSystemVersion(
        QOperatingSystemVersionBase(
            QOperatingSystemVersionBase.OSType.Windows, 2, 3, 5))
    self.assertAnswer(made.type(), QOperatingSystemVersion.OSType.Windows)
    self.assertAnswer(made.version(), QVersionNumber([2, 3, 5]))
    self.assertAnswer(made.majorVersion(), 2)
    self.assertAnswer(made.minorVersion(), 3)
    self.assertAnswer(made.microVersion(), 5)
    made = QOperatingSystemVersion(QOperatingSystemVersionBase())
    self.assertAnswer(made.type(), QOperatingSystemVersion.OSType.Unknown)
    self.assertAnswer(made.version(), QVersionNumber([0, 0, 0]))
    self.assertAnswer(made.majorVersion(), 0)
    self.assertAnswer(made.minorVersion(), 0)
    self.assertAnswer(made.microVersion(), 0)
    #  QOperatingSystemVersion::QOperatingSystemVersion(OSType osType, int
    #      vmajor, int vminor, int vmicro)
    made = QOperatingSystemVersion(
        QOperatingSystemVersion.OSType.Windows, 2, 3, 5)
    self.assertAnswer(made.type(), QOperatingSystemVersion.OSType.Windows)
    self.assertAnswer(made.version(), QVersionNumber([2, 3, 5]))
    self.assertAnswer(made.majorVersion(), 2)
    self.assertAnswer(made.minorVersion(), 3)
    self.assertAnswer(made.microVersion(), 5)
    made = QOperatingSystemVersion(
        QOperatingSystemVersion.OSType.HarmonyOS, 3, 5, 7)
    self.assertAnswer(made.type(), QOperatingSystemVersion.OSType.HarmonyOS)
    self.assertAnswer(made.version(), QVersionNumber([3, 5, 7]))
    self.assertAnswer(made.majorVersion(), 3)
    self.assertAnswer(made.minorVersion(), 5)
    self.assertAnswer(made.microVersion(), 7)
    made = QOperatingSystemVersion(QOperatingSystemVersion.OSType.Windows, 2)
    self.assertAnswer(made.type(), QOperatingSystemVersion.OSType.Windows)
    self.assertAnswer(made.version(), QVersionNumber([2, -1, -1]))
    self.assertAnswer(made.majorVersion(), 2)
    self.assertAnswer(made.minorVersion(), -1)
    self.assertAnswer(made.microVersion(), -1)
    self.assertAnswer(made.segmentCount(), 1)
    made = QOperatingSystemVersion(
        QOperatingSystemVersion.OSType.Windows, 2, 3)
    self.assertAnswer(made.type(), QOperatingSystemVersion.OSType.Windows)
    self.assertAnswer(made.version(), QVersionNumber([2, 3, -1]))
    self.assertAnswer(made.majorVersion(), 2)
    self.assertAnswer(made.minorVersion(), 3)
    self.assertAnswer(made.microVersion(), -1)
    self.assertAnswer(made.segmentCount(), 2)
