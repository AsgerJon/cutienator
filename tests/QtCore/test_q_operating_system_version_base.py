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
    self.assertAnswer(
        given.type(), QOperatingSystemVersionBase.OSType.Unknown)

  def test_name(self) -> None:
    """What 'name' answers."""
    #  QString QOperatingSystemVersionBase::name(QOperatingSystemVersionBase
    #      osversion)
    self.assertAnswer(
        QOperatingSystemVersionBase.name(
            QOperatingSystemVersionBase(
                QOperatingSystemVersionBase.OSType.Windows, 2, 3, 5)),
        'Windows')

  def test_current_type(self) -> None:
    """What 'currentType' answers."""
    #  OSType QOperatingSystemVersionBase::currentType()
    self.assertAnswer(
        QOperatingSystemVersionBase.currentType(),
        QOperatingSystemVersionBase.OSType.Unknown)
