"""
TestQSignalBlocker asks each function of QSignalBlocker what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QSignalBlocker

from tests.charon_test import CharonTest


class TestQSignalBlocker(CharonTest):
  """The functions of QSignalBlocker."""


  def test_made(self) -> None:
    """What a new QSignalBlocker answers."""
    #  QSignalBlocker::QSignalBlocker(QObject *o)
    o3 = QObject()
    QSignalBlocker(o3)
    o4 = QObject()
    QSignalBlocker(o4)
