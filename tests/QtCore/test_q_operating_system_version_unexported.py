"""
TestQOperatingSystemVersionUnexported asks each function of
QOperatingSystemVersionUnexported what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QOperatingSystemVersionBase
from cutienator.QtCore import QOperatingSystemVersionUnexported
from cutienator.QtCore import QVersionNumber

from tests.charon_test import CharonTest


class TestQOperatingSystemVersionUnexported(CharonTest):
  """The functions of QOperatingSystemVersionUnexported."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOperatingSystemVersionUnexported(
        QOperatingSystemVersionBase(
            QOperatingSystemVersionBase.OSType.Windows, 2, 3, 5))
    self.other = QOperatingSystemVersionUnexported(
        QOperatingSystemVersionBase())

  def test_made(self) -> None:
    """What a new QOperatingSystemVersionUnexported answers."""
    one, other = self.one, self.other
    #  QOperatingSystemVersionUnexported::QOperatingSystemVersionUnexported(c
    #      onst QOperatingSystemVersionUnexported &other)
    made = QOperatingSystemVersionUnexported(other)
    self.assertAnswer(made.version(), QVersionNumber([0, 0, 0]))
    self.assertAnswer(made.majorVersion(), 0)
    self.assertAnswer(made.minorVersion(), 0)
    self.assertAnswer(made.microVersion(), 0)
    self.assertAnswer(
        made.type(), QOperatingSystemVersionBase.OSType.Unknown)
    made = QOperatingSystemVersionUnexported(one)
    #  QOperatingSystemVersionUnexported::QOperatingSystemVersionUnexported(Q
    #      OperatingSystemVersionBase other)
    made = QOperatingSystemVersionUnexported(
        QOperatingSystemVersionBase(
            QOperatingSystemVersionBase.OSType.Windows, 2, 3, 5))
    made = QOperatingSystemVersionUnexported(QOperatingSystemVersionBase())
    self.assertAnswer(made.version(), QVersionNumber([0, 0, 0]))
    self.assertAnswer(made.majorVersion(), 0)
    self.assertAnswer(made.minorVersion(), 0)
    self.assertAnswer(made.microVersion(), 0)
    self.assertAnswer(
        made.type(), QOperatingSystemVersionBase.OSType.Unknown)
