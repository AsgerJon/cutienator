"""
TestQFileDevice asks each function of QFileDevice what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QFileDevice, QObject

from tests.charon_test import CharonTest


class TestQFileDevice(CharonTest):
  """The functions of QFileDevice."""


  def test_made(self) -> None:
    """What a new QFileDevice answers."""
    #  QFileDevice::QFileDevice(QObject *parent)
    parent3 = QObject()
    QFileDevice(parent3)
    parent4 = QObject()
    QFileDevice(parent4)
