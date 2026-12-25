"""
TestQOperatingSystemVersionBase asks each function of
QOperatingSystemVersionBase what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QOperatingSystemVersionBase

from tests.charon_test import CharonTest


class TestQOperatingSystemVersionBase(CharonTest):
  """The functions of QOperatingSystemVersionBase."""


  def test_current_type(self) -> None:
    """What 'currentType' answers."""
    #  OSType QOperatingSystemVersionBase::currentType()
    self.assertAnswer(
        QOperatingSystemVersionBase.currentType(),
        QOperatingSystemVersionBase.OSType.Unknown)
