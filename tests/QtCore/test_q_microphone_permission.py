"""
TestQMicrophonePermission asks each function of QMicrophonePermission what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMicrophonePermission

from tests.charon_test import CharonTest


class TestQMicrophonePermission(CharonTest):
  """The functions of QMicrophonePermission."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMicrophonePermission()
    self.other = QMicrophonePermission()

  def test_made(self) -> None:
    """What a new QMicrophonePermission answers."""
    one, other = self.one, self.other
    #  QMicrophonePermission::QMicrophonePermission()
    made = QMicrophonePermission()
    #  QMicrophonePermission::QMicrophonePermission(const
    #      QMicrophonePermission &other)
    made = QMicrophonePermission(other)
    made = QMicrophonePermission(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QMicrophonePermission::swap(QMicrophonePermission &other)
    one.swap(other)
    other.swap(one)
