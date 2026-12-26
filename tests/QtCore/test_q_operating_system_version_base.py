"""
TestQOperatingSystemVersionBase asks each function of
QOperatingSystemVersionBase what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QOperatingSystemVersionBase, QVersionNumber

from tests.charon_test import CharonTest


class TestQOperatingSystemVersionBase(CharonTest):
  """The functions of QOperatingSystemVersionBase."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOperatingSystemVersionBase(
        QOperatingSystemVersionBase.OSType.Windows, 2, 3, 5)
    self.other = QOperatingSystemVersionBase()

  def test_current(self) -> None:
    """What 'current' answers."""
    #  QOperatingSystemVersionBase QOperatingSystemVersionBase::current()
    given = QOperatingSystemVersionBase.current()
    self.assertIs(type(given), QOperatingSystemVersionBase)
    self.assertAnswer(given.version(), QVersionNumber([-1, -1, -1]))
    self.assertAnswer(given.majorVersion(), -1)
    self.assertAnswer(given.minorVersion(), -1)
    self.assertAnswer(given.microVersion(), -1)
    self.assertAnswer(given.segmentCount(), 0)

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString QOperatingSystemVersionBase::name(QOperatingSystemVersionBase
    #      osversion)
    self.assertAnswer(QOperatingSystemVersionBase.name(other), '')
    self.assertAnswer(QOperatingSystemVersionBase.name(one), 'Windows')
    #  QString QOperatingSystemVersionBase::name() const
    self.assertAnswer(one.name(), 'Windows')
    self.assertAnswer(other.name(), '')

  def test_current_type(self) -> None:
    """What 'currentType' answers."""
    #  OSType QOperatingSystemVersionBase::currentType()
    self.assertAnswer(
        QOperatingSystemVersionBase.currentType(),
        QOperatingSystemVersionBase.OSType.Unknown)

  def test_compare(self) -> None:
    """What 'compare' answers."""
    one, other = self.one, self.other
    #  int QOperatingSystemVersionBase::compare(QOperatingSystemVersionBase
    #      v1, QOperatingSystemVersionBase v2)
    self.assertAnswer(
        self.sign(QOperatingSystemVersionBase.compare(other, other)), 0)
    self.assertAnswer(
        self.sign(QOperatingSystemVersionBase.compare(one, one)), 0)

  def test_version(self) -> None:
    """What 'version' answers."""
    one, other = self.one, self.other
    #  QVersionNumber QOperatingSystemVersionBase::version() const
    self.assertAnswer(one.version(), QVersionNumber([2, 3, 5]))
    self.assertAnswer(other.version(), QVersionNumber([0, 0, 0]))

  def test_major_version(self) -> None:
    """What 'majorVersion' answers."""
    one, other = self.one, self.other
    #  int QOperatingSystemVersionBase::majorVersion() const
    self.assertAnswer(one.majorVersion(), 2)
    self.assertAnswer(other.majorVersion(), 0)

  def test_minor_version(self) -> None:
    """What 'minorVersion' answers."""
    one, other = self.one, self.other
    #  int QOperatingSystemVersionBase::minorVersion() const
    self.assertAnswer(one.minorVersion(), 3)
    self.assertAnswer(other.minorVersion(), 0)

  def test_micro_version(self) -> None:
    """What 'microVersion' answers."""
    one, other = self.one, self.other
    #  int QOperatingSystemVersionBase::microVersion() const
    self.assertAnswer(one.microVersion(), 5)
    self.assertAnswer(other.microVersion(), 0)

  def test_segment_count(self) -> None:
    """What 'segmentCount' answers."""
    one, other = self.one, self.other
    #  int QOperatingSystemVersionBase::segmentCount() const
    self.assertAnswer(one.segmentCount(), 3)
    self.assertAnswer(other.segmentCount(), 3)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(QOperatingSystemVersionBase lhs,
    #      QOperatingSystemVersionBase rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(
        other > QOperatingSystemVersionBase(
            QOperatingSystemVersionBase.OSType.Windows, 2, 3, 5),
        False)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(QOperatingSystemVersionBase lhs,
    #      QOperatingSystemVersionBase rhs)
    self.assertAnswer(one >= other, False)
    self.assertAnswer(other >= one, False)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(
        other >= QOperatingSystemVersionBase(
            QOperatingSystemVersionBase.OSType.Windows, 2, 3, 5),
        False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(QOperatingSystemVersionBase lhs,
    #      QOperatingSystemVersionBase rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(
        other < QOperatingSystemVersionBase(
            QOperatingSystemVersionBase.OSType.Windows, 2, 3, 5),
        False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(QOperatingSystemVersionBase lhs,
    #      QOperatingSystemVersionBase rhs)
    self.assertAnswer(one <= other, False)
    self.assertAnswer(other <= one, False)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(
        other <= QOperatingSystemVersionBase(
            QOperatingSystemVersionBase.OSType.Windows, 2, 3, 5),
        False)

  def test_made(self) -> None:
    """What a new QOperatingSystemVersionBase answers."""
    one, other = self.one, self.other
    #  QOperatingSystemVersionBase::QOperatingSystemVersionBase(OSType
    #      osType, int vmajor, int vminor, int vmicro)
    made = QOperatingSystemVersionBase(
        QOperatingSystemVersionBase.OSType.Windows, 2, 3, 5)
    made = QOperatingSystemVersionBase(
        QOperatingSystemVersionBase.OSType.HarmonyOS, 3, 5, 7)
    self.assertAnswer(made.version(), QVersionNumber([3, 5, 7]))
    self.assertAnswer(made.majorVersion(), 3)
    self.assertAnswer(made.minorVersion(), 5)
    self.assertAnswer(made.microVersion(), 7)
    made = QOperatingSystemVersionBase(
        QOperatingSystemVersionBase.OSType.Windows, 2)
    self.assertAnswer(made.version(), QVersionNumber([2, -1, -1]))
    self.assertAnswer(made.minorVersion(), -1)
    self.assertAnswer(made.microVersion(), -1)
    self.assertAnswer(made.segmentCount(), 1)
    made = QOperatingSystemVersionBase(
        QOperatingSystemVersionBase.OSType.Windows, 2, 3)
    self.assertAnswer(made.version(), QVersionNumber([2, 3, -1]))
    self.assertAnswer(made.microVersion(), -1)
    self.assertAnswer(made.segmentCount(), 2)
    #  QOperatingSystemVersionBase::QOperatingSystemVersionBase()
    made = QOperatingSystemVersionBase()
    self.assertAnswer(made.version(), QVersionNumber([0, 0, 0]))
    self.assertAnswer(made.majorVersion(), 0)
    self.assertAnswer(made.minorVersion(), 0)
    self.assertAnswer(made.microVersion(), 0)
    #  QOperatingSystemVersionBase::QOperatingSystemVersionBase(const
    #      QOperatingSystemVersionBase &other)
    made = QOperatingSystemVersionBase(other)
    self.assertAnswer(made.version(), QVersionNumber([0, 0, 0]))
    self.assertAnswer(made.majorVersion(), 0)
    self.assertAnswer(made.minorVersion(), 0)
    self.assertAnswer(made.microVersion(), 0)
    made = QOperatingSystemVersionBase(one)
