"""
TestQCameraPermission asks each function of QCameraPermission what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCameraPermission

from tests.charon_test import CharonTest


class TestQCameraPermission(CharonTest):
  """The functions of QCameraPermission."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCameraPermission()
    self.other = QCameraPermission()

  def test_made(self) -> None:
    """What a new QCameraPermission answers."""
    one, other = self.one, self.other
    #  QCameraPermission::QCameraPermission()
    made = QCameraPermission()
    #  QCameraPermission::QCameraPermission(const QCameraPermission &other)
    made = QCameraPermission(other)
    made = QCameraPermission(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCameraPermission::swap(QCameraPermission &other)
    one.swap(other)
    other.swap(one)
